import json
import os
import subprocess
import sys
import tempfile
import unittest

from engine.quality import probe_media

class RenderCliTests(unittest.TestCase):
    def test_offline_system_check_script(self):
        script=os.path.join(os.path.dirname(os.path.dirname(__file__)),"scripts","check_system.py")
        result=subprocess.run([sys.executable,script],capture_output=True,text=True,timeout=30)
        self.assertEqual(result.returncode,0,result.stdout+result.stderr)
        report=json.loads(result.stdout)
        self.assertTrue(report["modules"]["flask"])
        self.assertTrue(report["binaries"]["ffprobe"])

    def test_cli_creates_complete_verified_render_package(self):
        with tempfile.TemporaryDirectory() as output:
            script=os.path.join(os.path.dirname(os.path.dirname(__file__)),"scripts","render_video.py")
            result=subprocess.run([
                sys.executable,script,"--topic","اختبار حزمة الرندر","--duration","15",
                "--style","education","--profile","square","--quality","draft","--output",output
            ],capture_output=True,text=True,timeout=300)
            self.assertEqual(result.returncode,0,result.stderr)
            folders=[os.path.join(output,name) for name in os.listdir(output)]
            self.assertEqual(len(folders),1)
            folder=folders[0]
            for name in ("final.mp4","script.json","subtitles.srt","quality.json"):
                self.assertTrue(os.path.isfile(os.path.join(folder,name)),name)
            media=probe_media(os.path.join(folder,"final.mp4"))
            self.assertTrue(media["ok"],media)
            self.assertEqual((media["video"]["width"],media["video"]["height"]),(1080,1080))
            with open(os.path.join(folder,"quality.json"),encoding="utf-8") as stream:
                self.assertTrue(json.load(stream)["render"]["ok"])

if __name__=="__main__": unittest.main()
