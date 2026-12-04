import os, sys, json, uuid, threading
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from flask import Flask, request, jsonify, send_file, render_template_string
from engine.script_writer import make_project
from engine.subtitles import make_srt
from engine.renderer import render

app = Flask(__name__)
ROOT = os.path.dirname(os.path.dirname(__file__))
OUT = os.path.join(ROOT, "output")
os.makedirs(OUT, exist_ok=True)
JOBS = {}

PAGE = """
<!DOCTYPE html><html lang="ar" dir="rtl"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>AI Social Video Studio</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#09111f;color:#f1f5f9;font-family:Arial,sans-serif}
header{padding:24px;background:#111d30;border-bottom:1px solid #263b53}
h1{color:#48d9bb;font-size:25px}main{max-width:760px;margin:auto;padding:18px}
.card{background:#142239;border:1px solid #2a405d;padding:20px;border-radius:18px;margin:16px 0}
label{display:block;margin:14px 0 7px}input,select{width:100%;padding:14px;border-radius:10px;background:#091525;color:white;border:1px solid #405572;font-size:16px}
button{background:#17b995;color:#041a18;border:0;border-radius:12px;padding:15px;width:100%;font-weight:bold;font-size:17px;margin-top:18px}
small{color:#a8b8cc}.status{padding:15px;background:#091525;border-radius:10px;margin-top:15px}
a{color:#48d9bb}.grid{display:grid;grid-template-columns:1fr 1fr;gap:10px}
</style></head><body>
<header><h1>🎬 AI Social Video Studio</h1>
<p>استوديو صناعة الفيديو العربي</p><small>Codex + أدوات مفتوحة المصدر دون API خارجي</small></header>
<main><section class="card">
<h2>إنشاء فيديو جديد</h2>
<form id="form">
<label>موضوع الفيديو</label><input name="topic" required placeholder="مثلاً: أسرار الفضاء">
<div class="grid"><div><label>المدة بالثواني</label><input name="duration" type="number" value="60" min="15" max="180"></div>
<div><label>نوع المحتوى</label><select name="style"><option value="documentary">وثائقي</option><option value="story">قصصي</option><option value="education">تعليمي</option><option value="advertising">إعلاني</option></select></div></div>
<button>إنشاء الفيديو</button></form>
<div class="status" id="status">جاهز لاستقبال فكرتك</div>
</section>
<section class="card"><h3>مميزات الاستوديو</h3>
<p>✓ سيناريو ومخطط مشاهد</p><p>✓ مشاهد ورسوم أصلية</p>
<p>✓ ترجمة عربية SRT</p><p>✓ إخراج MP4 عمودي</p>
<p>✓ قابل للتطوير بأصوات عربية محلية</p></section>
</main>
<script>
const form=document.getElementById('form'),status=document.getElementById('status');
form.onsubmit=async e=>{
e.preventDefault();status.textContent='جارٍ إنشاء المشروع...';
try{
let data=Object.fromEntries(new FormData(form));
let r=await fetch('/api/create',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)});
let j=await r.json();if(!r.ok)throw Error(j.error);
status.textContent='تم بدء المهمة: '+j.id;
let timer=setInterval(async()=>{
let q=await fetch('/api/job/'+j.id),s=await q.json();
status.textContent=s.message||s.status;
if(s.status==='done'){clearInterval(timer);status.innerHTML='اكتمل الفيديو! <a href="'+s.video+'">تنزيل MP4</a> | <a href="'+s.subtitles+'">تنزيل الترجمة</a>'}
if(s.status==='error'){clearInterval(timer)}
},3000);
}catch(err){status.textContent='خطأ: '+err.message}
};
</script></body></html>
"""

def work(job, data):
    try:
        JOBS[job]={"status":"running","message":"إنشاء المشاهد"}
        project=make_project(data["topic"],data.get("duration",60),data.get("style","documentary"))
        folder=os.path.join(OUT,job)
        os.makedirs(folder,exist_ok=True)
        with open(os.path.join(folder,"script.json"),"w",encoding="utf-8") as f:
            json.dump(project,f,ensure_ascii=False,indent=2)
        make_srt(project["scenes"],os.path.join(folder,"subtitles.srt"))
        JOBS[job]["message"]="تركيب الفيديو باستخدام FFmpeg"
        video=render(project,folder)
        JOBS[job]={"status":"done","message":"اكتمل الفيديو","video":f"/download/{job}/final.mp4","subtitles":f"/download/{job}/subtitles.srt"}
    except Exception as e:
        JOBS[job]={"status":"error","message":str(e)}

@app.get("/")
def home(): return render_template_string(PAGE)

@app.post("/api/create")
def create():
    data=request.json or {}
    if not data.get("topic","").strip():
        return jsonify(error="اكتب موضوع الفيديو"),400
    job=uuid.uuid4().hex[:12]
    JOBS[job]={"status":"queued","message":"في قائمة الانتظار"}
    threading.Thread(target=work,args=(job,data),daemon=True).start()
    return jsonify(id=job)

@app.get("/api/job/<job>")
def job(job): return jsonify(JOBS.get(job,{"status":"unknown"}))

@app.get("/download/<job>/<filename>")
def download(job,filename):
    path=os.path.join(OUT,job,filename)
    if not os.path.isfile(path): return "Not found",404
    return send_file(path,as_attachment=True)

if __name__=="__main__":
    app.run(host="0.0.0.0",port=int(os.environ.get("PORT",8080)))
