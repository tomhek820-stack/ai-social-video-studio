import json
import sys
import os
import shutil
import subprocess
import tempfile
import unittest

from engine.store import Store
from engine.quality import validate_project, probe_media
from engine.script_writer import make_project
from engine.subtitles import make_srt

class PersistenceTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.store=Store(os.path.join(self.tmp.name,"studio.db"))
    def tearDown(self): self.tmp.cleanup()
    def test_project_survives_new_store_instance(self):
        data=make_project("اختبار الاستمرارية",30)
        pid=self.store.save_project(data)
        restored=Store(self.store.path).get_project(pid)
        self.assertEqual(restored["data"]["title"],data["title"])
    def test_full_app_process_restart_recovers_jobs_and_preserves_project_media(self):
        with tempfile.TemporaryDirectory() as root:
            env=os.environ.copy()
            env.update({"STUDIO_DB":os.path.join(root,"studio.sqlite3"),
                        "STUDIO_OUT":os.path.join(root,"output"),
                        "STUDIO_UPLOADS":os.path.join(root,"uploads")})
            setup_code="""
import json,os
from engine.store import Store
store=Store()
project_id=store.save_project({"title":"مشروع محفوظ عبر إعادة التشغيل","topic":"اختبار"})
job_id=store.create_job("restartjob123",project_id,os.path.join(os.environ["STUDIO_OUT"],"restartjob123"))
store.update_job(job_id,status="running",progress=37)
os.makedirs(os.environ["STUDIO_UPLOADS"],exist_ok=True)
with open(os.path.join(os.environ["STUDIO_UPLOADS"],"source.wav"),"wb") as stream: stream.write(b"preserve-this-upload")
print(json.dumps({"project_id":project_id,"job_id":job_id}))
"""
            first=subprocess.run([sys.executable,"-c",setup_code],cwd=os.path.dirname(os.path.dirname(__file__)),env=env,capture_output=True,text=True,timeout=30,check=True)
            ids=json.loads(first.stdout.strip().splitlines()[-1])
            restart_code="""
import json,os
import app.server as server
project=server.store.get_project(os.environ["PROJECT_ID"])
job=server.store.get_job(os.environ["JOB_ID"])
media=os.path.join(os.environ["STUDIO_UPLOADS"],"source.wav")
print(json.dumps({"project_title":project["title"] if project else None,
                  "job_status":job["status"] if job else None,
                  "job_progress":job["progress"] if job else None,
                  "media_preserved":os.path.isfile(media)}))
"""
            env.update({"PROJECT_ID":ids["project_id"],"JOB_ID":ids["job_id"]})
            second=subprocess.run([sys.executable,"-c",restart_code],cwd=os.path.dirname(os.path.dirname(__file__)),env=env,capture_output=True,text=True,timeout=30,check=True)
            restored=json.loads(second.stdout.strip().splitlines()[-1])
            self.assertEqual(restored["project_title"],"مشروع محفوظ عبر إعادة التشغيل")
            self.assertEqual(restored["job_status"],"error")
            self.assertEqual(restored["job_progress"],37)
            self.assertTrue(restored["media_preserved"])

    def test_job_progress_and_restart_recovery(self):
        self.store.create_job("job-1")
        self.store.update_job("job-1",status="running",progress=40)
        Store(self.store.path).recover_interrupted_jobs()
        job=self.store.get_job("job-1")
        self.assertEqual(job["status"],"error")
        self.assertEqual(job["progress"],40)
    def test_project_delete(self):
        pid=self.store.save_project({"title":"x"})
        self.assertTrue(self.store.delete_project(pid))
        self.assertIsNone(self.store.get_project(pid))

