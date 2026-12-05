import os
import socket
import subprocess
import sys
import tempfile
import time
import unittest
import urllib.error
import urllib.request

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright=None

ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

@unittest.skipIf(sync_playwright is None,"Install requirements-dev.txt for real-browser interaction tests")
class BrowserInteractionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory(prefix="studio-browser-")
        cls.env=os.environ.copy()
        cls.env.update({
            "STUDIO_DB":os.path.join(cls.temp.name,"studio.sqlite3"),
            "STUDIO_OUT":os.path.join(cls.temp.name,"output"),
            "STUDIO_UPLOADS":os.path.join(cls.temp.name,"uploads"),
        })
        os.makedirs(cls.env["STUDIO_OUT"],exist_ok=True)
        os.makedirs(cls.env["STUDIO_UPLOADS"],exist_ok=True)
        with socket.socket() as sock:
            sock.bind(("127.0.0.1",0))
            cls.port=sock.getsockname()[1]
        cls.env["PORT"]=str(cls.port)
        setup="""
import os
from engine.store import Store
from engine.script_writer import make_project
project=make_project("اختبار تفاعل المتصفح",30)
project["scenes"]=project["scenes"][:3]
for index,scene in enumerate(project["scenes"]):
    scene["caption"]="مشهد اختبار "+str(index+1)
Store(os.environ["STUDIO_DB"]).save_project(project)
"""
        subprocess.run([sys.executable,"-c",setup],cwd=ROOT,env=cls.env,
                       capture_output=True,text=True,check=True,timeout=20)
        cls.server=subprocess.Popen([sys.executable,"-m","app.server"],cwd=ROOT,env=cls.env,
                                    stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        base=f"http://127.0.0.1:{cls.port}"
        deadline=time.monotonic()+20
        while time.monotonic()<deadline:
            if cls.server.poll() is not None:
                raise RuntimeError("Flask server exited before browser test startup")
            try:
                with urllib.request.urlopen(base+"/health",timeout=1) as response:
                    if response.status==200: break
            except urllib.error.HTTPError as response:
                if response.code==503: break
                time.sleep(0.2)
            except (OSError,urllib.error.URLError):
                time.sleep(0.2)
        else:
            cls.server.terminate()
            raise RuntimeError("Flask server did not become ready for browser tests")
        cls.base=base

    @classmethod
    def tearDownClass(cls):
        if hasattr(cls,"server") and cls.server.poll() is None:
            cls.server.terminate()
            try: cls.server.wait(timeout=5)
            except subprocess.TimeoutExpired:
                cls.server.kill();cls.server.wait(timeout=5)
        if hasattr(cls,"temp"): cls.temp.cleanup()

    def setUp(self):
        self.playwright=sync_playwright().start()
        self.browser=None
        self.context=None
        try:
            self.browser=self.playwright.chromium.launch(headless=True)
            self.context=self.browser.new_context(viewport={"width":390,"height":844},locale="ar")
            self.page=self.context.new_page()
            self.page_errors=[]
            self.console_errors=[]
            self.page.on("pageerror",lambda error:self.page_errors.append(str(error)))
            self.page.on("console",lambda message:self.console_errors.append(message.text) if message.type=="error" else None)
            response=self.page.goto(self.base,wait_until="networkidle",timeout=30000)
            if response is None or response.status>=400:
                raise RuntimeError("Dashboard HTTP response failed: "+str(response.status if response else "no response"))
            try:
                self.page.get_by_role("button",name="فتح وتعديل").first.wait_for(timeout=7000)
            except Exception as error:
                state=self.page.evaluate("""() => ({
                    ready:document.readyState,
                    scripts:document.scripts.length,
                    projectButtons:document.querySelectorAll('#projects button').length,
                    pageTitle:document.title,
                    body:document.body.innerText.slice(0,500)
                })""")
                raise RuntimeError("Dashboard JavaScript did not render project controls; "
                    +"page errors="+repr(self.page_errors)
                    +"; console errors="+repr(self.console_errors)
                    +"; page state="+repr(state)) from error
            self.page.get_by_role("button",name="فتح وتعديل").first.click()
            self.page.locator('[aria-label="الخط الزمني للمشاهد"] [draggable="true"]').first.wait_for()
        except Exception:
            if self.context: self.context.close()
            if self.browser: self.browser.close()
            self.playwright.stop()
            raise

    def tearDown(self):
        self.context.close()
        self.browser.close()
        self.playwright.stop()

    def _project_id(self):
        import sqlite3
        db=sqlite3.connect(self.env["STUDIO_DB"])
        try: return db.execute("SELECT id FROM projects ORDER BY updated_at DESC LIMIT 1").fetchone()[0]
        finally: db.close()

    def _captions(self):
        return self.page.evaluate("activeProject.data.scenes.map(scene=>scene.caption)")

    def _wait_for_captions(self,before):
        self.page.wait_for_function(
            """before => JSON.stringify(activeProject.data.scenes.map(scene=>scene.caption)) !== JSON.stringify(before)""",
            arg=before,timeout=10000)

    def test_html_drag_and_drop_reorders_persisted_scenes(self):
        before=self._captions()
        segments=self.page.locator('[aria-label="الخط الزمني للمشاهد"] [draggable="true"]')
        segments.nth(0).drag_to(segments.nth(2))
        self._wait_for_captions(before)
        after=self._captions()
        self.assertEqual(after,[before[1],before[2],before[0]])
        saved=self.page.evaluate("""async id => {
            const response=await fetch('/api/projects/'+id);
            const payload=await response.json();
            return payload.project.data.scenes.map(scene=>scene.caption);
        }""",self._project_id())
        self.assertEqual(saved,after)

    def test_local_subtitle_font_selection_is_saved_to_the_project(self):
        scene=self.page.locator('[data-scene-index="0"]')
        selector=scene.locator('[data-field="subtitle_font_family"]')
        options=selector.locator('option').evaluate_all("items => items.map(item => item.value)")
        self.assertIn("auto",options)
        selected=next((value for value in options if value!="auto"),"auto")
        selector.select_option(selected)
        scene.get_by_role("button",name="حفظ المشهد").click()
        self.page.wait_for_function(
            """font => activeProject.data.scenes[0].subtitle_font_family === font""",
            arg=selected,timeout=10000)
        saved=self.page.evaluate("""async id => {
            const response=await fetch('/api/projects/'+id);
            const payload=await response.json();
            return payload.project.data.scenes[0].subtitle_font_family;
        }""",self._project_id())
        self.assertEqual(saved,selected)

    def test_project_zip_export_is_a_real_browser_download(self):
        link=self.page.get_by_role("link",name="تصدير المشروع مع الوسائط المستخدمة (ZIP)")
        with self.page.expect_download(timeout=15000) as pending:
            link.click()
        download=pending.value
        self.assertTrue(download.suggested_filename.endswith(".zip"))
        archive_path=download.path()
        self.assertGreater(os.path.getsize(archive_path),0)
        with open(archive_path,"rb") as stream:
            archive_bytes=stream.read()
        import_form=self.page.locator("#import-project")
        import_form.locator('input[type="file"]').set_input_files({
            "name":download.suggested_filename,
            "mimeType":"application/zip",
            "buffer":archive_bytes
        })
        with self.page.expect_response(
            lambda response: response.url.endswith("/api/projects/import"),timeout=10000
        ) as import_response:
            import_form.get_by_role("button",name="استيراد المشروع").click()
        response=import_response.value
        payload=response.json()
        self.assertEqual(response.status,201,payload)
        self.page.wait_for_function(
            "() => document.getElementById('import-result').textContent.includes('تم استيراد المشروع')",
            timeout=5000)

    def test_z_create_render_and_download_real_mp4_from_dashboard(self):
        self.page.locator('#create input[name="topic"]').fill("اختبار دورة إنتاج MP4 من الواجهة")
        self.page.locator('#create input[name="duration"]').fill("15")
        self.page.locator('#create select[name="profile"]').select_option("square")
        self.page.locator('#create select[name="quality"]').select_option("draft")
        with self.page.expect_response(
            lambda response: response.url.endswith("/api/projects") and response.request.method=="POST",
            timeout=15000
        ) as created:
            self.page.locator("#create button").click()
        response=created.value
        payload=response.json()
        self.assertEqual(response.status,201,payload)
        job_id=payload["job_id"]
        self.page.wait_for_function(
            """async id => {
                const response=await fetch('/api/jobs/'+id);
                if(!response.ok)return false;
                const job=await response.json();
                return ['done','error','cancelled'].includes(job.status);
            }""",
            arg=job_id,timeout=180000,polling=1000)
        job=self.page.evaluate(
            """async id => await (await fetch('/api/jobs/'+id)).json()""",job_id)
        self.assertEqual(job["status"],"done",job)
        link=self.page.locator(f'#notice a[href="/download/{job_id}/final.mp4"]')
        link.wait_for(timeout=20000)
        with self.page.expect_download(timeout=20000) as pending:
            link.click()
        download=pending.value
        self.assertTrue(download.suggested_filename.endswith(".mp4"))
        video_path=download.path()
        self.assertGreater(os.path.getsize(video_path),1000)
        probe=subprocess.run(
            ["ffprobe","-v","error","-show_entries",
             "stream=codec_type,codec_name,width,height,r_frame_rate:format=duration",
             "-of","json",video_path],
            capture_output=True,text=True,check=True,timeout=20)
        metadata=__import__("json").loads(probe.stdout)
        video=next(stream for stream in metadata["streams"] if stream["codec_type"]=="video")
        self.assertEqual(video["codec_name"],"h264")
        self.assertEqual((video["width"],video["height"]),(1080,1080))
        self.assertEqual(video["r_frame_rate"],"30/1")
        self.assertGreaterEqual(float(metadata["format"]["duration"]),14.0)
        history=self.page.evaluate(
            """async id => {
                const response=await fetch('/api/jobs');
                const payload=await response.json();
                return payload.jobs.find(item=>item.id===id);
            }""",job_id)
        self.assertEqual(history["status"],"done")
        self.assertIn("final.mp4",history["downloads"])
        self.assertIn("subtitles.srt",history["downloads"])
        srt_path=os.path.join(self.env["STUDIO_OUT"],job_id,"subtitles.srt")
        self.assertGreater(os.path.getsize(srt_path),0)
        with open(srt_path,encoding="utf-8") as stream:
            self.assertIn("-->",stream.read())

    def test_keyboard_reorder_and_browser_preferences_survive_reload(self):
        before=self._captions()
        segments=self.page.locator('[aria-label="الخط الزمني للمشاهد"] [draggable="true"]')
        segments.nth(0).focus()
        segments.nth(0).press("ArrowDown")
        self._wait_for_captions(before)
        self.assertEqual(self._captions(),[before[1],before[0],before[2]])
        self.page.locator("#default-profile").select_option("square")
        self.page.locator("#default-quality").select_option("draft")
        self.page.locator("#save-settings").click()
        self.page.reload(wait_until="networkidle")
        self.assertEqual(self.page.locator("#default-profile").input_value(),"square")
        self.assertEqual(self.page.locator("#default-quality").input_value(),"draft")
