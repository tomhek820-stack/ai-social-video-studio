import io
import zipfile
import os
import shutil
import subprocess
import tempfile
import unittest
from PIL import Image
from unittest.mock import patch

_TMP=tempfile.TemporaryDirectory()
os.environ["STUDIO_DB"]=os.path.join(_TMP.name,"api.sqlite3")
import app.server as server

class ApiTests(unittest.TestCase):
    def setUp(self):
        server.app.config["TESTING"]=True
        self.client=server.app.test_client()

    def test_local_font_inventory_api_returns_only_installed_families(self):
        response=self.client.get("/api/fonts")
        self.assertEqual(response.status_code,200)
        fonts=response.get_json()["fonts"]
        ids={font["id"] for font in fonts}
        self.assertIn("auto",ids)
        self.assertTrue(ids.issubset({"auto","noto_naskh","noto_sans","dejavu_sans"}))
        self.assertTrue(all(font.get("label") for font in fonts))

    def test_home_page_serves_arabic_rtl_editor(self):
        response=self.client.get("/")
        self.assertEqual(response.status_code,200)
        self.assertIn('dir="rtl"',response.get_data(as_text=True))
        self.assertIn("محرر السيناريو الكامل",response.get_data(as_text=True))
        self.assertIn("تصدير المشروع مع مكتبة الوسائط كاملة (ZIP)",response.get_data(as_text=True))
        self.assertIn("include_library=1",response.get_data(as_text=True))
        self.assertIn("subtitle_font_family",response.get_data(as_text=True))
        self.assertIn("عائلة خط الترجمة",response.get_data(as_text=True))
        self.assertIn("availableSubtitleFonts.some",response.get_data(as_text=True))
        self.assertIn('aria-label="التنقل الرئيسي"',response.get_data(as_text=True))
        self.assertIn('href="#history-section"',response.get_data(as_text=True))
        self.assertIn('href="#settings-section"',response.get_data(as_text=True))
        self.assertIn("راجع السيناريو والمشاهد",response.get_data(as_text=True))
        self.assertIn("ابدأ أول مشروع",response.get_data(as_text=True))
        self.assertIn("ai-social-video-studio.preferences.v1",response.get_data(as_text=True))
        self.assertIn('id="save-settings"',response.get_data(as_text=True))
        self.assertIn('id="cleanup-temp"',response.get_data(as_text=True))
        self.assertIn("segment.draggable=true",response.get_data(as_text=True))
        self.assertIn("reorderScenes(from,index)",response.get_data(as_text=True))
        self.assertIn("transition_duration",response.get_data(as_text=True))
        self.assertIn("title_animation",response.get_data(as_text=True))
        self.assertIn("lower_third",response.get_data(as_text=True))
        self.assertIn("حفظ كل التعديلات وإنتاج MP4 جديد",response.get_data(as_text=True))
        self.assertIn("projectProfile.id='project-profile'",response.get_data(as_text=True))
        self.assertIn("projectQuality.id='project-quality'",response.get_data(as_text=True))
        self.assertIn("subtitle_font_size",response.get_data(as_text=True))
        self.assertIn("subtitle_bg_opacity",response.get_data(as_text=True))
        self.assertIn("subtitle_outline_width",response.get_data(as_text=True))
        self.assertIn("subtitle_shadow_blur",response.get_data(as_text=True))
        self.assertIn("تمويه ظل الترجمة",response.get_data(as_text=True))
        self.assertIn("subtitle_color",response.get_data(as_text=True))
        self.assertIn("svg_overlay",response.get_data(as_text=True))
        self.assertIn("parallax",response.get_data(as_text=True))
        self.assertIn("عمق متوازي بطبقة SVG",response.get_data(as_text=True))
        self.assertIn("pop_in",response.get_data(as_text=True))
        self.assertIn("انبثاق نابض",response.get_data(as_text=True))
        self.assertIn("typewriter",response.get_data(as_text=True))
        self.assertIn("كتابة من اليمين إلى اليسار",response.get_data(as_text=True))
        self.assertIn("<svg viewBox=",response.get_data(as_text=True))
        self.assertIn('id="job-history"',response.get_data(as_text=True))
        self.assertIn("refreshJobs",response.get_data(as_text=True))
        self.assertIn("appendAudioMixer(job.id,audioPanel)",response.get_data(as_text=True))
        self.assertIn("function appendAudioMixer(id,container=notice)",response.get_data(as_text=True))
        self.assertIn('id="tts-form"',response.get_data(as_text=True))
        self.assertIn("api('/api/audio/synthesize'",response.get_data(as_text=True))
        self.assertIn("container.appendChild(form)",response.get_data(as_text=True))
        self.assertIn("narration_asset",response.get_data(as_text=True))
        self.assertIn("function updateJobHistoryStatus(job)",response.get_data(as_text=True))
        self.assertIn("متابعة هذه المهمة",response.get_data(as_text=True))

    def test_system_health_reports_local_dependencies_and_resources(self):
        response=self.client.get("/api/system/health")
        self.assertEqual(response.status_code,200)
        report=response.get_json()
        self.assertIn("ffmpeg",report["tools"])
        self.assertIn("ffprobe",report["tools"])
        self.assertIsInstance(report["storage_free_mb"],int)
        self.assertIsInstance(report["database"],bool)

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"),"FFmpeg/ffprobe unavailable")
    def test_saved_project_can_be_rerendered_after_edits_and_rejects_duplicate_active_jobs(self):
        from engine.script_writer import make_project
        with tempfile.TemporaryDirectory() as output_dir:
            old_out=server.OUT;server.OUT=output_dir
            job_id=None;rerender_id=None
            try:
                project=make_project("إعادة إنتاج المشروع",15)
                project["scenes"]=project["scenes"][:1]
                project["scenes"][0]["duration"]=2
                project["duration"]=2;project["quality"]="draft"
                project_id=server.store.save_project(project)
                with patch("app.server.threading.Thread.start"):
                    first=self.client.post(f"/api/projects/{project_id}/render")
                    self.assertEqual(first.status_code,202,first.get_json())
                    job_id=first.get_json()["job_id"]
                    duplicate=self.client.post(f"/api/projects/{project_id}/render")
                    self.assertEqual(duplicate.status_code,409)
                server._run_job(job_id,project,server.CANCEL_EVENTS[job_id])
                completed=server.store.get_job(job_id)
                self.assertEqual(completed["status"],"done",completed.get("error"))
                final=os.path.join(output_dir,job_id,"final.mp4")
                report=server.probe_media(final)
                self.assertTrue(report["ok"],report)
                edited=server.store.get_project(project_id)["data"]
                edited["script"]="سيناريو معدل محفوظ"
                edited["quality"]="draft"
                self.assertEqual(self.client.put(f"/api/projects/{project_id}",json=edited).status_code,200)
                with patch("app.server.threading.Thread.start"):
                    rerender=self.client.post(f"/api/projects/{project_id}/render")
                    self.assertEqual(rerender.status_code,202,rerender.get_json())
                    rerender_id=rerender.get_json()["job_id"]
                    self.assertNotEqual(rerender_id,job_id)
            finally:
                if job_id: server.CANCEL_EVENTS.pop(job_id,None)
                if rerender_id:
                    server.store.update_job(rerender_id,status="cancelled",message="test cleanup")
                    server.CANCEL_EVENTS.pop(rerender_id,None)
                server.OUT=old_out

    def test_project_create_edit_duplicate_delete_and_storyboard(self):
        with patch("app.server.threading.Thread.start"):
            response=self.client.post("/api/projects",json={"topic":"اختبار واجهة","duration":30,"style":"education","profile":"square","brief":"رسالة الفيديو التعليمية","research_notes":"ملاحظة موثقة","references":"https://example.org/reference"})
        self.assertEqual(response.status_code,202)
        payload=response.get_json()
        pid=payload["id"]
        self.assertEqual(self.client.get("/api/projects/"+pid).status_code,200)
        project=self.client.get("/api/projects/"+pid).get_json()["project"]["data"]
        self.assertEqual(project["profile"],"square")
        self.assertEqual(project["brief"],"رسالة الفيديو التعليمية")
        self.assertEqual(project["references"],["https://example.org/reference"])
        preview=self.client.get(f"/api/projects/{pid}/scenes/0/preview")
        self.assertEqual(preview.status_code,200)
        self.assertEqual(preview.mimetype,"image/jpeg")
        self.assertTrue(preview.data.startswith(b"\xff\xd8"))
        original_count=len(project["scenes"])
        scene={"duration":2,"narration":"مشهد إضافي","visual":"رسم تجريدي","caption":"إضافة"}
        added=self.client.post("/api/projects/"+pid+"/scenes",json=scene)
        self.assertEqual(added.status_code,201)
        self.assertEqual(self.client.post(f"/api/projects/{pid}/scenes/0/duplicate").status_code,201)
        count=len(self.client.get("/api/projects/"+pid).get_json()["project"]["data"]["scenes"])
        order=list(reversed(range(count)))
        self.assertEqual(self.client.post(f"/api/projects/{pid}/scenes/reorder",json={"order":order}).status_code,200)
        self.assertEqual(self.client.delete(f"/api/projects/{pid}/scenes/{count-1}").status_code,200)
        duplicate=self.client.post(f"/api/projects/{pid}/duplicate")
        self.assertEqual(duplicate.status_code,201)
        duplicate_id=duplicate.get_json()["id"]
        self.assertEqual(self.client.delete("/api/projects/"+duplicate_id).status_code,200)
        self.assertEqual(len(self.client.get('/api/projects/'+pid).get_json()['project']['data']['scenes']),original_count+1)

    def test_project_zip_can_include_unreferenced_media_library_assets(self):
        from engine.script_writer import make_project
        with tempfile.TemporaryDirectory() as media_dir:
            old_uploads=server.UPLOADS
            server.UPLOADS=media_dir
            try:
                image=Image.new("RGB",(32,32),(20,140,220))
                image_bytes=io.BytesIO()
                image.save(image_bytes,format="PNG")
                uploaded=self.client.post("/api/media",data={
                    "file":(io.BytesIO(image_bytes.getvalue()),"unused-library-image.png"),
                    "license":"صورة أصلية للاختبار"
                },content_type="multipart/form-data")
                self.assertEqual(uploaded.status_code,201,uploaded.get_json())
                filename=uploaded.get_json()["filename"]
                project_id=server.store.save_project(make_project("تصدير مكتبة الوسائط",15))
                used_only=self.client.get(f"/api/projects/{project_id}/export")
                self.assertEqual(used_only.status_code,200)
                with zipfile.ZipFile(io.BytesIO(used_only.data)) as archive:
                    self.assertNotIn("media/"+filename,archive.namelist())
                full=self.client.get(f"/api/projects/{project_id}/export?include_library=1")
                self.assertEqual(full.status_code,200,full.get_json())
                with zipfile.ZipFile(io.BytesIO(full.data)) as archive:
                    self.assertIn("media/"+filename,archive.namelist())
                    self.assertIn("media/"+filename+".json",archive.namelist())
                imported=self.client.post("/api/projects/import",data={
                    "file":(io.BytesIO(full.data),"full-library.zip")
                },content_type="multipart/form-data")
                self.assertEqual(imported.status_code,201,imported.get_json())
                self.assertEqual(imported.get_json()["imported_media"],1)
                assets=self.client.get("/api/media").get_json()["assets"]
                self.assertTrue(any(item.get("original_name")=="unused-library-image.png" for item in assets))
            finally:
                server.UPLOADS=old_uploads

    def test_media_rejects_extension_spoofing(self):
        response=self.client.post("/api/media",data={
            "file":(io.BytesIO(b"this is not a png"),"fake.png"),
            "license":"ملكي"
        },content_type="multipart/form-data")
        self.assertEqual(response.status_code,400)
        self.assertIn("لا يطابق",response.get_json()["error"])

    def test_download_rejects_unapproved_filename(self):
        response=self.client.get("/download/abcdef123456/private.db")
        self.assertEqual(response.status_code,400)

    def test_storage_cleanup_removes_only_known_temporary_render_files(self):
        with tempfile.TemporaryDirectory() as output_dir:
            old_out=server.OUT;server.OUT=output_dir
            try:
                project_id=server.store.save_project({"title":"حماية ملفات المشروع"})
                job_id="cleanupjob123"
                folder=os.path.join(output_dir,job_id);os.makedirs(folder)
                server.store.create_job(job_id,project_id=project_id,output_dir=folder)
                server.store.update_job(job_id,status="done",progress=100)
                for name in ("scene_0.jpg","title_0.png","clip_0.mp4","vector_0.png","list.txt","final.mp4","script.json","quality.json"):
                    with open(os.path.join(folder,name),"wb") as stream:stream.write(b"temporary-or-final")
                response=self.client.post("/api/storage/cleanup")
                self.assertEqual(response.status_code,200,response.get_json())
                self.assertEqual(response.get_json()["removed_files"],5)
                for name in ("final.mp4","script.json","quality.json"):
                    self.assertTrue(os.path.isfile(os.path.join(folder,name)))
                for name in ("scene_0.jpg","title_0.png","clip_0.mp4","vector_0.png","list.txt"):
                    self.assertFalse(os.path.exists(os.path.join(folder,name)))
            finally:
                server.OUT=old_out


    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"),"FFmpeg/ffprobe unavailable")
    def test_video_upload_frame_preview_project_roundtrip_and_real_mp4_render(self):
        with tempfile.TemporaryDirectory() as media_dir, tempfile.TemporaryDirectory() as output_dir, tempfile.TemporaryDirectory() as source_dir:
            old_uploads,old_out=server.UPLOADS,server.OUT
            server.UPLOADS,server.OUT=media_dir,output_dir
            try:
                source=os.path.join(source_dir,"red-source.mp4")
                subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-f","lavfi","-i","color=c=red:s=160x120:r=10:d=2","-c:v","libx264","-pix_fmt","yuv420p",source],check=True,capture_output=True,timeout=30)
                with open(source,"rb") as stream:
                    uploaded=self.client.post("/api/media",data={"file":(io.BytesIO(stream.read()),"red-source.mp4"),"license":"فيديو اختباري مولد محلياً"},content_type="multipart/form-data")
                self.assertEqual(uploaded.status_code,201,uploaded.get_json())
                filename=uploaded.get_json()["filename"]
                project={"title":"اختبار خلفية الفيديو","topic":"اختبار","duration":2,"style":"documentary","profile":"vertical","quality":"draft",
                         "scenes":[{"duration":2,"narration":"مشهد اختبار","visual":"خلفية فيديو حمراء","caption":"اختبار","subtitle":"إطار فيديو","media_filename":filename,"media_timestamp":0.5}]}
                project_id=server.store.save_project(project)
                project["scenes"][0]["media_timestamp"]=3
                server.store.save_project(project,project_id)
                invalid_preview=self.client.get(f"/api/projects/{project_id}/scenes/0/preview")
                self.assertEqual(invalid_preview.status_code,400)
                project["scenes"][0]["media_timestamp"]=0.5
                server.store.save_project(project,project_id)
                preview=self.client.get(f"/api/projects/{project_id}/scenes/0/preview")
                self.assertEqual(preview.status_code,200,preview.get_data()[:200])
                self.assertEqual(preview.mimetype,"image/jpeg")
                with Image.open(io.BytesIO(preview.data)) as rendered:
                    red,green,blue=rendered.convert("RGB").getpixel((300,300))
                    self.assertGreater(red,green*2)
                exported=self.client.get(f"/api/projects/{project_id}/export")
                self.assertEqual(exported.status_code,200)
                imported=self.client.post("/api/projects/import",data={"file":(io.BytesIO(exported.data),"video-project.zip")},content_type="multipart/form-data")
                self.assertEqual(imported.status_code,201,imported.get_json())
                restored=server.store.get_project(imported.get_json()["id"])["data"]["scenes"][0]
                self.assertTrue(restored["media_filename"].endswith(".mp4"))
                self.assertEqual(restored["media_timestamp"],0.5)
                self.assertEqual(self.client.get(f"/api/projects/{imported.get_json()['id']}/scenes/0/preview").status_code,200)
                job_id=server.store.create_job(project_id=project_id,output_dir=os.path.join(output_dir,"unused"))
                server._run_job(job_id,project,__import__("threading").Event())
                job=server.store.get_job(job_id)
                self.assertEqual(job["status"],"done",job.get("error"))
                final=os.path.join(output_dir,job_id,"final.mp4")
                report=server.probe_media(final)
                self.assertTrue(report["ok"],report)
                self.assertEqual((report["video"]["width"],report["video"]["height"]),(1080,1920))
            finally:
                server.UPLOADS,server.OUT=old_uploads,old_out

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"),"FFmpeg/ffprobe unavailable")
    @unittest.skipUnless(shutil.which("espeak-ng") or shutil.which("espeak"),"local eSpeak engine unavailable")
    def test_local_tts_asset_is_saved_and_selected_by_audio_mixer(self):
        if "ar" not in server.discover_audio().get("arabic_voice_ids",[]):
            self.skipTest("No installed Arabic eSpeak voice")
        with tempfile.TemporaryDirectory() as media_dir,tempfile.TemporaryDirectory() as output_dir:
            old_uploads,old_out=server.UPLOADS,server.OUT
            server.UPLOADS,server.OUT=media_dir,output_dir
            try:
                generated=self.client.post("/api/audio/synthesize",json={"text":"هذا اختبار صوت عربي محلي داخل الاستوديو","speed":155,"pitch":50})
                self.assertEqual(generated.status_code,201,generated.get_json())
                asset=generated.get_json()["asset"]
                audio_path=os.path.join(media_dir,asset["filename"])
                self.assertTrue(os.path.isfile(audio_path))
                preview_response=self.client.get(generated.get_json()["preview_url"])
                self.assertEqual(preview_response.status_code,200)
                preview_response.close()
                pid=server.store.save_project({"title":"دمج التعليق المحلي"})
                job_id="localttsjob123"
                folder=os.path.join(output_dir,job_id);os.makedirs(folder)
                server.store.create_job(job_id,project_id=pid,output_dir=folder)
                server.store.update_job(job_id,status="done",progress=100)
                video=os.path.join(folder,"final.mp4")
                subprocess.run(["ffmpeg","-y","-f","lavfi","-i","color=c=navy:s=320x240:r=24:d=4","-c:v","libx264","-pix_fmt","yuv420p",video],check=True,capture_output=True,timeout=30)
                mixed=self.client.post(f"/api/jobs/{job_id}/mix-audio",data={"narration_asset":asset["filename"]})
                self.assertEqual(mixed.status_code,200,mixed.get_json())
                self.assertTrue(mixed.get_json()["has_audio"])
            finally:
                server.UPLOADS,server.OUT=old_uploads,old_out

    def test_audio_mix_api_replaces_video_only_after_validation(self):
        with tempfile.TemporaryDirectory() as out:
            old_out=server.OUT; server.OUT=out
            try:
                pid=server.store.save_project({"title":"audio api test"})
                job_id="mixjob123"
                server.store.create_job(job_id,project_id=pid)
                server.store.update_job(job_id,status="done",progress=100)
                folder=os.path.join(out,job_id); os.makedirs(folder)
                video=os.path.join(folder,"final.mp4")
                voice=os.path.join(out,"voice.wav")
                subprocess.run(["ffmpeg","-y","-f","lavfi","-i","color=c=navy:s=320x240:r=24:d=2","-c:v","libx264","-pix_fmt","yuv420p",video],check=True,capture_output=True)
                subprocess.run(["ffmpeg","-y","-f","lavfi","-i","sine=frequency=440:duration=1","-c:a","pcm_s16le",voice],check=True,capture_output=True)
                with open(voice,"rb") as stream:
                    response=self.client.post("/api/jobs/"+job_id+"/mix-audio",data={"narration":(io.BytesIO(stream.read()),"voice.wav"),"fade_in":"0.1","fade_out":"0.1","normalize":"true"},content_type="multipart/form-data")
                self.assertEqual(response.status_code,200,response.get_json())
                self.assertTrue(response.get_json()["has_audio"])
                self.assertGreaterEqual(response.get_json()["duration"],1.9)
            finally:
                server.OUT=old_out

    def test_persistent_job_history_exposes_only_existing_whitelisted_downloads(self):
        with tempfile.TemporaryDirectory() as output_dir:
            old_out=server.OUT;server.OUT=output_dir
            try:
                with patch("app.server.threading.Thread.start"):
                    created=self.client.post("/api/projects",json={"topic":"سجل التنزيلات","duration":15}).get_json()
                job_id=created["job_id"]
                folder=os.path.join(output_dir,job_id);os.makedirs(folder)
                with open(os.path.join(folder,"final.mp4"),"wb") as stream:stream.write(b"verified placeholder bytes")
                with open(os.path.join(folder,"private.db"),"wb") as stream:stream.write(b"private")
                server.store.update_job(job_id,status="done",progress=100,output_dir=folder)
                response=self.client.get("/api/jobs")
                self.assertEqual(response.status_code,200)
                job=next(item for item in response.get_json()["jobs"] if item["id"]==job_id)
                self.assertEqual(job["project_title"],"سجل التنزيلات")
                self.assertEqual(job["downloads"],["final.mp4"])
            finally:
                server.OUT=old_out

    def test_job_cancel_and_retry_are_persisted(self):
        with patch("app.server.threading.Thread.start"):
            created=self.client.post("/api/projects",json={"topic":"اختبار الإلغاء","duration":15}).get_json()
            job_id=created["job_id"]
            cancelled=self.client.post("/api/jobs/"+job_id+"/cancel")
            self.assertEqual(cancelled.status_code,200)
            self.assertEqual(server.store.get_job(job_id)["status"],"cancelled")
            retried=self.client.post("/api/jobs/"+job_id+"/retry")
        self.assertEqual(retried.status_code,202)
        new_id=retried.get_json()["job_id"]
        self.assertEqual(server.store.get_job(new_id)["status"],"queued")
        server.CANCEL_EVENTS.clear()

    def test_valid_image_upload_is_verified_and_listed(self):
        with tempfile.TemporaryDirectory() as media_dir:
            old=server.UPLOADS
            server.UPLOADS=media_dir
            try:
                image=Image.new("RGB",(8,8),"blue")
                stream=io.BytesIO()
                image.save(stream,format="PNG")
                stream.seek(0)
                response=self.client.post("/api/media",data={
                    "file":(stream,"sample.png"),"license":"صورة أملكها"
                },content_type="multipart/form-data")
                self.assertEqual(response.status_code,201,response.get_json())
                self.assertTrue(os.path.isfile(os.path.join(media_dir,response.get_json()["filename"])))
                self.assertEqual(len(self.client.get("/api/media").get_json()["assets"]),1)
                replacement=Image.new("RGB",(8,8),"red")
                second=io.BytesIO(); replacement.save(second,format="PNG"); second.seek(0)
                replaced=self.client.put("/api/media/"+response.get_json()["filename"],data={
                    "file":(second,"replacement.png"),"license":"ترخيص محدث"
                },content_type="multipart/form-data")
                self.assertEqual(replaced.status_code,200,replaced.get_json())
                self.assertEqual(replaced.get_json()["license"],"ترخيص محدث")
                with patch("app.server.threading.Thread.start"):
                    created=self.client.post("/api/projects",json={"topic":"صورة خلفية","duration":15}).get_json()
                project=self.client.get("/api/projects/"+created["id"]).get_json()["project"]["data"]
                project["scenes"][0]["media_filename"]=response.get_json()["filename"]
                saved=self.client.put("/api/projects/"+created["id"],json=project)
                self.assertEqual(saved.status_code,200)
                preview=self.client.get(f"/api/projects/{created['id']}/scenes/0/preview")
                self.assertEqual(preview.status_code,200)
                exported=self.client.get("/api/projects/"+created["id"]+"/export")
                self.assertEqual(exported.status_code,200)
                self.assertEqual(exported.mimetype,"application/zip")
                imported=self.client.post("/api/projects/import",data={"file":(io.BytesIO(exported.data),"backup.zip")},content_type="multipart/form-data")
                self.assertEqual(imported.status_code,201,imported.get_json())
                imported_project=self.client.get("/api/projects/"+imported.get_json()["id"]).get_json()["project"]["data"]
                imported_filename=imported_project["scenes"][0]["media_filename"]
                self.assertNotEqual(imported_filename,response.get_json()["filename"])
                self.assertTrue(os.path.isfile(os.path.join(media_dir,imported_filename)))
                imported_preview=self.client.get(f"/api/projects/{imported.get_json()['id']}/scenes/0/preview")
                self.assertEqual(imported_preview.status_code,200)
                server.CANCEL_EVENTS.clear()
            finally:
                server.UPLOADS=old

if __name__=="__main__": unittest.main()