class QualityTests(unittest.TestCase):
    def test_burned_subtitle_changes_actual_scene_preview_pixels(self):
        from io import BytesIO
        from PIL import Image, ImageChops
        from engine.renderer import render_scene_preview
        scene=make_project("اختبار ترجمة عربية",15)["scenes"][0]
        with_subtitle=Image.open(BytesIO(render_scene_preview(scene,0))).convert("RGB")
        scene["subtitle"]=""; scene["narration"]=""
        without_subtitle=Image.open(BytesIO(render_scene_preview(scene,0))).convert("RGB")
        diff=ImageChops.difference(with_subtitle,without_subtitle).convert("L")
        self.assertIsNotNone(diff.crop((0,1100,1080,1600)).getbbox())

    def test_subtitle_style_changes_real_preview_pixels(self):
        from io import BytesIO
        from PIL import Image, ImageChops
        from engine.renderer import render_scene_preview
        scene=make_project("اختبار تنسيق الترجمة",15)["scenes"][0]
        scene["subtitle"]="هذا نص عربي لاختبار اللون والحجم"
        default=Image.open(BytesIO(render_scene_preview(scene,0))).convert("RGB")
        scene.update(subtitle_color="yellow",subtitle_font_size=52,subtitle_bg_opacity=35,subtitle_outline_width=6)
        styled=Image.open(BytesIO(render_scene_preview(scene,0))).convert("RGB")
        difference=ImageChops.difference(default,styled).convert("L")
        self.assertIsNotNone(difference.getbbox())

    def test_available_local_font_families_are_discovered_and_change_preview_when_present(self):
        from io import BytesIO
        from PIL import Image,ImageChops
        from engine.renderer import available_font_families,render_scene_preview
        fonts=available_font_families()
        ids={item["id"] for item in fonts}
        self.assertIn("auto",ids)
        self.assertTrue(ids.issubset({"auto","noto_naskh","noto_sans","dejavu_sans"}))
        if "dejavu_sans" not in ids:
            self.skipTest("DejaVu Sans is not installed on this runner")
        scene=make_project("اختبار عائلة الخط",15)["scenes"][0]
        scene["subtitle"]="اختبار اختلاف عائلة الخط العربي"
        scene["subtitle_font_family"]="auto"
        automatic=Image.open(BytesIO(render_scene_preview(scene,0))).convert("RGB")
        scene["subtitle_font_family"]="dejavu_sans"
        selected=Image.open(BytesIO(render_scene_preview(scene,0))).convert("RGB")
        changed=ImageChops.difference(automatic,selected).convert("L")
        self.assertIsNotNone(changed.crop((50,1100,1030,1800)).getbbox())

    def test_subtitle_shadow_changes_the_actual_preview_pixels(self):
        from io import BytesIO
        from PIL import Image,ImageChops
        from engine.renderer import render_scene_preview
        scene=make_project("اختبار ظل الترجمة",15)["scenes"][0]
        scene["subtitle"]="نص عربي بظل واضح"
        scene["subtitle_shadow_blur"]=0
        plain=Image.open(BytesIO(render_scene_preview(scene,0))).convert("RGB")
        scene["subtitle_shadow_blur"]=9
        shadow=Image.open(BytesIO(render_scene_preview(scene,0))).convert("RGB")
        changed=ImageChops.difference(plain,shadow).convert("L")
        self.assertIsNotNone(changed.crop((50,1100,1030,1800)).getbbox())

    def test_subtitle_style_values_are_validated(self):
        project=make_project("اختبار خيارات الترجمة",15)
        scene=project["scenes"][0]
        scene.update(subtitle_color="magenta")
        self.assertFalse(validate_project(project)["ok"])
        scene.update(subtitle_color="white",subtitle_font_family="../private.ttf")
        self.assertFalse(validate_project(project)["ok"])
        scene.update(subtitle_font_family="auto")
        scene.update(subtitle_color="cyan",subtitle_font_size=100)
        self.assertFalse(validate_project(project)["ok"])
        scene.update(subtitle_font_size=48,subtitle_bg_opacity=float("nan"))
        self.assertFalse(validate_project(project)["ok"])
        scene.update(subtitle_bg_opacity=100,subtitle_outline_width=9)
        self.assertFalse(validate_project(project)["ok"])
        scene.update(subtitle_outline_width=2,subtitle_shadow_blur=13)
        self.assertFalse(validate_project(project)["ok"])
        scene.update(subtitle_outline_width=4,subtitle_shadow_blur=0)
        self.assertTrue(validate_project(project)["ok"])

    def test_svg_vector_overlay_changes_real_scene_preview_pixels(self):
        from io import BytesIO
        from PIL import Image, ImageChops
        from engine.renderer import render_scene_preview
        scene=make_project("طبقة SVG",15)["scenes"][0]
        scene["svg_overlay"]='<svg viewBox="0 0 1080 1920"><rect x="120" y="260" width="420" height="180" rx="20" fill="#ff3333"/><circle cx="760" cy="350" r="100" fill="#00e5ff" opacity="0.8"/><polygon points="120,600 340,520 420,760" fill="#ffdc5a"/></svg>'
        with_overlay=Image.open(BytesIO(render_scene_preview(scene,0))).convert("RGB")
        scene["svg_overlay"]=""
        without_overlay=Image.open(BytesIO(render_scene_preview(scene,0))).convert("RGB")
        diff=ImageChops.difference(with_overlay,without_overlay).convert("L")
        self.assertIsNotNone(diff.crop((80,220,900,500)).getbbox())
        self.assertGreater(with_overlay.getpixel((200,320))[0],with_overlay.getpixel((200,320))[1]*2)

    def test_parallax_camera_requires_a_vector_foreground(self):
        project=make_project("عمق متوازي",15)
        project["scenes"][0]["camera_movement"]="parallax"
        project["scenes"][0]["svg_overlay"]=""
        report=validate_project(project)
        self.assertFalse(report["ok"])
        self.assertTrue(any("تتطلب طبقة SVG" in error for error in report["errors"]))

    def test_svg_overlay_rejects_active_content_external_resources_and_unsupported_shapes(self):
        from engine.svg_overlay import parse_svg_overlay
        unsafe=[
            '<!DOCTYPE svg><svg viewBox="0 0 10 10"></svg>',
            '<svg viewBox="0 0 10 10"><script>alert(1)</script></svg>',
            '<svg viewBox="0 0 10 10"><image href="https://example.org/a.png"/></svg>',
            '<svg viewBox="0 0 10 10"><path d="M0 0"/></svg>',
            '<svg viewBox="0 0 10 10"><rect x="bad" y="1" width="2" height="2"/></svg>',
            '<svg viewBox="0 0 10 10"><polygon points="1,2 3,4 5,bad" fill="#fff"/></svg>'
        ]
        for source in unsafe:
            with self.subTest(source=source),self.assertRaises(ValueError):parse_svg_overlay(source)
        project=make_project("SVG غير آمن",15)
        project["scenes"][0]["svg_overlay"]=unsafe[1]
        self.assertFalse(validate_project(project)["ok"])

    def test_valid_generated_project(self):
        self.assertTrue(validate_project(make_project("موضوع عربي",30))["ok"])
    def test_invalid_scene_is_reported(self):
        report=validate_project({"scenes":[{"duration":0,"narration":"","visual":""}]})
        self.assertFalse(report["ok"])
        self.assertGreaterEqual(len(report["errors"]),3)

    def test_video_frame_reference_and_timestamp_validation(self):
        project=make_project("خلفية فيديو",15)
        scene=project["scenes"][0]
        scene["media_filename"]="source.mp4"
        scene["media_timestamp"]=1.25
        self.assertTrue(validate_project(project)["ok"])
        scene["media_timestamp"]=float("nan")
        self.assertFalse(validate_project(project)["ok"])
        scene["media_timestamp"]=1
        scene["media_filename"]="../outside.mp4"
        self.assertFalse(validate_project(project)["ok"])

    def test_invalid_transition_type_and_duration_are_rejected(self):
        project=make_project("انتقالات",15)
        project["scenes"][1]["transition"]="wipe-from-nowhere"
        self.assertFalse(validate_project(project)["ok"])
        project["scenes"][1]["transition"]="crossfade"
        project["scenes"][1]["transition_duration"]=9
        self.assertFalse(validate_project(project)["ok"])

    def test_invalid_title_animation_is_rejected(self):
        project=make_project("حركة العنوان",15)
        project["scenes"][0]["title_animation"]="spin-randomly"
        self.assertFalse(validate_project(project)["ok"])
        project["scenes"][0]["title_animation"]="pop_in"
        self.assertTrue(validate_project(project)["ok"])
        project["scenes"][0]["title_animation"]="slide_right"
        self.assertTrue(validate_project(project)["ok"])

    def test_active_subprocess_is_terminated_when_cancelled(self):
        import sys
        import threading
        import time
        from engine.renderer import _run_ffmpeg, RenderCancelled
        event=threading.Event()
        cancel_thread=threading.Thread(target=lambda:(time.sleep(0.3),event.set()))
        cancel_thread.start()
        started=time.monotonic()
        with self.assertRaises(RenderCancelled):
            _run_ffmpeg([sys.executable,"-c","import time; time.sleep(20)"],timeout=30,cancel_event=event)
        cancel_thread.join()
        self.assertLess(time.monotonic()-started,5)
    def test_script_has_distinct_story_arc_and_style(self):
        documentary=make_project("موضوع عربي",30,"documentary")
        educational=make_project("موضوع عربي",30,"education")
        lines=[scene["narration"] for scene in documentary["scenes"]]
        self.assertEqual(len(lines),len(set(lines)))
        self.assertEqual(documentary["scenes"][-1]["role"],"ending")
        self.assertNotEqual(documentary["script"],educational["script"])
        self.assertEqual(sum(scene["duration"] for scene in documentary["scenes"]),30)

    def test_factual_project_warns_when_sources_are_missing(self):
        project=make_project("موضوع خبري",30,"news")
        report=validate_project(project)
        self.assertTrue(any("بلا مراجع" in warning for warning in report["warnings"]))
        project["references"]=["https://example.org/source"]
        report=validate_project(project)
        self.assertFalse(any("بلا مراجع" in warning for warning in report["warnings"]))
    def test_subtitles_are_written(self):
        with tempfile.TemporaryDirectory() as d:
            path=os.path.join(d,"captions.srt")
            scenes=make_project("اللغة العربية",15)["scenes"]
            scenes[0]["subtitle"]="ترجمة مخصصة"
            make_srt(scenes,path)
            with open(path,encoding="utf-8") as stream:
                output=stream.read()
                self.assertIn("ترجمة مخصصة",output)
                self.assertIn("لفهم الصورة",output)

    def test_subtitles_accept_numeric_string_durations(self):
        with tempfile.TemporaryDirectory() as d:
            path=os.path.join(d,"string-duration.srt")
            make_srt([{"duration":"2.5","narration":"نص عربي"}],path)
            with open(path,encoding="utf-8") as stream:
                self.assertIn("00:00:02,500",stream.read())

