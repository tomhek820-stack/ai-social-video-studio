import os
import shutil
import subprocess
import math
import random
import threading
import textwrap
import tempfile
import time
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

try:
    import arabic_reshaper
    from bidi.algorithm import get_display
except ImportError:
    arabic_reshaper = None
    get_display = None

W, H = 1080, 1920
FPS = 30
_RENDER_LOCK = threading.RLock()

FONT_FAMILY_PATHS = {
    "noto_naskh": (
        "/system/fonts/NotoNaskhArabic-Regular.ttf",
        "/usr/share/fonts/truetype/noto/NotoNaskhArabic-Regular.ttf",
    ),
    "noto_sans": (
        "/system/fonts/NotoSansArabic-Regular.ttf",
        "/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf",
    ),
    "dejavu_sans": (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ),
}
FONT_FAMILY_LABELS = {
    "auto": "تلقائي",
    "noto_naskh": "Noto Naskh Arabic",
    "noto_sans": "Noto Sans Arabic",
    "dejavu_sans": "DejaVu Sans",
}

def available_font_families():
    """Return only local font families whose files are present on this device."""
    available=[{"id":"auto","label":FONT_FAMILY_LABELS["auto"]}]
    for family,paths in FONT_FAMILY_PATHS.items():
        if any(os.path.isfile(path) for path in paths):
            available.append({"id":family,"label":FONT_FAMILY_LABELS[family]})
    return available

def get_font(size,family="auto"):
    """Load a local font with HarfBuzz/FriBidi shaping when Pillow RAQM is available."""
    paths=[]
    if family in FONT_FAMILY_PATHS:
        paths.extend(FONT_FAMILY_PATHS[family])
    elif family!="auto":
        family="auto"
    if family=="auto" or not any(os.path.isfile(path) for path in paths):
        paths=[os.environ.get("STUDIO_FONT",""),*FONT_FAMILY_PATHS["noto_sans"],
               *FONT_FAMILY_PATHS["noto_naskh"],*FONT_FAMILY_PATHS["dejavu_sans"]]
    raqm=bool(getattr(getattr(ImageFont,"core",None),"HAVE_RAQM",False))
    layout=getattr(ImageFont,"Layout",None)
    engine=getattr(layout,"RAQM",None) if raqm and layout else None
    for path in paths:
        if path and os.path.isfile(path):
            try:
                if engine is not None:
                    return ImageFont.truetype(path,size,layout_engine=engine)
                return ImageFont.truetype(path,size)
            except (OSError,ValueError):
                continue
    return ImageFont.load_default()

def gradient(top, bottom):
    img = Image.new("RGB", (W,H))
    pix = img.load()
    for y in range(H):
        t = y / H
        c = tuple(int(top[i]*(1-t)+bottom[i]*t) for i in range(3))
        for x in range(W):
            pix[x,y] = c
    return img

