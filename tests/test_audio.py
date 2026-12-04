import os
import shutil
import subprocess
import tempfile
import unittest

from engine.audio import discover_audio, mix_audio
from engine.quality import probe_media

@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"),"FFmpeg/ffprobe unavailable")
class AudioIntegrationTests(unittest.TestCase):
    def test_manual_narration_mix_creates_verified_audio_stream(self):
        with tempfile.TemporaryDirectory() as d:
            video=os.path.join(d,"silent.mp4")
            voice=os.path.join(d,"voice.wav")
            output=os.path.join(d,"mixed.mp4")
            subprocess.run(["ffmpeg","-y","-f","lavfi","-i","color=c=navy:s=320x240:r=24:d=2","-c:v","libx264","-pix_fmt","yuv420p",video],check=True,capture_output=True)
            subprocess.run(["ffmpeg","-y","-f","lavfi","-i","sine=frequency=440:duration=1","-c:a","pcm_s16le",voice],check=True,capture_output=True)
            mix_audio(video,voice,output,narration_volume=0.7)
            report=probe_media(output)
            self.assertTrue(report["ok"],report)
            self.assertTrue(report["has_audio"])
            self.assertEqual(report["video"]["codec_name"],"h264")
            self.assertGreaterEqual(report["duration"],1.9)

    def test_audio_discovery_is_local_and_reports_tool_presence(self):
        result=discover_audio()
        self.assertIn("ffmpeg",result["binaries"])
        self.assertIn("arabic_voices",result)
        self.assertIsInstance(result["tts_available"],bool)

if __name__=="__main__": unittest.main()
