import os
import shutil
import subprocess
import tempfile
import unittest

from engine.audio import discover_audio, mix_audio, synthesize_narration
from engine.quality import probe_media

@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"),"FFmpeg/ffprobe unavailable")
class AudioIntegrationTests(unittest.TestCase):
    def test_manual_narration_mix_creates_verified_audio_stream(self):
        with tempfile.TemporaryDirectory() as d:
            video=os.path.join(d,"silent.mp4")
            voice=os.path.join(d,"voice.wav")
            output=os.path.join(d,"mixed.mp4")
            music=os.path.join(d,"music.wav")
            subprocess.run(["ffmpeg","-y","-f","lavfi","-i","color=c=navy:s=320x240:r=24:d=2","-c:v","libx264","-pix_fmt","yuv420p",video],check=True,capture_output=True)
            subprocess.run(["ffmpeg","-y","-f","lavfi","-i","sine=frequency=440:duration=1","-c:a","pcm_s16le",voice],check=True,capture_output=True)
            subprocess.run(["ffmpeg","-y","-f","lavfi","-i","sine=frequency=220:duration=2","-c:a","pcm_s16le",music],check=True,capture_output=True)
            mix_audio(video,voice,output,music_path=music,narration_volume=0.7,music_volume=0.12,narration_start=0.1,trim_start=0.1,fade_in=0.1,fade_out=0.2,ducking=True,normalize=True)
            report=probe_media(output)
            self.assertTrue(report["ok"],report)
            self.assertTrue(report["has_audio"])
            self.assertEqual(report["video"]["codec_name"],"h264")
            self.assertGreaterEqual(report["duration"],1.9)

    @unittest.skipUnless(shutil.which("espeak-ng") or shutil.which("espeak"),"local eSpeak engine unavailable")
    def test_arabic_espeak_generates_real_wav_and_mixes_into_mp4(self):
        capabilities=discover_audio()
        if "ar" not in capabilities.get("arabic_voice_ids",[]):
            self.skipTest("No installed Arabic eSpeak voice")
        with tempfile.TemporaryDirectory() as d:
            video=os.path.join(d,"silent.mp4")
            voice=os.path.join(d,"arabic.wav")
            output=os.path.join(d,"arabic-with-audio.mp4")
            subprocess.run(["ffmpeg","-y","-f","lavfi","-i","color=c=navy:s=320x240:r=24:d=4","-c:v","libx264","-pix_fmt","yuv420p",video],check=True,capture_output=True,timeout=30)
            result=synthesize_narration("مرحباً بكم في استوديو صناعة الفيديو. هذا اختبار محلي للصوت العربي.",voice,voice="ar",speed=155,pitch=50)
            self.assertTrue(os.path.isfile(voice))
            self.assertGreater(result["duration"],0)
            with open(voice,"rb") as stream:self.assertEqual(stream.read(4),b"RIFF")
            mix_audio(video,voice,output)
            report=probe_media(output)
            self.assertTrue(report["ok"],report)
            self.assertTrue(report["has_audio"])
            self.assertGreaterEqual(report["duration"],3.9)

    def test_audio_discovery_is_local_and_reports_tool_presence(self):
        result=discover_audio()
        self.assertIn("ffmpeg",result["binaries"])
        self.assertIn("arabic_voices",result)
        self.assertIsInstance(result["tts_available"],bool)

if __name__=="__main__": unittest.main()