def draw_text(draw, text, y, size, color="white", stroke_width=2, stroke_fill=(0,0,0), font_family="auto"):
    text = str(text)
    font = get_font(size,font_family)
    max_width = W - 150
    use_raqm=bool(getattr(getattr(ImageFont,"core",None),"HAVE_RAQM",False))
    contains_arabic=any("\\u0600" <= ch <= "\\u06ff" for ch in text)
    direction="rtl" if contains_arabic else "ltr"
    language="ar" if contains_arabic else "en"
    words = text.split()
    lines, line = [], ""
    for word in words:
        candidate = (line + " " + word).strip()
        try:
            measure={"font":font}
            if use_raqm:
                measure.update({"direction":direction,"language":language})
            width=draw.textbbox((0,0),candidate,**measure)[2]
        except (TypeError,ValueError):
            width=draw.textbbox((0,0),candidate,font=font)[2]
        if line and width > max_width:
            lines.append(line)
            line = word
        else:
            line = candidate
    if line:
        lines.append(line)
    if not lines:
        lines = [text]
    if not use_raqm and arabic_reshaper and get_display:
        lines = [get_display(arabic_reshaper.reshape(part)) if any("\\u0600" <= ch <= "\\u06ff" for ch in part) else part for part in lines]
    line_height = size + 12
    start_y = y - ((len(lines)-1) * line_height // 2)
    for index, part in enumerate(lines[:3]):
        kwargs = {"font": font, "fill": color, "anchor": "mm",
                  "stroke_width": int(stroke_width), "stroke_fill": stroke_fill}
        if use_raqm:
            kwargs.update({"direction":direction,"language":language})
        elif contains_arabic and not (arabic_reshaper and get_display):
            kwargs["direction"]="rtl"
        try:
            draw.text((W//2, start_y + index*line_height), part, **kwargs)
        except (TypeError, ValueError):
            kwargs.pop("direction", None)
            kwargs.pop("language", None)
            draw.text((W//2, start_y + index*line_height), part, **kwargs)

def stars(draw, seed=1):
    random.seed(seed)
    for _ in range(180):
        x=random.randrange(W)
        y=random.randrange(H)
        r=random.choice([1,2,3])
        draw.ellipse((x-r,y-r,x+r,y+r),fill=(210,225,255))

def pyramid(draw, x, y, width, height):
    draw.polygon([
        (x,y-height),(x-width//2,y),(x+width//2,y)
    ], fill=(192,145,87))
    draw.polygon([
        (x,y-height),(x,y),(x+width//2,y)
    ], fill=(115,81,53))
    draw.polygon([
        (x,y-height),(x-width//2,y),(x,y)
    ], fill=(225,187,125))

def create_scene(scene, path, index, include_svg=True):
    title = scene.get("caption","مشهد سينمائي")
    topic = str(scene.get("visual","")).lower()
    text = str(scene.get("narration",""))
    seed = index + 17

    egypt = any(x in topic+text for x in
        ["مصر","فرعون","الأهرام","الأهرامات","الحضارة المصرية"])
    space = any(x in topic+text for x in
        ["فضاء","كوكب","النجوم","الكون","المريخ","القمر"])
    sea = any(x in topic+text for x in
        ["بحر","محيط","ماء","المحيطات","الأعماق"])
    city = any(x in topic+text for x in
        ["مدينة","مستقبل","تكنولوجيا","ذكاء اصطناعي"])

    media_path=scene.get("_media_path")
    if media_path and os.path.isfile(media_path):
        try:
            with Image.open(media_path) as source:
                img=ImageOps.fit(source.convert("RGB"),(W,H),method=Image.Resampling.LANCZOS)
            shade=Image.new("RGBA",(W,H),(0,0,0,105))
            img=Image.alpha_composite(img.convert("RGBA"),shade).convert("RGB")
        except (OSError,ValueError):
            img=gradient((12,23,48),(47,68,103))
    elif egypt:
        img=gradient((13,23,48),(169,93,48))
    elif space:
        img=gradient((2,5,24),(26,26,76))
    elif sea:
        img=gradient((4,30,65),(0,112,139))
    elif city:
        img=gradient((5,13,40),(40,30,85))
    else:
        img=gradient((12,23,48),(47,68,103))

    draw=ImageDraw.Draw(img)

    if egypt:
        draw.ellipse((650,220,920,490),fill=(255,197,105))
        draw.rectangle((0,1250,W,H),fill=(126,78,48))
        pyramid(draw,280,1430,570,590)
        pyramid(draw,760,1450,410,420)
        for x in range(0,W,140):
            draw.line((x,1450,x+80,1920),fill=(151,99,57),width=3)

    elif space:
        stars(draw,seed)
        draw.ellipse((300,530,800,1030),fill=(55,100,190))
        draw.arc((300,530,800,1030),0,360,fill=(115,180,255),width=12)
        draw.ellipse((410,660,550,770),fill=(75,140,210))
        draw.ellipse((540,800,690,910),fill=(30,70,140))
        draw.arc((180,680,920,1130),180,350,fill=(180,190,255),width=9)

    elif sea:
        draw.ellipse((720,250,940,470),fill=(255,205,125))
        for y in range(850,1650,95):
            draw.arc((0,y,W,y+180),0,180,fill=(55,190,205),width=9)
        draw.polygon([(0,1450),(350,1100),(700,1450)],fill=(20,75,105))
        draw.polygon([(500,1450),(850,1120),(1080,1450)],fill=(13,58,90))
        draw.rectangle((0,1550,W,H),fill=(2,38,70))

    elif city:
        draw.ellipse((400,300,680,580),fill=(80,120,220))
        for x in range(40,W,130):
            h=random.randint(300,800)
            y=1400-h
            draw.rectangle((x,y,x+85,1450),fill=(22,37,79))
            for wy in range(y+35,1400,65):
                for wx in range(x+15,x+75,30):
                    draw.rectangle((wx,wy,wx+10,wy+20),
                                   fill=(255,195,95))

    else:
        stars(draw,seed)
        draw.ellipse((230,500,850,1120),fill=(32,105,137))
        draw.ellipse((330,610,750,1030),fill=(49,140,160))
        draw.polygon([(0,1400),(350,1000),(700,1400)],
                     fill=(26,61,85))
        draw.polygon([(400,1500),(820,1050),(1080,1500)],
                     fill=(35,80,100))

    svg_source=str(scene.get("svg_overlay","") or "").strip()
    if svg_source and include_svg:
        from engine.svg_overlay import render_svg_overlay
        img=Image.alpha_composite(img.convert("RGBA"),render_svg_overlay(svg_source,W,H)).convert("RGB")
        draw=ImageDraw.Draw(img)

    # Cinematic foreground and title
    overlay=Image.new("RGBA",(W,H),(0,0,0,0))
    od=ImageDraw.Draw(overlay)
    od.rectangle((0,0,W,300),fill=(0,0,0,45))
    od.rectangle((0,1500,W,H),fill=(0,0,0,110))
    img=Image.alpha_composite(img.convert("RGBA"),overlay).convert("RGB")
    draw=ImageDraw.Draw(img)

    subtitle_text=str(scene.get("subtitle") or scene.get("narration","")).strip()
    if subtitle_text:
        position=scene.get("subtitle_position","lower")
        subtitle_y={"upper":390,"middle":H//2,"lower":H-560}.get(position,H-560)
        subtitle_size=max(24,min(56,int(scene.get("subtitle_font_size",36))))
        subtitle_font_family=str(scene.get("subtitle_font_family","auto"))
        panel_opacity=max(0,min(220,int(scene.get("subtitle_bg_opacity",165))))
        outline_width=max(0,min(8,int(scene.get("subtitle_outline_width",2))))
        palette={"white":(255,255,255),"yellow":(255,220,90),"cyan":(105,235,230)}
        subtitle_color=palette.get(scene.get("subtitle_color","white"),palette["white"])
        panel_half=max(92,subtitle_size*3)
        subtitle_layer=Image.new("RGBA",(W,H),(0,0,0,0))
        subtitle_draw=ImageDraw.Draw(subtitle_layer)
        subtitle_draw.rounded_rectangle((70,subtitle_y-panel_half,W-70,subtitle_y+panel_half),radius=28,fill=(0,0,0,panel_opacity))
        img=Image.alpha_composite(img.convert("RGBA"),subtitle_layer).convert("RGB")
        draw=ImageDraw.Draw(img)
        shadow_blur=max(0,min(12,int(scene.get("subtitle_shadow_blur",0))))
        if shadow_blur:
            shadow_layer=Image.new("RGBA",(W,H),(0,0,0,0))
            shadow_draw=ImageDraw.Draw(shadow_layer)
            draw_text(shadow_draw,subtitle_text[:220],subtitle_y+4,subtitle_size,
                      (0,0,0,175),stroke_width=0,stroke_fill=(0,0,0,0),
                      font_family=subtitle_font_family)
            shadow_layer=shadow_layer.filter(ImageFilter.GaussianBlur(shadow_blur))
            img=Image.alpha_composite(img.convert("RGBA"),shadow_layer).convert("RGB")
            draw=ImageDraw.Draw(img)
        draw_text(draw,subtitle_text[:220],subtitle_y,subtitle_size,subtitle_color,
                  stroke_width=outline_width,stroke_fill=(0,0,0),
                  font_family=subtitle_font_family)
    draw.line((180,H-220,W-180,H-220),fill=(65,210,190),width=5)
    draw_text(draw,"أبو محمد تك",H-145,34,
              (100,225,205))

    img.save(path,quality=95)

def create_title_overlay(scene):
    """Create a transparent lower-third title layer; FFmpeg animates it independently."""
    layer=Image.new("RGBA",(W,H),(0,0,0,0))
    caption=str(scene.get("caption","")).strip()
    kicker=str(scene.get("lower_third","")).strip()
    if not caption and not kicker: return layer
    draw=ImageDraw.Draw(layer)
    top=H-520; bottom=H-245
    draw.rounded_rectangle((64,top,W-64,bottom),radius=30,fill=(3,12,27,205),outline=(52,210,190,220),width=3)
    if kicker: draw_text(draw,kicker[:80],H-455,25,(105,230,215,255))
    if caption: draw_text(draw,caption[:65],H-345,56,(255,255,255,255))
    return layer


def render_scene_preview(scene,index,profile="vertical"):
    """Return one original scene preview as JPEG bytes without starting FFmpeg."""
    from io import BytesIO
    profiles={"vertical":(1080,1920),"landscape":(1920,1080),"square":(1080,1080)}
    if profile not in profiles: raise ValueError("صيغة أبعاد غير مدعومة")
    global W,H
    with _RENDER_LOCK:
        W,H=1080,1920
        handle=tempfile.NamedTemporaryFile(suffix=".jpg",delete=False)
        path=handle.name
        handle.close()
        try:
            create_scene(scene,path,index)
            base=Image.open(path).convert("RGBA")
            base=Image.alpha_composite(base,create_title_overlay(scene)).convert("RGB")
            base.save(path,quality=95)
            target=profiles[profile]
            if target!=(W,H):
                source=Image.open(path).convert("RGB")
                tw,th=target
                background=source.resize((tw,th),Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(32))
                foreground=source.copy()
                foreground.thumbnail((tw,th),Image.Resampling.LANCZOS)
                background.paste(foreground,((tw-foreground.width)//2,(th-foreground.height)//2))
                background.save(path,quality=92)
            with open(path,"rb") as stream:
                return BytesIO(stream.read()).getvalue()
        finally:
            if os.path.exists(path): os.remove(path)


class RenderCancelled(RuntimeError):
    pass


def _run_ffmpeg(command,timeout,cancel_event=None):
    """Run FFmpeg with bounded polling so an active encode can be cancelled."""
    process=subprocess.Popen(command,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
    deadline=time.monotonic()+timeout
    while True:
        if cancel_event is not None and cancel_event.is_set():
            try: process.terminate()
            except ProcessLookupError: pass
            try: process.communicate(timeout=5)
            except subprocess.TimeoutExpired:
                try: process.kill()
                except ProcessLookupError: pass
                process.communicate()
            raise RenderCancelled("تم إيقاف ترميز FFmpeg بناءً على طلب الإلغاء")
        remaining=deadline-time.monotonic()
        if remaining<=0:
            try: process.kill()
            except ProcessLookupError: pass
            stdout,stderr=process.communicate()
            raise RuntimeError("انتهت مهلة FFmpeg: "+(stderr or stdout)[-1800:])
        try:
            stdout,stderr=process.communicate(timeout=min(0.25,remaining))
            return subprocess.CompletedProcess(command,process.returncode,stdout,stderr)
        except subprocess.TimeoutExpired:
            continue


def _render_unlocked(project,outdir,progress_callback=None,cancel_event=None):
    global W, H
    profiles = {"vertical": (1080, 1920), "landscape": (1920, 1080), "square": (1080, 1080)}
    profile = project.get("profile", "vertical")
    if profile not in profiles:
        raise ValueError("صيغة الفيديو غير مدعومة")
    target_size = profiles[profile]
    # Generate in a stable portrait coordinate space, then fit to target.
    W, H = 1080, 1920
    if not shutil.which("ffmpeg"):
        raise RuntimeError("FFmpeg غير مثبت")

    os.makedirs(outdir,exist_ok=True)
    clips=[]

    for i,scene in enumerate(project["scenes"]):
        if cancel_event is not None and cancel_event.is_set():
            raise RenderCancelled("تم إلغاء عملية الرندر")
        duration=max(2,float(scene["duration"]))
        frames=int(duration*FPS)
        image=os.path.join(outdir,f"scene_{i}.jpg")
        clip=os.path.join(outdir,f"clip_{i}.mp4")

        W, H = 1080, 1920
        movement=scene.get("camera_movement","slow_zoom")
        parallax=movement=="parallax"
        if parallax and not str(scene.get("svg_overlay","")).strip():
            raise ValueError("حركة العمق المتوازي تتطلب طبقة SVG أمامية")
        background_scene=dict(scene)
        if parallax: background_scene["svg_overlay"]=""
        create_scene(background_scene,image,i)
        if target_size != (W, H):
            source = Image.open(image).convert("RGB")
            tw, th = target_size
            background = source.resize((tw, th), Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(32))
            foreground = source.copy()
            foreground.thumbnail((tw, th), Image.Resampling.LANCZOS)
            background.paste(foreground, ((tw-foreground.width)//2, (th-foreground.height)//2))
            background.save(image, quality=94)
        vector_path=None
        if parallax:
            from engine.svg_overlay import render_svg_overlay
            vector=render_svg_overlay(scene["svg_overlay"],1080,1920)
            if target_size!=(1080,1920):
                tw,th=target_size
                scale=min(tw/1080,th/1920)
                size=(max(1,round(1080*scale)),max(1,round(1920*scale)))
                vector=vector.resize(size,Image.Resampling.LANCZOS)
                canvas=Image.new("RGBA",target_size,(0,0,0,0))
                canvas.alpha_composite(vector,((tw-size[0])//2,(th-size[1])//2))
                vector=canvas
            vector_path=os.path.join(outdir,f"vector_{i}.png")
            vector.save(vector_path)
        W, H = target_size
        if movement=="pan_left":
            zoom_expr="1.10"
            x_expr=f"(iw-iw/zoom)*(1-on/{frames})"
        elif movement=="pan_right":
            zoom_expr="1.10"
            x_expr=f"(iw-iw/zoom)*on/{frames}"
        elif movement=="static":
            zoom_expr="1.0"
            x_expr="iw/2-(iw/zoom/2)"
        else:
            zoom_expr="min(zoom+0.0008,1.12)"
            x_expr="iw/2-(iw/zoom/2)"
        overlay_path=os.path.join(outdir,f"title_{i}.png")
        W,H=target_size
        animation=scene.get("title_animation","fade")
        title_layer=create_title_overlay(scene)
        if animation=="pop_in":
            bounds=title_layer.getbbox()
            if bounds: title_layer=title_layer.crop(bounds)
        title_layer.save(overlay_path)
        title_x="0"
        title_y="0"
        title_filter="format=rgba"
        if animation=="slide_up":
            title_y="if(lt(t\\,0.45),H*(1-t/0.45),0)"
            title_filter="format=rgba,fade=t=in:st=0:d=0.35:alpha=1"
        elif animation=="fade":
            title_y="0"; title_filter="format=rgba,fade=t=in:st=0:d=0.35:alpha=1"
        elif animation=="slide_right":
            # Move the fixed-size title canvas in from the right without resizing frames.
            title_x="if(lt(t\\,0.55),main_w*(1-t/0.55),0)"
            title_filter="format=rgba,fade=t=in:st=0:d=0.28:alpha=1"
        elif animation=="pop_in":
            title_x="(main_w-overlay_w)/2"
            title_y="main_h-520+70*exp(-3*t)*cos(14*t)"
            title_filter="format=rgba,fade=t=in:st=0:d=0.28:alpha=1"
        elif animation=="typewriter":
            # Keep the full-size RGBA frame stable; animate only its alpha mask.
            # Arabic text reveals from the right edge toward the left.
            title_x="0"
            title_filter="format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='if(gte(X,W*(1-T/0.9))\\,alpha(X,Y)\\,0)'"
        else:
            title_y="0"
        fade_filters=[]
        if i==0: fade_filters.append("fade=t=in:st=0:d=0.5")
        if i==len(project["scenes"])-1: fade_filters.append(f"fade=t=out:st={max(0,duration-0.5)}:d=0.5")
        base_filter=(
            f"zoompan=z='{zoom_expr}'"
            f":x='{x_expr}'"
            f":y='ih/2-(ih/zoom/2)'"
            f":d={frames}:s={W}x{H}:fps={FPS},settb=AVTB,setpts=PTS-STARTPTS"
        )
        if parallax:
            filter_graph=(
                f"[0:v]{base_filter}[base];"
                "[1:v]scale=w='trunc(iw*(1+0.012*t)/2)*2':h='trunc(ih*(1+0.012*t)/2)*2':eval=frame,format=rgba[vector];"
                "[base][vector]overlay=x='(main_w-overlay_w)/2+10*t':y='(main_h-overlay_h)/2-5*t':shortest=1[composed];"
                f"[2:v]{title_filter}[title];"
                f"[composed][title]overlay=x='{title_x}':y='{title_y}':shortest=1"
                + (","+",".join(fade_filters) if fade_filters else "")
                + ",format=yuv420p[vout]"
            )
        else:
            filter_graph=(
                f"[0:v]{base_filter}[base];"
                f"[1:v]{title_filter}[title];"
                f"[base][title]overlay=x='{title_x}':y='{title_y}':shortest=1"
                + (","+",".join(fade_filters) if fade_filters else "")
                + ",format=yuv420p[vout]"
            )

        quality = project.get("quality", "standard")
        presets = {"draft": ("ultrafast", "28"), "standard": ("veryfast", "22"), "high": ("medium", "18")}
        if quality not in presets:
            raise ValueError("مستوى الجودة غير مدعوم")
        preset, crf = presets[quality]
        command=["ffmpeg","-y","-framerate",str(FPS),"-loop","1","-i",image]
        if parallax: command.extend(["-framerate",str(FPS),"-loop","1","-i",vector_path])
        command.extend(["-framerate",str(FPS),"-loop","1","-i",overlay_path,
            "-filter_complex",filter_graph,"-map","[vout]","-frames:v",str(frames),
            "-c:v","libx264","-preset",preset,
            "-crf",crf,"-pix_fmt","yuv420p",
            "-movflags","+faststart",clip
        ])
        result=_run_ffmpeg(command,timeout=max(120,duration*20),cancel_event=cancel_event)
        if result.returncode:
            raise RuntimeError("فشل ترميز المشهد: " + result.stderr[-1800:])

        clips.append(clip)
        if progress_callback:
            progress_callback(int((i+1)*75/max(1,len(project["scenes"]))))
        if cancel_event is not None and cancel_event.is_set():
            raise RenderCancelled("تم إلغاء عملية الرندر")

    if cancel_event is not None and cancel_event.is_set():
        raise RenderCancelled("تم إلغاء عملية الرندر")
    output=os.path.join(outdir,"final.mp4")
    transitions=project["scenes"]
    has_crossfade=any(scene.get("transition","cut") in {"crossfade","fade"} for scene in transitions[1:])
    if has_crossfade and len(clips)>1:
        graph=[]; labels=[]
        durations=[int(float(scene["duration"])*FPS)/FPS for scene in transitions]
        for i in range(len(clips)):
            label=f"v{i}"
            graph.append(f"[{i}:v]settb=AVTB,setpts=PTS-STARTPTS[{label}]")
            labels.append(f"[{label}]")
        current=labels[0]; accumulated=durations[0]
        for i in range(1,len(clips)):
            scene=transitions[i]
            next_clip=labels[i]
            output_label=f"mix{i}"
            if scene.get("transition","cut") in {"crossfade","fade"}:
                try: requested=float(scene.get("transition_duration",0.6))
                except (TypeError,ValueError): requested=0.6
                blend=min(max(0.1,requested),1.5,max(0.1,durations[i]-0.1),max(0.1,durations[i-1]-0.1))
                offset=max(0.0,accumulated-blend)
                graph.append(f"{current}{next_clip}xfade=transition=fade:duration={blend:.3f}:offset={offset:.3f}[{output_label}]")
                accumulated+=durations[i]-blend
            else:
                graph.append(f"{current}{next_clip}concat=n=2:v=1:a=0[{output_label}]")
                accumulated+=durations[i]
            current=f"[{output_label}]"
        graph.append(f"{current}fps={FPS},format=yuv420p[vout]")
        quality=project.get("quality","standard")
        preset,crf={"draft":("ultrafast","28"),"standard":("veryfast","22"),"high":("medium","18")}[quality]
        command=["ffmpeg","-y"]
        for clip in clips: command.extend(["-i",clip])
        command.extend(["-filter_complex",";".join(graph),"-map","[vout]","-an","-c:v","libx264",
                        "-preset",preset,"-crf",crf,"-pix_fmt","yuv420p","-movflags","+faststart",output])
        result=_run_ffmpeg(command,timeout=3600,cancel_event=cancel_event)
    else:
        listing=os.path.join(outdir,"list.txt")
        with open(listing,"w",encoding="utf-8") as stream:
            for clip in clips: stream.write("file '"+clip+"'\n")
        command=["ffmpeg","-y","-f","concat","-safe","0","-i",listing,
                 "-c","copy","-movflags","+faststart",output]
        result=_run_ffmpeg(command,timeout=3600,cancel_event=cancel_event)
    if result.returncode:
        raise RuntimeError("فشل تجميع الفيديو: " + result.stderr[-1800:])
    if not os.path.isfile(output) or os.path.getsize(output) < 1024:
        raise RuntimeError("ملف الفيديو النهائي مفقود أو تالف")
    return output


def render(project, outdir, progress_callback=None, cancel_event=None):
    # Scene dimensions are module globals; serialize renders to protect shared output dimensions.
    with _RENDER_LOCK:
        return _render_unlocked(project, outdir, progress_callback, cancel_event)
