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

def mix_audio(video_path,narration_path,output_path,music_path=None,
              narration_volume=1.0,music_volume=0.18,narration_start=0,
              trim_start=0,trim_end=None,fade_in=0,fade_out=0,
              ducking=False,normalize=False):
    """Mix user-provided tracks locally; optional trim, sync, fades, ducking and loudness normalization."""
    if not shutil.which("ffmpeg"): raise RuntimeError("FFmpeg غير مثبت")
    for path in (video_path,narration_path,music_path):
        if path and not os.path.isfile(path): raise FileNotFoundError(path)
    from engine.quality import probe_media
    video_info=probe_media(video_path)
    if not video_info["ok"]: raise RuntimeError("تعذر قراءة مدة الفيديو")
    duration=float(video_info["duration"])
    nv=max(0.0,min(2.0,float(narration_volume)))
    mv=max(0.0,min(1.0,float(music_volume)))
    start=max(0.0,min(duration,float(narration_start)))
    cut_start=max(0.0,float(trim_start))
    cut_end=float(trim_end) if trim_end not in (None,"") else None
    if cut_end is not None and cut_end<=cut_start:
        raise ValueError("نهاية القص يجب أن تكون بعد بدايته")
    fin=max(0.0,min(10.0,float(fade_in),duration))
    fout=max(0.0,min(10.0,float(fade_out),duration))
    voice_filters=[]
    if cut_end is None:
        if cut_start: voice_filters.append(f"atrim=start={cut_start}")
    else:
        voice_filters.append(f"atrim=start={cut_start}:end={cut_end}")
    voice_filters += ["asetpts=PTS-STARTPTS",f"volume={nv}"]
    if start: voice_filters.append(f"adelay={int(start*1000)}:all=1")
    voice_filters.append("apad")
    filters=["[1:a]"+",".join(voice_filters)+"[voice]"]
    if music_path:
        filters.append(f"[2:a]volume={mv}[music]")
        if ducking:
            filters.append("[voice]asplit=2[voice_sc][voice_mix]")
            filters.append("[music][voice_sc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=250[ducked]")
            filters.append("[voice_mix][ducked]amix=inputs=2:duration=first:dropout_transition=2[mixed]")
        else:
            filters.append("[voice][music]amix=inputs=2:duration=first:dropout_transition=2[mixed]")
    else:
        filters.append("[voice]anull[mixed]")
    last="mixed"
    if normalize:
        filters.append(f"[{last}]loudnorm=I=-16:TP=-1.5:LRA=11[normalized]")
        last="normalized"
    if fin:
        filters.append(f"[{last}]afade=t=in:st=0:d={fin}[fadein]")
        last="fadein"
    if fout:
        fade_start=max(0.0,duration-fout)
        filters.append(f"[{last}]afade=t=out:st={fade_start}:d={fout}[fadeout]")
        last="fadeout"
    args=["ffmpeg","-y","-i",video_path,"-i",narration_path]
    if music_path: args += ["-stream_loop","-1","-i",music_path]
    args += ["-filter_complex",";".join(filters),"-map","0:v:0","-map",f"[{last}]",
             "-c:v","copy","-c:a","aac","-b:a","192k","-shortest",output_path]
    result=subprocess.run(args,capture_output=True,text=True,check=False,timeout=3600)
    if result.returncode:
        raise RuntimeError("فشل FFmpeg في معالجة الصوت: "+result.stderr[-4000:])
    if not os.path.isfile(output_path) or os.path.getsize(output_path)<1024:
        raise RuntimeError("ملف الصوت النهائي مفقود أو تالف")
    return output_path
