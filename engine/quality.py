"""Deterministic local project and media quality checks."""
import json
import os
import re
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
            if s.get("camera_movement","slow_zoom") not in {"slow_zoom","pan_left","pan_right","static"}:
                errors.append(f"المشهد {i}: حركة كاميرا غير مدعومة")
            if s.get("subtitle_position","lower") not in {"upper","middle","lower"}:
                errors.append(f"المشهد {i}: موضع ترجمة غير مدعوم")
            total+=max(0,duration)
            if len(str(s.get("caption",""))) > 100: warnings.append(f"المشهد {i}: النص الظاهر طويل")
            subtitle=str(s.get("subtitle") or narration)
            if len(subtitle)>120: warnings.append(f"المشهد {i}: الترجمة طويلة وقد تحتاج إلى تقسيم")
        if total>1800: errors.append("مدة المشروع تتجاوز 30 دقيقة")
    profile=project.get("profile","vertical") if isinstance(project,dict) else "vertical"
    if profile not in PROFILES: errors.append("نسبة أبعاد غير مدعومة")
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
