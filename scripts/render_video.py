"""Reproducible local/CI video render entry point; no external APIs."""
import argparse
import json
import os
import uuid
import sys

ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,ROOT)

from engine.script_writer import make_project
from engine.subtitles import make_srt
from engine.renderer import render
from engine.quality import validate_project, probe_media, PROFILES

def main():
    parser=argparse.ArgumentParser(description="Render an Arabic social video with local tools")
    parser.add_argument("--topic",required=True)
    parser.add_argument("--duration",type=int,default=20)
    parser.add_argument("--brief",default="")
    parser.add_argument("--research-notes",default="")
    parser.add_argument("--references-file")
    parser.add_argument("--style",choices=["documentary","story","education","advertising","news","facts","motivation"],default="documentary")
    parser.add_argument("--profile",choices=list(PROFILES),default="vertical")
    parser.add_argument("--quality",choices=["draft","standard","high"],default="draft")
    parser.add_argument("--output",default="output")
    args=parser.parse_args()
    references=[]
    if args.references_file:
        with open(args.references_file,encoding="utf-8") as stream:
            references=[line.strip() for line in stream if line.strip()][:30]
    project=make_project(args.topic,args.duration,args.style,args.brief,args.research_notes,references)
    project.update({"profile":args.profile,"quality":args.quality})
    report=validate_project(project)
    if not report["ok"]:
        raise SystemExit("Project validation failed: "+"; ".join(report["errors"]))
    folder=os.path.join(args.output,"render-"+uuid.uuid4().hex[:10])
    os.makedirs(folder,exist_ok=True)
    with open(os.path.join(folder,"script.json"),"w",encoding="utf-8") as stream:
        json.dump(project,stream,ensure_ascii=False,indent=2)
    make_srt(project["scenes"],os.path.join(folder,"subtitles.srt"))
    video=render(project,folder)
    media=probe_media(video)
    expected=PROFILES[args.profile]
    actual=(media.get("video",{}).get("width"),media.get("video",{}).get("height"))
    if not media["ok"] or actual!=expected:
        raise SystemExit("Rendered media failed validation: "+str(media))
    report["render"]={"ok":True,"duration":media["duration"],"width":actual[0],"height":actual[1],
                      "codec":media["video"].get("codec_name"),"has_audio":media["has_audio"]}
    with open(os.path.join(folder,"quality.json"),"w",encoding="utf-8") as stream:
        json.dump(report,stream,ensure_ascii=False,indent=2)
    print("RENDER_OK="+video)
    print("QUALITY_REPORT="+os.path.join(folder,"quality.json"))

if __name__=="__main__":
    main()
