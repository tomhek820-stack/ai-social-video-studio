"""Render the first Abu Mohammed Tech short using only local open-source tools."""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from engine.quality import probe_media, validate_project
from engine.renderer import render
from engine.script_writer import make_project
from engine.subtitles import make_srt

OUT = ROOT / "output" / "abu-mohammed-tech-first-video"
OUT.mkdir(parents=True, exist_ok=True)

scenes = [
    ("هل تمنح التطبيقات صلاحياتها دون أن تنتبه؟", "تكنولوجيا هاتف أذونات تطبيقات", "راجع الأذونات قبل الضغط على سماح.", "افتتاحية"),
    ("أولاً: إذن الموقع", "مدينة تكنولوجيا موقع GPS", "اختر السماح أثناء الاستخدام فقط عندما يكفي ذلك.", "الموقع"),
    ("ثانياً: الميكروفون", "تكنولوجيا صوت ميكروفون موجات", "لا تمنحه إلا لتطبيق يحتاج التسجيل أو المكالمات.", "الميكروفون"),
    ("ثالثاً: جهات الاتصال", "مدينة تكنولوجيا بيانات اتصال", "اسأل: هل يحتاج التطبيق فعلاً إلى جهات اتصالك؟", "جهات الاتصال"),
    ("افتح الإعدادات ثم أذونات التطبيقات", "تكنولوجيا هاتف إعدادات تطبيقات", "أوقف الصلاحيات التي لا تحتاجها.", "خطوات عملية"),
    ("أبو محمد تك", "تكنولوجيا ذكاء اصطناعي مستقبل", "التقنية في خدمتك، وليس العكس.", "الخلاصة"),
]
narration = [
    "هل تمنح كل تطبيق صلاحياته دون أن تنتبه؟ قبل أن تضغط على سماح، راجع ثلاثة أذونات.",
    "أولاً: الموقع. اختر السماح أثناء الاستخدام فقط إذا كان ذلك كافياً.",
    "ثانياً: الميكروفون. لا تمنحه إلا للتطبيقات التي تحتاج التسجيل أو المكالمات.",
    "ثالثاً: جهات الاتصال. اسأل نفسك: هل يحتاج التطبيق فعلاً إلى الوصول إليها؟",
    "افتح إعدادات هاتفك، وراجع أذونات التطبيقات، وأوقف ما لا تحتاجه.",
    "تابع أبو محمد تك. التقنية في خدمتك، وليس العكس.",
]
durations = [5, 5, 5, 5, 5, 5]
project = make_project("لا تمنح التطبيقات هذه الأذونات الثلاثة!", 30, "education")
project.update({"profile": "vertical", "quality": "standard", "duration": 30})
project["brief"] = "فيديو توعوي عربي لمستخدمي Android عن تقليل أذونات التطبيقات إلى الحد اللازم."
project["research_notes"] = "إرشاد عام: مراجعة أذونات الموقع والميكروفون وجهات الاتصال من إعدادات Android. لا يدعي الفيديو أن التطبيقات تتجسس أو تسجل دون دليل."
project["references"] = ["إعدادات Android > الخصوصية > مدير الأذونات (قد تختلف التسميات حسب إصدار الهاتف والشركة المصنعة)."]
project["scenes"] = []
for i, ((caption, visual, subtitle, lower), spoken, duration) in enumerate(zip(scenes, narration, durations)):
    project["scenes"].append({
        "number": i + 1, "role": ["opening", "context", "detail", "detail", "insight", "ending"][i],
        "duration": duration, "narration": spoken, "visual": visual,
        "caption": caption, "lower_third": lower,
        "title_animation": "slide_up" if i == 0 else ("pop_in" if i == 5 else "fade"),
        "style": "education",
        "camera_movement": ["slow_zoom", "pan_left", "pan_right", "slow_zoom", "pan_left", "static"][i],
        "transition": "cut", "subtitle": subtitle,
        "subtitle_position": "lower", "subtitle_color": "white",
        "subtitle_font_size": 42, "subtitle_bg_opacity": 175,
        "subtitle_outline_width": 2, "subtitle_shadow_blur": 2,
        "background_audio": {"enabled": False, "volume": 0.0},
    })

