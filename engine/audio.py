"""Local audio capability discovery and safe FFmpeg audio processing."""
import os
import json
import shutil
import subprocess

def discover_audio():
    engines={}
    for name in ("ffmpeg","ffprobe","piper","espeak-ng","espeak"):
        engines[name]=shutil.which(name)
    voices=[];voice_ids=[]
    for binary in (engines.get("espeak-ng"),engines.get("espeak")):
        if binary:
            try:
                p=subprocess.run([binary,"--voices"],capture_output=True,text=True,timeout=10)
                for line in p.stdout.splitlines():
                    columns=line.split()
                    if len(columns)>1 and (columns[1].lower()=="ar" or columns[1].lower().startswith("ar-")):
                        voices.append(line.strip())
                        voice_ids.append("ar")
                break
            except (OSError,subprocess.SubprocessError):
                pass
    return {"binaries":engines,"arabic_voices":voices,"arabic_voice_ids":sorted(set(voice_ids)),
            "tts_available":bool(voice_ids),"manual_audio_supported":bool(engines["ffmpeg"])}

def synthesize_narration(text,output_path,voice="ar",speed=155,pitch=50):
    """Synthesize Arabic speech with an installed local eSpeak voice; never uses a network service."""
    text=str(text or "").strip()
    if not text: raise ValueError("نص التعليق الصوتي فارغ")
    if len(text)>8000: raise ValueError("نص التعليق الصوتي يتجاوز 8000 حرف")
    binary=shutil.which("espeak-ng") or shutil.which("espeak")
    if not binary: raise RuntimeError("لم يتم العثور على eSpeak NG/eSpeak محلياً؛ ثبّت المحرك أو ارفع تسجيلاً صوتياً")
    capabilities=discover_audio()
    if voice not in capabilities.get("arabic_voice_ids",[]):
        raise ValueError("الصوت العربي المحدد غير مثبت على هذا الجهاز")
    try:
        speed=int(speed);pitch=int(pitch)
    except (TypeError,ValueError):
        raise ValueError("سرعة الصوت وطبقته يجب أن تكونا أرقاماً صحيحة")
    if not 80<=speed<=260: raise ValueError("سرعة النطق يجب أن تكون بين 80 و260")
    if not 0<=pitch<=99: raise ValueError("طبقة الصوت يجب أن تكون بين 0 و99")
    os.makedirs(os.path.dirname(os.path.abspath(output_path)),exist_ok=True)
    command=[binary,"-v",voice,"-s",str(speed),"-p",str(pitch),"-w",output_path,"--stdin"]
    try:
        result=subprocess.run(command,input=text,capture_output=True,text=True,timeout=120,check=False)
    except subprocess.TimeoutExpired as exc:
        if os.path.exists(output_path): os.remove(output_path)
        raise RuntimeError("تجاوز توليد التعليق الصوتي مهلة 120 ثانية") from exc
    if result.returncode or not os.path.isfile(output_path) or os.path.getsize(output_path)<128:
        if os.path.exists(output_path): os.remove(output_path)
        raise RuntimeError("تعذر توليد الصوت المحلي: "+(result.stderr or result.stdout)[-1200:])
    probe=subprocess.run(["ffprobe","-v","error","-show_entries","stream=codec_type,sample_rate,channels:format=duration","-of","json",output_path],capture_output=True,text=True,timeout=20,check=False)
    try:
        report=json.loads(probe.stdout);stream=next((item for item in report.get("streams",[]) if item.get("codec_type")=="audio"),None)
        duration=float(report.get("format",{}).get("duration",0))
    except (ValueError,TypeError,StopIteration):
        stream=None;duration=0
    if probe.returncode or not stream or duration<=0:
        if os.path.exists(output_path): os.remove(output_path)
        raise RuntimeError("ملف WAV الناتج لا يحتوي على مسار صوت صالح")
    return {"path":output_path,"duration":duration,"voice":voice,"sample_rate":stream.get("sample_rate")}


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
