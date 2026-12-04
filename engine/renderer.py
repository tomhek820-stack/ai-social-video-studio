import os
import shutil
import subprocess
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920

def font(size):
    paths = [
        "/system/fonts/NotoNaskhArabic-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    ]
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def make_frame(scene, path, index):
    img = Image.new("RGB", (W,H), (10,18,38))
    draw = ImageDraw.Draw(img)
    draw.rectangle((0,0,W,20), fill=(28,190,160))
    draw.ellipse((650,-100,1250,500), fill=(22,55,100))
    draw.ellipse((-250,1250,500,2050), fill=(24,50,90))
    title = scene["caption"]
    draw.text((W//2, H//2-180), title, font=font(76),
              fill="white", anchor="mm", direction="rtl")
    draw.text((W//2,H-280), "AI SOCIAL VIDEO STUDIO",
              font=font(36), fill=(80,210,190), anchor="mm")
    draw.text((W//2,H-180), str(index+1),
              font=font(32), fill="white", anchor="mm")
    img.save(path)

def render(project, outdir):
    if not shutil.which("ffmpeg"):
        raise RuntimeError("FFmpeg is required for video rendering")
    os.makedirs(outdir, exist_ok=True)
    clips = []
    for i, scene in enumerate(project["scenes"]):
        image = os.path.join(outdir, f"scene_{i}.png")
        clip = os.path.join(outdir, f"clip_{i}.mp4")
        make_frame(scene, image, i)
        subprocess.run([
            "ffmpeg","-y","-loop","1","-i",image,
            "-t",str(scene["duration"]),"-r","30",
            "-vf","scale=1080:1920,format=yuv420p",
            "-c:v","libx264","-preset","ultrafast",
            "-pix_fmt","yuv420p",clip
        ],check=True,stdout=subprocess.DEVNULL,
           stderr=subprocess.DEVNULL)
        clips.append(clip)
    listing = os.path.join(outdir,"list.txt")
    with open(listing,"w") as f:
        for clip in clips:
            f.write("file '"+clip+"'\n")
    output = os.path.join(outdir,"final.mp4")
    subprocess.run([
        "ffmpeg","-y","-f","concat","-safe","0",
        "-i",listing,"-c","copy",output
    ],check=True)
    return output