report = validate_project(project)
if not report["ok"]:
    raise SystemExit("PROJECT_VALIDATION_FAILED: " + "; ".join(report["errors"]))
with (OUT / "script.json").open("w", encoding="utf-8") as f:
    json.dump(project, f, ensure_ascii=False, indent=2)
(OUT / "narration.txt").write_text("\n".join(narration), encoding="utf-8")
make_srt(project["scenes"], str(OUT / "subtitles.srt"))
video = render(project, str(OUT / "render"))
probe = probe_media(video)
if not probe.get("ok") or (probe.get("video", {}).get("width"), probe.get("video", {}).get("height")) != (1080, 1920):
    raise SystemExit("VIDEO_PROBE_FAILED: " + json.dumps(probe, ensure_ascii=False))
if abs(probe.get("duration", 0) - 30) > 1.0:
    raise SystemExit("VIDEO_DURATION_FAILED: " + str(probe.get("duration")))

# Add an explicitly disclosed local synthetic Arabic narration when the voice is available.
voice_note = "لم تتم إضافة تعليق صوتي؛ يلزم تسجيل بشري عربي قبل النشر."
if shutil.which("espeak-ng"):
    voice = subprocess.run(["espeak-ng", "--voices=ar"], capture_output=True, text=True)
    if voice.returncode == 0 and "ar" in (voice.stdout + voice.stderr).lower():
        wav = str(OUT / "narration.wav")
        text = " ".join(narration)
        subprocess.run(["espeak-ng", "-v", "ar", "-s", "155", "-a", "170", "-w", wav, text], check=True)
        muxed = str(OUT / "final-with-voice.mp4")
        subprocess.run([
            "ffmpeg", "-y", "-i", video, "-i", wav,
            "-filter_complex", "[1:a]apad,atrim=0:30,volume=1.0[a]",
            "-map", "0:v:0", "-map", "[a]", "-c:v", "copy",
            "-c:a", "aac", "-b:a", "160k", "-t", "30",
            "-movflags", "+faststart", muxed
        ], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        final = muxed
        voice_note = "تمت إضافة تعليق عربي محلي اصطناعي عبر eSpeak NG؛ يُنصح باستبداله بتسجيل بشري طبيعي قبل النشر."
    else:
        final = video
else:
    final = video

final_probe = probe_media(final)
if not final_probe.get("ok") or not final_probe.get("has_audio"):
    raise SystemExit("FINAL_AUDIO_OR_VIDEO_VALIDATION_FAILED: " + json.dumps(final_probe, ensure_ascii=False))
if (final_probe.get("video", {}).get("width"), final_probe.get("video", {}).get("height")) != (1080, 1920):
    raise SystemExit("FINAL_RESOLUTION_FAILED")
quality = {
    "ok": True, "file": os.path.basename(final),
    "duration_seconds": final_probe["duration"],
    "width": final_probe["video"]["width"], "height": final_probe["video"]["height"],
    "frame_rate": final_probe["video"].get("r_frame_rate"),
    "video_codec": final_probe["video"].get("codec_name"),
    "has_audio": final_probe["has_audio"],
    "scene_count": len(project["scenes"]),
    "voice_note": voice_note,
    "project_warnings": report["warnings"],
}
(OUT / "quality.json").write_text(json.dumps(quality, ensure_ascii=False, indent=2), encoding="utf-8")
# Extract representative frames for human visual review.
for label, second in [("start", 1), ("middle", 15), ("end", 28)]:
    subprocess.run(["ffmpeg", "-y", "-ss", str(second), "-i", final, "-frames:v", "1", str(OUT / f"frame-{label}.jpg")],
                   check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
print("FINAL_VIDEO=" + final)
print("QUALITY=" + json.dumps(quality, ensure_ascii=False))
