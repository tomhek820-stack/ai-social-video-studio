"""Local audio capability discovery and safe FFmpeg audio processing."""
import os
import shutil
import subprocess

def discover_audio():
    engines={}
    for name in ("ffmpeg","ffprobe","piper","espeak-ng","espeak"):
        engines[name]=shutil.which(name)
    voices=[]
    for binary in (engines.get("espeak-ng"),engines.get("espeak")):
        if binary:
            try:
                p=subprocess.run([binary,"--voices"],capture_output=True,text=True,timeout=10)
                voices=[line.strip() for line in p.stdout.splitlines() if "ar" in line.lower()]
                break
            except (OSError,subprocess.SubprocessError):
                pass
    return {"binaries":engines,"arabic_voices":voices,
            "tts_available":bool(voices),"manual_audio_supported":bool(engines["ffmpeg"])}

def mix_audio(video_path, narration_path, output_path, music_path=None,
              narration_volume=1.0, music_volume=0.18):
    """Mix supplied audio tracks; no network access and no implicit TTS."""
    if not shutil.which("ffmpeg"): raise RuntimeError("FFmpeg غير مثبت")
    for path in (video_path,narration_path,music_path):
        if path and not os.path.isfile(path): raise FileNotFoundError(path)
    nv=max(0.0,min(2.0,float(narration_volume)))
    mv=max(0.0,min(1.0,float(music_volume)))
    args=["ffmpeg","-y","-i",video_path,"-i",narration_path]
    if music_path: args += ["-stream_loop","-1","-i",music_path]
    if music_path:
        filt=f"[1:a]volume={nv},apad[voice];[2:a]volume={mv}[music];[voice][music]amix=inputs=2:duration=first:dropout_transition=2[a]"
    else:
        filt=f"[1:a]volume={nv},apad[a]"
    args += ["-filter_complex",filt,"-map","0:v:0","-map","[a]","-c:v","copy","-c:a","aac","-b:a","192k","-shortest",output_path]
    subprocess.run(args,capture_output=True,text=True,check=True,timeout=3600)
    return output_path
