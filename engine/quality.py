"""Deterministic local project and media quality checks."""
import json
import os
import re
import math
import shutil
import subprocess

PROFILES={"vertical":(1080,1920),"landscape":(1920,1080),"square":(1080,1080)}

def validate_project(project):
    errors=[]; warnings=[]
    scenes=project.get("scenes") if isinstance(project,dict) else None
    if not isinstance(scenes,list) or not scenes: errors.append("لا توجد مشاهد")
    else:
        seen=set(); total=0
        for i,s in enumerate(scenes,1):
            if not isinstance(s,dict): errors.append(f"المشهد {i}: بيانات غير صالحة"); continue
            narration=str(s.get("narration","")).strip()
            visual=str(s.get("visual","")).strip()
            if not narration: errors.append(f"المشهد {i}: التعليق الصوتي فارغ")
            if not visual: errors.append(f"المشهد {i}: الوصف البصري فارغ")
            key=re.sub(r"\s+"," ",(narration+" "+visual).lower())
            if key in seen: warnings.append(f"المشهد {i}: محتوى مكرر")
            seen.add(key)
            try: duration=float(s.get("duration",0))
            except (TypeError,ValueError): duration=0
            if duration<=0 or duration>600: errors.append(f"المشهد {i}: مدة غير صالحة")
            movement=s.get("camera_movement","slow_zoom")
            if movement not in {"slow_zoom","pan_left","pan_right","static","parallax"}:
                errors.append(f"المشهد {i}: حركة كاميرا غير مدعومة")
            if movement=="parallax" and not str(s.get("svg_overlay","")).strip():
                errors.append(f"المشهد {i}: حركة العمق المتوازي تتطلب طبقة SVG أمامية")
            if s.get("transition","cut") not in {"cut","crossfade","fade"}:
                errors.append(f"المشهد {i}: انتقال غير مدعوم")
            if s.get("title_animation","fade") not in {"slide_up","slide_right","fade","static","pop_in","typewriter"}:
                errors.append(f"المشهد {i}: حركة عنوان غير مدعومة")
            if len(str(s.get("lower_third",""))) > 80:
                warnings.append(f"المشهد {i}: نص الشريط السفلي طويل")
            svg_overlay=s.get("svg_overlay","")
            if svg_overlay:
                try:
                    from engine.svg_overlay import parse_svg_overlay
                    parse_svg_overlay(svg_overlay)
                except ValueError as exc:
                    errors.append(f"المشهد {i}: طبقة SVG غير صالحة — {exc}")
            try: transition_duration=float(s.get("transition_duration",0.6))
            except (TypeError,ValueError): transition_duration=-1
            if not math.isfinite(transition_duration) or not 0.1<=transition_duration<=1.5:
                errors.append(f"المشهد {i}: مدة الانتقال يجب أن تكون بين 0.1 و1.5 ثانية")
            if s.get("subtitle_position","lower") not in {"upper","middle","lower"}:
                errors.append(f"المشهد {i}: موضع ترجمة غير مدعوم")
            if s.get("subtitle_color","white") not in {"white","yellow","cyan"}:
                errors.append(f"المشهد {i}: لون ترجمة غير مدعوم")
            if s.get("subtitle_font_family","auto") not in {"auto","noto_naskh","noto_sans","dejavu_sans"}:
                errors.append(f"المشهد {i}: عائلة خط الترجمة غير مدعومة")
            for field,low,high,label in (
                ("subtitle_font_size",24,56,"حجم خط الترجمة"),
                ("subtitle_bg_opacity",0,220,"شفافية خلفية الترجمة"),
                ("subtitle_outline_width",0,8,"حدود نص الترجمة"),
                ("subtitle_shadow_blur",0,12,"تمويه ظل الترجمة")
            ):
                try: value=float(s.get(field,{"subtitle_font_size":36,"subtitle_bg_opacity":165,"subtitle_outline_width":2,"subtitle_shadow_blur":0}[field]))
                except (TypeError,ValueError): value=float("nan")
                if not math.isfinite(value) or not low<=value<=high:
                    errors.append(f"المشهد {i}: {label} خارج النطاق المسموح")
            media_name=s.get("media_filename")
            if media_name:
                if not isinstance(media_name,str) or os.path.basename(media_name)!=media_name or media_name.rsplit(".",1)[-1].lower() not in {"png","jpg","jpeg","webp","mp4","mov"}:
                    errors.append(f"المشهد {i}: مرجع الوسيط غير صالح")
                try: media_timestamp=float(s.get("media_timestamp",0) or 0)
                except (TypeError,ValueError): media_timestamp=-1
                if not math.isfinite(media_timestamp) or media_timestamp<0 or media_timestamp>=86400:
                    errors.append(f"المشهد {i}: زمن إطار الفيديو غير صالح")
            total+=max(0,duration)
            if len(str(s.get("caption",""))) > 100: warnings.append(f"المشهد {i}: النص الظاهر طويل")
            subtitle=str(s.get("subtitle") or narration)
            if len(subtitle)>120: warnings.append(f"المشهد {i}: الترجمة طويلة وقد تحتاج إلى تقسيم")
        if total>1800: errors.append("مدة المشروع تتجاوز 30 دقيقة")
    profile=project.get("profile","vertical") if isinstance(project,dict) else "vertical"
    if profile not in PROFILES: errors.append("نسبة أبعاد غير مدعومة")
    quality=project.get("quality","standard") if isinstance(project,dict) else "standard"
    if quality not in {"draft","standard","high"}: errors.append("مستوى جودة غير مدعوم")
    if isinstance(project,dict):
        references=project.get("references",[])
        if not isinstance(references,list) or len(references)>30 or any(not isinstance(item,str) or len(item)>500 for item in references):
            errors.append("قائمة المراجع غير صالحة")
        elif project.get("style") in {"news","facts"} and not references:
            warnings.append("محتوى معلوماتي بلا مراجع مرفقة؛ تحقق من الحقائق قبل النشر")
        if len(str(project.get("research_notes","")))>8000:
            errors.append("ملاحظات البحث تتجاوز الحد المسموح")
    return {"ok":not errors,"errors":errors,"warnings":warnings,
            "scene_count":len(scenes) if isinstance(scenes,list) else 0}

def probe_media(path):
    if not shutil.which("ffprobe"): return {"ok":False,"error":"ffprobe غير مثبت"}
    if not os.path.isfile(path): return {"ok":False,"error":"الملف غير موجود"}
    cmd=["ffprobe","-v","error","-show_entries","format=duration:stream=codec_type,codec_name,width,height,r_frame_rate","-of","json",path]
    try:
        p=subprocess.run(cmd,capture_output=True,text=True,timeout=30,check=True)
        data=json.loads(p.stdout); streams=data.get("streams",[])
        video=next((s for s in streams if s.get("codec_type")=="video"),None)
        if not video: return {"ok":False,"error":"لا يوجد مسار فيديو"}
        return {"ok":True,"duration":float(data.get("format",{}).get("duration",0)),
                "video":video,"has_audio":any(s.get("codec_type")=="audio" for s in streams)}
    except (subprocess.SubprocessError,ValueError,KeyError) as exc:
        return {"ok":False,"error":str(exc)}