@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"),"FFmpeg/ffprobe unavailable")
class RenderIntegrationTests(unittest.TestCase):
    def test_cancelled_render_stops_before_creating_clips(self):
        import threading
        from engine.renderer import render, RenderCancelled
        with tempfile.TemporaryDirectory() as d:
            event=threading.Event(); event.set()
            with self.assertRaises(RenderCancelled):
                render(make_project("إلغاء",15),d,cancel_event=event)
            self.assertEqual(os.listdir(d),[])

    def test_real_mp4_render_and_probe(self):
        from engine.renderer import render
        with tempfile.TemporaryDirectory() as d:
            project=make_project("اختبار فيديو فعلي",15)
            project["scenes"]=project["scenes"][:3]
            for scene in project["scenes"]: scene["duration"]=2
            project["scenes"][1]["camera_movement"]="pan_left"
            project["scenes"][2]["camera_movement"]="pan_right"
            project["scenes"][0].update(subtitle_color="cyan",subtitle_font_size=44,subtitle_bg_opacity=120,subtitle_outline_width=4,subtitle_shadow_blur=6,
                svg_overlay='<svg viewBox="0 0 1080 1920"><rect x="120" y="260" width="420" height="180" fill="#ff3333"/></svg>',
                camera_movement="static")
            path=render(project,d)
            self.assertTrue(os.path.getsize(path)>1000)
            report=probe_media(path)
            self.assertTrue(report["ok"],report)
            self.assertEqual((report["video"]["width"],report["video"]["height"]),(1080,1920))
            self.assertFalse(report["has_audio"])
            from io import BytesIO
            from PIL import Image
            frame=subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-ss","1","-i",path,"-frames:v","1","-f","image2pipe","-vcodec","png","pipe:1"],capture_output=True,check=True,timeout=30)
            with Image.open(BytesIO(frame.stdout)) as rendered:
                red,green,blue=rendered.convert("RGB").getpixel((200,320))
                self.assertGreater(red,green*2,(red,green,blue))
    def test_all_three_encoding_quality_presets_render_verified_mp4(self):
        from engine.renderer import render
        for quality in ("draft","standard","high"):
            with self.subTest(quality=quality), tempfile.TemporaryDirectory() as d:
                project=make_project("جودة الإخراج",15)
                project["scenes"]=project["scenes"][:1]
                project["scenes"][0]["duration"]=2
                project["quality"]=quality
                path=render(project,d)
                report=probe_media(path)
                self.assertTrue(report["ok"],report)
                self.assertEqual(report["video"]["codec_name"],"h264")

    def test_pop_in_title_animation_moves_then_settles_in_real_mp4(self):
        from io import BytesIO
        from PIL import Image, ImageChops
        from engine.renderer import render
        with tempfile.TemporaryDirectory() as folder:
            project=make_project("عنوان حركي",15)
            project["scenes"]=project["scenes"][:1]
            project["scenes"][0].update(duration=2.5,camera_movement="static",
                title_animation="pop_in",caption="عنوان يختبر الحركة",lower_third="طبقة مستقلة")
            project["quality"]="draft"
            path=render(project,folder)
            def frame(timestamp):
                result=subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-ss",str(timestamp),"-i",path,
                    "-frames:v","1","-f","image2pipe","-vcodec","png","pipe:1"],capture_output=True,check=True,timeout=30)
                return Image.open(BytesIO(result.stdout)).convert("RGB")
            early=frame(0.6);settled=frame(1.6);final=frame(2.0)
            early_diff=ImageChops.difference(early,settled).crop((40,1300,1040,1800)).convert("L")
            settle_diff=ImageChops.difference(settled,final).crop((40,1300,1040,1800)).convert("L")
            early_motion=sum(early_diff.histogram()[1:])
            final_motion=sum(settle_diff.histogram()[1:])
            self.assertGreater(early_motion,10000)
            self.assertGreater(early_motion,final_motion*3+1000)

    def test_slide_right_title_animation_enters_from_right_in_real_mp4(self):
        from io import BytesIO
        from PIL import Image, ImageChops
        from engine.renderer import render
        with tempfile.TemporaryDirectory() as folder:
            project=make_project("دخول العنوان من اليمين",15)
            project["scenes"]=project["scenes"][:1]
            project["scenes"][0].update(duration=3,camera_movement="static",
                title_animation="slide_right",caption="عنوان يدخل من اليمين",lower_third="حركة أفقية مستقلة")
            project["quality"]="draft"
            path=render(project,folder)
            def frame(timestamp):
                result=subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-ss",str(timestamp),"-i",path,
                    "-frames:v","1","-f","image2pipe","-vcodec","png","pipe:1"],capture_output=True,check=True,timeout=30)
                return Image.open(BytesIO(result.stdout)).convert("RGB")
            early=frame(0.15);settled=frame(1.0);final=frame(1.8)
            early_diff=ImageChops.difference(early,settled).crop((40,1300,1040,1800)).convert("L")
            settle_diff=ImageChops.difference(settled,final).crop((40,1300,1040,1800)).convert("L")
            early_motion=sum(early_diff.histogram()[1:])
            final_motion=sum(settle_diff.histogram()[1:])
            self.assertGreater(early_motion,10000)
            self.assertGreater(early_motion,final_motion*3+1000)

    def test_arabic_typewriter_title_reveals_right_to_left_in_real_mp4(self):
        from io import BytesIO
        from PIL import Image, ImageChops
        from engine.renderer import render
        with tempfile.TemporaryDirectory() as folder:
            project=make_project("كتابة عربية متحركة",15)
            project["scenes"]=project["scenes"][:1]
            project["scenes"][0].update(duration=2.5,camera_movement="static",
                title_animation="typewriter",caption="عنوان عربي يظهر تدريجياً",lower_third="من اليمين إلى اليسار")
            project["quality"]="draft"
            path=render(project,folder)
            def frame(timestamp):
                result=subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-ss",str(timestamp),"-i",path,
                    "-frames:v","1","-f","image2pipe","-vcodec","png","pipe:1"],capture_output=True,check=True,timeout=30)
                return Image.open(BytesIO(result.stdout)).convert("RGB")
            partial=frame(0.65);complete=frame(1.55);settled=frame(1.85)
            early=ImageChops.difference(partial,complete).crop((40,1300,1040,1800)).convert("L")
            late=ImageChops.difference(complete,settled).crop((40,1300,1040,1800)).convert("L")
            early_pixels=sum(early.histogram()[1:])
            late_pixels=sum(late.histogram()[1:])
            self.assertGreater(early_pixels,10000)
            self.assertLess(late_pixels,early_pixels//3+1000)

    def test_parallax_foreground_moves_independently_in_real_mp4(self):
        from io import BytesIO
        from PIL import Image, ImageChops
        from engine.renderer import render
        with tempfile.TemporaryDirectory() as d:
            project=make_project("اختبار العمق المتوازي",15)
            project["scenes"]=project["scenes"][:1]
            scene=project["scenes"][0]
            scene.update(duration=3,camera_movement="parallax",quality="draft",
                svg_overlay='<svg viewBox="0 0 1080 1920"><rect x="120" y="260" width="420" height="180" fill="#ff3333"/></svg>',
                title_animation="static")
            project["quality"]="draft"
            path=render(project,d)
            report=probe_media(path)
            self.assertTrue(report["ok"],report)
            def foreground_bounds(timestamp):
                frame=subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-ss",str(timestamp),"-i",path,
                    "-frames:v","1","-f","image2pipe","-vcodec","png","pipe:1"],capture_output=True,check=True,timeout=30)
                with Image.open(BytesIO(frame.stdout)) as image:
                    red,green,blue=image.convert("RGB").split()
                    mask=ImageChops.multiply(Image.eval(red,lambda value:255 if value>130 else 0),
                        ImageChops.multiply(Image.eval(green,lambda value:255 if value<100 else 0),
                                            Image.eval(blue,lambda value:255 if value<100 else 0)))
                    return mask.crop((80,200,700,560)).getbbox()
            early=foreground_bounds(0.5)
            late=foreground_bounds(2.0)
            self.assertIsNotNone(early)
            self.assertIsNotNone(late)
            self.assertNotEqual(early,late)

    def test_animated_lower_third_renders_real_mp4(self):
        from engine.renderer import render
        with tempfile.TemporaryDirectory() as d:
            project=make_project("عنوان متحرك",15)
            project["scenes"]=project["scenes"][:1]
            project["scenes"][0]["duration"]=2
            project["scenes"][0]["title_animation"]="slide_up"
            project["scenes"][0]["lower_third"]="معلومة افتتاحية"
            project["quality"]="draft"
            path=render(project,d)
            report=probe_media(path)
            self.assertTrue(report["ok"],report)
            self.assertEqual(report["video"]["codec_name"],"h264")
            self.assertGreater(report["duration"],1.8)

    def test_crossfade_transition_renders_real_overlapped_mp4(self):
        from engine.renderer import render
        with tempfile.TemporaryDirectory() as d:
            project=make_project("اختبار التلاشي",15)
            project["scenes"]=project["scenes"][:2]
            for scene in project["scenes"]: scene["duration"]=2
            project["scenes"][1]["transition"]="crossfade"
            project["scenes"][1]["transition_duration"]=0.5
            project["quality"]="draft"
            path=render(project,d)
            report=probe_media(path)
            self.assertTrue(report["ok"],report)
            self.assertEqual(report["video"]["codec_name"],"h264")
            self.assertGreater(report["duration"],3.3)
            self.assertLess(report["duration"],3.7)

    def test_landscape_and_square_profiles(self):
        from engine.renderer import render
        for profile,expected in (("landscape",(1920,1080)),("square",(1080,1080))):
            with self.subTest(profile=profile), tempfile.TemporaryDirectory() as d:
                project=make_project("اختبار المقاسات",15)
                project["profile"]=profile
                project["scenes"]=project["scenes"][:1]
                project["scenes"][0]["duration"]=2
                project["scenes"][0]["camera_movement"]="static"
                media=probe_media(render(project,d))
                self.assertTrue(media["ok"],media)
                self.assertEqual((media["video"]["width"],media["video"]["height"]),expected)

if __name__=="__main__": unittest.main()
