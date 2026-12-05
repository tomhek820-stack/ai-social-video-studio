import os, sys, json, uuid, threading, mimetypes, shutil, subprocess, tempfile
from io import BytesIO
import zipfile, stat
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from flask import Flask, request, jsonify, send_from_directory, send_file, render_template_string
from werkzeug.utils import secure_filename
from PIL import Image
from engine.script_writer import make_project
from engine.subtitles import make_srt
from engine.renderer import render, render_scene_preview, available_font_families
from engine.store import Store
from engine.quality import validate_project, probe_media
from engine.audio import discover_audio, mix_audio, synthesize_narration
from engine.logging_setup import configure_logging

app=Flask(__name__)
ROOT=os.path.dirname(os.path.dirname(__file__))
OUT=os.path.abspath(os.environ.get("STUDIO_OUT",os.path.join(ROOT,"output")))
UPLOADS=os.path.abspath(os.environ.get("STUDIO_UPLOADS",os.path.join(ROOT,"uploads")))
os.makedirs(OUT,exist_ok=True); os.makedirs(UPLOADS,exist_ok=True)
app.config["MAX_CONTENT_LENGTH"]=250*1024*1024
store=Store()
logger=configure_logging(ROOT)
store.recover_interrupted_jobs()
LOCK=threading.RLock()
CANCEL_EVENTS={}
ALLOWED={"png","jpg","jpeg","webp","mp4","mov","wav","mp3","m4a","ogg"}
DOWNLOADS={"final.mp4","subtitles.srt","script.json","quality.json"}

PAGE="""<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>استوديو الفيديو</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#08111f;color:#eef5ff;font:16px Arial,sans-serif}header{padding:22px;background:#111f34;border-bottom:1px solid #29415d}h1{color:#51dfc0;margin:0}main{max-width:900px;margin:auto;padding:16px}.card{background:#14243b;border:1px solid #2b4562;padding:18px;border-radius:16px;margin:14px 0}label{display:block;margin:12px 0 6px}input,select,textarea{width:100%;padding:13px;border-radius:9px;background:#091629;color:white;border:1px solid #49627e;font-size:16px}textarea{min-height:110px}button{padding:12px 16px;border:0;border-radius:9px;background:#20c6a3;color:#04231d;font-weight:bold;margin:8px 0;cursor:pointer}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px}.muted{color:#a9bad0}.item{padding:12px;background:#0b192b;border-radius:10px;margin:8px 0}.status{white-space:pre-wrap;overflow-wrap:anywhere} .links a{color:#5de2c4;margin-left:12px}.topnav{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}.topnav a{color:#5de2c4;text-decoration:none;background:#091629;padding:8px 12px;border-radius:8px}@media(max-width:520px){main{padding:10px}.card{padding:14px}.topnav{overflow-x:auto;flex-wrap:nowrap}.topnav a{white-space:nowrap}}
</style></head><body><header><h1>استوديو صناعة الفيديو</h1><p>إنتاج محلي بالعربية — دون API خارجي أو مفاتيح</p><nav class="topnav" aria-label="التنقل الرئيسي"><a href="#create-section">إنشاء مشروع</a><a href="#projects-section">المشاريع</a><a href="#history-section">سجل الإنتاج</a><a href="#settings-section">الإعدادات</a><a href="#media-section">الوسائط والأدوات</a></nav></header><main>
<section id="create-section" class="card"><h2>إنشاء مشروع</h2><p class="muted">ابدأ بموضوع واضح، أضف مراجعك عند تناول معلومات واقعية، راجع السيناريو والمشاهد، ثم أضف الوسائط والصوت وصدّر MP4.</p><form id="create"><label>موضوع الفيديو</label><input name="topic" required maxlength="180" placeholder="اكتب موضوعك"><label>ملخص المحتوى والهدف</label><textarea name="brief" maxlength="2000" placeholder="ما الرسالة والجمهور المستهدف؟"></textarea><label>ملاحظات البحث (معلومات تم التحقق منها)</label><textarea name="research_notes" maxlength="8000" placeholder="أدخل الحقائق أو الملاحظات التي تريد تضمينها"></textarea><label>المصادر والمراجع (مرجع أو رابط في كل سطر)</label><textarea name="references" placeholder="أدخل المصادر التي راجعتها بنفسك"></textarea><div class="grid"><div><label>المدة</label><input name="duration" type="number" min="15" max="180" value="30"></div><div><label>نوع المحتوى</label><select name="style"><option value="documentary">وثائقي</option><option value="story">قصصي</option><option value="education">تعليمي</option><option value="advertising">إعلاني</option><option value="news">شرح إخباري</option><option value="facts">حقائق</option><option value="motivation">تحفيزي</option></select></div></div><div class="grid"><div><label>صيغة الفيديو</label><select name="profile"><option value="vertical">عمودي 9:16</option><option value="landscape">أفقي 16:9</option><option value="square">مربع 1:1</option></select></div><div><label>جودة الإخراج</label><select name="quality"><option value="draft">مسودة سريعة</option><option value="standard" selected>قياسية</option><option value="high">عالية</option></select></div></div><button>إنشاء المشروع والرندر</button></form><p id="notice" class="status muted">جاهز.</p></section>
<section id="projects-section" class="card"><h2>المشاريع المحفوظة</h2><div id="projects" class="muted">جارٍ التحميل…</div><div id="storyboard"></div><form id="import-project" class="item"><h3>استعادة مشروع محفوظ</h3><label>استيراد حزمة مشروع ZIP</label><input type="file" name="file" required accept=".zip,application/zip"><button>استيراد المشروع</button><p id="import-result" class="muted">يمكنك استعادة مشروع سابق مع ملفاته المرفقة.</p></form></section><section id="history-section" class="card"><h2>سجل الإنتاج والتنزيلات</h2><div id="job-history" class="muted">جارٍ تحميل سجل المهام…</div></section><section id="settings-section" class="card"><h2>إعدادات الاستوديو الافتراضية</h2><p class="muted">تُحفظ هذه التفضيلات محلياً في المتصفح على هذا الجهاز فقط.</p><label>صيغة الفيديو الافتراضية</label><select id="default-profile"><option value="vertical">عمودي 9:16</option><option value="landscape">أفقي 16:9</option><option value="square">مربع 1:1</option></select><label>جودة التصدير الافتراضية</label><select id="default-quality"><option value="draft">مسودة سريعة</option><option value="standard">قياسية</option><option value="high">عالية</option></select><button id="save-settings">حفظ التفضيلات</button><p id="settings-status" class="muted">التفضيلات الافتراضية محملة.</p><button id="cleanup-temp">تنظيف الملفات المؤقتة</button><p id="cleanup-result" class="muted">لن تُحذف المشاريع أو الوسائط الأصلية أو ملفات MP4 النهائية.</p></section>
<section id="media-section" class="card"><h2>الأدوات المحلية</h2><form id="tts-form"><h3>توليد تعليق عربي محلي</h3><p class="muted">يستخدم eSpeak NG المثبت على الجهاز فقط؛ جودة الصوت آلية وقد تختلف عن الراوي البشري. لا يتم إرسال النص إلى الإنترنت.</p><label>نص التعليق الصوتي</label><textarea name="text" required maxlength="8000" placeholder="اكتب النص العربي المراد تحويله إلى WAV"></textarea><div class="grid"><div><label>سرعة النطق</label><input name="speed" type="number" min="80" max="260" value="155"></div><div><label>طبقة الصوت</label><input name="pitch" type="number" min="0" max="99" value="50"></div></div><button>توليد WAV وإضافته إلى مكتبة الصوت</button><div id="tts-result" class="muted"></div></form><button id="audio">فحص أدوات الصوت</button><pre id="audio-result" class="status muted"></pre><button id="health">فحص النظام والتخزين والذاكرة</button><pre id="health-result" class="status muted"></pre><form id="upload"><label>إضافة صورة أو فيديو أو ملف صوتي (250MB كحد أقصى)</label><input type="file" name="file" required accept="image/*,video/*,audio/*"><label>بيان الترخيص / المصدر</label><input name="license" maxlength="300" placeholder="مثلاً: ملف أملكه — أو رابط المصدر"><button>رفع إلى مكتبة الوسائط</button></form><div id="upload-result" class="muted"></div><div id="media-assets"></div></section></main>
<script>
const notice=document.getElementById('notice');
const preferenceKey='ai-social-video-studio.preferences.v1';
function readPreferences(){try{return JSON.parse(localStorage.getItem(preferenceKey)||'{}')}catch(_){return {}}}
function applyPreferences(){const prefs=readPreferences();const profile=document.querySelector('#create select[name="profile"]');const quality=document.querySelector('#create select[name="quality"]');if(profile&&['vertical','landscape','square'].includes(prefs.profile))profile.value=prefs.profile;if(quality&&['draft','standard','high'].includes(prefs.quality))quality.value=prefs.quality;document.getElementById('default-profile').value=profile?.value||'vertical';document.getElementById('default-quality').value=quality?.value||'standard'}
document.getElementById('save-settings').onclick=()=>{const prefs={profile:document.getElementById('default-profile').value,quality:document.getElementById('default-quality').value};try{localStorage.setItem(preferenceKey,JSON.stringify(prefs));applyPreferences();
document.getElementById('cleanup-temp').onclick=async()=>{if(!confirm('سيحذف هذا الإجراء ملفات المشاهد المؤقتة فقط، ولن يحذف MP4 النهائي أو المشاريع أو الوسائط الأصلية. متابعة؟'))return;const result=document.getElementById('cleanup-result');try{const data=await api('/api/storage/cleanup',{method:'POST'});result.textContent='تم حذف '+data.removed_files+' ملف مؤقت وتحرير '+(data.freed_bytes/1048576).toFixed(2)+' MB.'}catch(error){result.textContent='تعذر التنظيف: '+error.message}};document.getElementById('settings-status').textContent='تم حفظ التفضيلات على هذا الجهاز.'}catch(error){document.getElementById('settings-status').textContent='تعذر حفظ التفضيلات في المتصفح: '+error.message}};
applyPreferences();
async function api(url,opts){const r=await fetch(url,opts),j=await r.json();if(!r.ok)throw Error(j.error||'فشل الطلب');return j}
async function refresh(){try{const j=await api('/api/projects');document.getElementById('projects').innerHTML=j.projects.map(p=>'<div class="item"><b>'+esc(p.title)+'</b><div class="muted">'+new Date(p.updated_at*1000).toLocaleString()+'</div><button onclick="openProject(\\''+p.id+'\\')">فتح وتعديل</button> <button onclick="duplicate(\\''+p.id+'\\')">نسخ</button> <button onclick="removeProject(\\''+p.id+'\\')">حذف</button></div>').join('')||'<div class="item"><b>ابدأ أول مشروع</b><p>لا توجد مشاريع محفوظة بعد. أنشئ مشروعك الأول ثم حرّر السيناريو والمشاهد.</p><a href="#create-section">الانتقال إلى إنشاء مشروع</a></div>'}catch(e){document.getElementById('projects').textContent=e.message}}
async function refreshJobs(){
 const host=document.getElementById('job-history');if(!host)return;
 try{
  const data=await api('/api/jobs');host.replaceChildren();
  if(!data.jobs.length){host.textContent='لا توجد عمليات إنتاج محفوظة بعد.';return}
  data.jobs.forEach(job=>{
   const card=document.createElement('div');card.className='item';card.dataset.jobId=job.id;
   const title=document.createElement('b');title.textContent=job.project_title||'مشروع غير متاح';card.appendChild(title);
   const status=document.createElement('p');status.className='muted';status.dataset.jobStatus='true';
   const names={queued:'في الانتظار',running:'قيد الإنتاج',done:'مكتمل',error:'فشل',cancelled:'ملغى'};
   status.textContent=(names[job.status]||job.status)+' — '+job.progress+'% — '+job.message;card.appendChild(status);
   const when=document.createElement('small');when.className='muted';when.textContent=new Date(job.created_at*1000).toLocaleString();card.appendChild(when);
   (job.downloads||[]).forEach(file=>{const link=document.createElement('a');link.href='/download/'+encodeURIComponent(job.id)+'/'+encodeURIComponent(file);link.textContent='تنزيل '+({ 'final.mp4':'MP4','subtitles.srt':'SRT','script.json':'السيناريو','quality.json':'تقرير الجودة'}[file]||file);link.style.margin='8px';card.appendChild(link)});
   if(job.status==='queued'||job.status==='running'){
    const resume=document.createElement('button');resume.textContent='متابعة هذه المهمة';resume.onclick=()=>watch(job.id);
    const cancel=document.createElement('button');cancel.textContent='إلغاء المهمة';cancel.onclick=()=>cancelJob(job.id);
    card.append(resume,cancel);
   }
   if(job.status==='done'&&(job.downloads||[]).includes('final.mp4')){
    const audioToggle=document.createElement('button');audioToggle.textContent='إضافة أو استبدال التعليق الصوتي والموسيقى';
    const audioPanel=document.createElement('div');audioToggle.onclick=()=>{if(audioPanel.childNodes.length){audioPanel.replaceChildren();audioToggle.textContent='إضافة أو استبدال التعليق الصوتي والموسيقى'}else{appendAudioMixer(job.id,audioPanel);audioToggle.textContent='إخفاء أدوات تركيب الصوت'}};
    card.append(audioToggle,audioPanel);
   }
   host.appendChild(card);
  });
 }catch(error){host.textContent='تعذر تحميل سجل الإنتاج: '+error.message}
}
function esc(s){return String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}
function updateJobHistoryStatus(job){
 const card=Array.from(document.querySelectorAll('[data-job-id]')).find(item=>item.dataset.jobId===job.id);
 if(!card){refreshJobs();return}
 const status=card.querySelector('[data-job-status]');if(!status)return;
 const names={queued:'في الانتظار',running:'قيد الإنتاج',done:'مكتمل',error:'فشل',cancelled:'ملغى'};
 status.textContent=(names[job.status]||job.status)+' — '+job.progress+'% — '+job.message;
}
document.getElementById('create').onsubmit=async e=>{e.preventDefault();try{notice.textContent='جارٍ الحفظ والرندر…';const d=Object.fromEntries(new FormData(e.target));const j=await api('/api/projects',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(d)});notice.textContent='تم حفظ المشروع: '+j.id+' — المهمة: '+j.job_id;watch(j.job_id);refresh()}catch(x){notice.textContent='خطأ: '+x.message}};
async function watch(id){const poll=async()=>{try{const j=await api('/api/jobs/'+id);updateJobHistoryStatus(j);notice.innerHTML=esc(j.message)+' ('+j.progress+'%)';if(j.status==='done'){refreshJobs();notice.innerHTML=esc(j.message)+'<div class="links"><a href="/download/'+id+'/final.mp4">تنزيل MP4</a><a href="/download/'+id+'/subtitles.srt">تنزيل SRT</a><a href="/download/'+id+'/script.json">السيناريو</a><a href="/download/'+id+'/quality.json">تقرير الجودة</a></div>';return}if(j.status==='error'||j.status==='cancelled'){refreshJobs();const retry=document.createElement('button');retry.textContent='إعادة المحاولة';retry.onclick=()=>retryJob(id);notice.appendChild(retry);return}const cancel=document.createElement('button');cancel.textContent='إلغاء الرندر';cancel.onclick=()=>cancelJob(id);notice.appendChild(cancel);setTimeout(poll,2500)}catch(e){notice.textContent=e.message}};poll()}
function appendAudioMixer(id,container=notice){
 const form=document.createElement('form');form.className='item';
 const heading=document.createElement('h3');heading.textContent='إضافة التعليق الصوتي والموسيقى';form.appendChild(heading);
 const voice=document.createElement('input');voice.type='file';voice.name='narration';voice.accept='audio/*';voice.required=false;
 const voiceLabel=document.createElement('label');voiceLabel.textContent='ملف التعليق الصوتي (رفع أو اختيار من المكتبة)';form.append(voiceLabel,voice);
 const voiceAsset=document.createElement('select');voiceAsset.name='narration_asset';const voiceEmpty=document.createElement('option');voiceEmpty.value='';voiceEmpty.textContent='اختر تسجيلاً محفوظاً (اختياري)';voiceAsset.appendChild(voiceEmpty);form.appendChild(voiceAsset);
 const musicAsset=document.createElement('select');musicAsset.name='music_asset';const musicEmpty=document.createElement('option');musicEmpty.value='';musicEmpty.textContent='بدون موسيقى من المكتبة';musicAsset.appendChild(musicEmpty);form.appendChild(musicAsset);
 api('/api/media').then(result=>result.assets.filter(asset=>asset.mime.startsWith('audio/')).forEach(asset=>{for(const select of [voiceAsset,musicAsset]){const option=document.createElement('option');option.value=asset.filename;option.textContent=asset.original_name+' ('+Math.round(asset.size/1024)+' KB)';select.appendChild(option)}})).catch(()=>{});
 const music=document.createElement('input');music.type='file';music.name='music';music.accept='audio/*';
 const musicLabel=document.createElement('label');musicLabel.textContent='موسيقى خلفية (رفع أو اختيار من المكتبة)';form.append(musicLabel,music);
 const voiceVolume=document.createElement('input');voiceVolume.type='number';voiceVolume.name='narration_volume';voiceVolume.min='0';voiceVolume.max='2';voiceVolume.step='0.1';voiceVolume.value='1';
 const voiceVolumeLabel=document.createElement('label');voiceVolumeLabel.textContent='مستوى التعليق الصوتي';form.append(voiceVolumeLabel,voiceVolume);
 const musicVolume=document.createElement('input');musicVolume.type='number';musicVolume.name='music_volume';musicVolume.min='0';musicVolume.max='1';musicVolume.step='0.05';musicVolume.value='0.18';
 const musicVolumeLabel=document.createElement('label');musicVolumeLabel.textContent='مستوى الموسيقى';form.append(musicVolumeLabel,musicVolume);
 const extra=[['narration_start','تأخير التعليق (ثانية)','0'],['trim_start','قص بداية التعليق (ثانية)','0'],['trim_end','نهاية القص (فارغ = كامل)',''],['fade_in','تدرج دخول الصوت (ثانية)','0'],['fade_out','تدرج خروج الصوت (ثانية)','0']];
 extra.forEach(([name,label,value])=>{const l=document.createElement('label');l.textContent=label;const input=document.createElement('input');input.type='number';input.name=name;input.min='0';input.step='0.1';input.value=value;form.append(l,input)});
 [['ducking','خفض الموسيقى تلقائيًا أثناء الكلام'],['normalize','توحيد مستوى الصوت']].forEach(([name,label])=>{const l=document.createElement('label');const input=document.createElement('input');input.type='checkbox';input.name=name;input.value='true';l.append(input,document.createTextNode(' '+label));form.appendChild(l)});
 const submit=document.createElement('button');submit.textContent='تركيب الصوت على الفيديو';form.appendChild(submit);
 form.onsubmit=async event=>{event.preventDefault();submit.disabled=true;try{const response=await fetch('/api/jobs/'+id+'/mix-audio',{method:'POST',body:new FormData(form)}),result=await response.json();if(!response.ok)throw Error(result.error);submit.textContent='تم تركيب الصوت والتحقق منه';}catch(error){alert(error.message);submit.disabled=false}};
 container.appendChild(form);
}
async function cancelJob(id){try{await api('/api/jobs/'+id+'/cancel',{method:'POST'});notice.textContent='تم إرسال طلب الإلغاء.'}catch(e){alert(e.message)}}
async function retryJob(id){try{const j=await api('/api/jobs/'+id+'/retry',{method:'POST'});notice.textContent='بدأت إعادة المحاولة.';watch(j.job_id)}catch(e){alert(e.message)}}
let activeProject=null;
let availableSubtitleFonts=[{id:'auto',label:'تلقائي'}];
async function openProject(id){try{
 const j=await api('/api/projects/'+id);activeProject=j.project;
 try{const fonts=await api('/api/fonts');availableSubtitleFonts=fonts.fonts||availableSubtitleFonts}catch(_error){}
 renderStoryboard();
 }catch(e){alert('تعذر فتح المشروع: '+e.message)}}
function renderStoryboard(){
 const host=document.getElementById('storyboard');host.innerHTML='';if(!activeProject)return;
 const data=activeProject.data;
 const heading=document.createElement('h3');heading.textContent='مخطط المشاهد: '+activeProject.title;host.appendChild(heading);
 const exportLink=document.createElement('a');exportLink.href='/api/projects/'+activeProject.id+'/export';exportLink.textContent='تصدير المشروع مع الوسائط المستخدمة (ZIP)';exportLink.className='links';host.appendChild(exportLink);
 const exportLibraryLink=document.createElement('a');exportLibraryLink.href='/api/projects/'+activeProject.id+'/export?include_library=1';exportLibraryLink.textContent='تصدير المشروع مع مكتبة الوسائط كاملة (ZIP)';exportLibraryLink.className='links';host.appendChild(exportLibraryLink);
 const exportGrid=document.createElement('div');exportGrid.className='grid';
 const projectProfile=document.createElement('select');projectProfile.id='project-profile';[['vertical','عمودي 9:16'],['landscape','أفقي 16:9'],['square','مربع 1:1']].forEach(([value,label])=>{const option=document.createElement('option');option.value=value;option.textContent=label;projectProfile.appendChild(option)});projectProfile.value=data.profile||'vertical';
 const projectQuality=document.createElement('select');projectQuality.id='project-quality';[['draft','مسودة سريعة'],['standard','قياسية'],['high','عالية']].forEach(([value,label])=>{const option=document.createElement('option');option.value=value;option.textContent=label;projectQuality.appendChild(option)});projectQuality.value=data.quality||'standard';
 const profileLabel=document.createElement('label');profileLabel.textContent='صيغة التصدير للمشروع';
 const qualityLabel=document.createElement('label');qualityLabel.textContent='جودة التصدير للمشروع';
 const profileBox=document.createElement('div');profileBox.append(profileLabel,projectProfile);const qualityBox=document.createElement('div');qualityBox.append(qualityLabel,projectQuality);exportGrid.append(profileBox,qualityBox);host.appendChild(exportGrid);
 const scriptLabel=document.createElement('label');scriptLabel.textContent='محرر السيناريو الكامل';
 const scriptEditor=document.createElement('textarea');scriptEditor.value=data.script||data.scenes.map(scene=>scene.narration).join('\\n\\n');
 const saveScript=document.createElement('button');saveScript.textContent='حفظ السيناريو';
 saveScript.onclick=async()=>{try{data.script=scriptEditor.value;await api('/api/projects/'+activeProject.id,{method:'PUT',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)});notice.textContent='تم حفظ السيناريو.'}catch(error){alert(error.message)}};
 host.append(scriptLabel,scriptEditor,saveScript);
 const timeline=document.createElement('div');timeline.className='grid';timeline.style.display='flex';timeline.style.gap='4px';timeline.style.height='36px';timeline.style.margin='12px 0';timeline.setAttribute('aria-label','الخط الزمني للمشاهد');
 const totalDuration=data.scenes.reduce((sum,scene)=>sum+Math.max(1,Number(scene.duration)||1),0);
 data.scenes.forEach((scene,index)=>{
  const segment=document.createElement('div');segment.textContent='م'+(index+1);segment.title='اسحب لإعادة ترتيب المشهد '+(index+1)+' — '+scene.duration+' ثانية';
  segment.draggable=true;segment.tabIndex=0;segment.setAttribute('role','button');segment.setAttribute('aria-label',segment.title);
  segment.style.flex=Math.max(1,Number(scene.duration)||1)+' 1 0';segment.style.minWidth='28px';segment.style.background='#176f80';segment.style.borderRadius='5px';segment.style.textAlign='center';segment.style.padding='8px 2px';segment.style.overflow='hidden';segment.style.cursor='grab';
  segment.addEventListener('dragstart',event=>{event.dataTransfer.effectAllowed='move';event.dataTransfer.setData('text/plain',String(index))});
  segment.addEventListener('dragover',event=>{event.preventDefault();event.dataTransfer.dropEffect='move';segment.style.outline='2px solid #51dfc0'});
  segment.addEventListener('dragleave',()=>{segment.style.outline='none'});
  segment.addEventListener('drop',event=>{event.preventDefault();segment.style.outline='none';const from=Number(event.dataTransfer.getData('text/plain'));if(Number.isInteger(from)&&from>=0&&from<data.scenes.length&&from!==index)reorderScenes(from,index)});
  segment.addEventListener('keydown',event=>{if(event.key==='ArrowUp'||event.key==='ArrowDown'){event.preventDefault();const delta=event.key==='ArrowUp'?-1:1;moveScene(index,delta)}});
  timeline.appendChild(segment)
 });
 host.appendChild(timeline);
 const researchLabel=document.createElement('label');researchLabel.textContent='ملاحظات البحث والمراجع';
 const researchEditor=document.createElement('textarea');researchEditor.value=data.research_notes||'';
 const referencesEditor=document.createElement('textarea');referencesEditor.value=(data.references||[]).join('\\n');
 referencesEditor.placeholder='مرجع أو رابط في كل سطر';
 const saveResearch=document.createElement('button');saveResearch.textContent='حفظ الملاحظات والمراجع';
 saveResearch.onclick=async()=>{try{data.research_notes=researchEditor.value;data.references=referencesEditor.value.split('\\n').map(value=>value.trim()).filter(Boolean).slice(0,30);await api('/api/projects/'+activeProject.id,{method:'PUT',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)});notice.textContent='تم حفظ ملاحظات البحث والمراجع.'}catch(error){alert(error.message)}};
 host.append(researchLabel,researchEditor,referencesEditor,saveResearch);
 const renderUpdated=document.createElement('button');renderUpdated.textContent='حفظ كل التعديلات وإنتاج MP4 جديد';
 renderUpdated.onclick=async()=>{
  renderUpdated.disabled=true;
  try{
   data.script=scriptEditor.value;data.research_notes=researchEditor.value;data.profile=projectProfile.value;data.quality=projectQuality.value;
   data.references=referencesEditor.value.split('\\n').map(value=>value.trim()).filter(Boolean).slice(0,30);
   host.querySelectorAll('[data-scene-index]').forEach(card=>{
    const index=Number(card.dataset.sceneIndex);if(!Number.isInteger(index)||!data.scenes[index])return;
    const scene={...data.scenes[index]};
    card.querySelectorAll('[data-field]').forEach(el=>scene[el.dataset.field]=['duration','media_timestamp','transition_duration','subtitle_font_size','subtitle_bg_opacity','subtitle_outline_width','subtitle_shadow_blur'].includes(el.dataset.field)?Number(el.value):el.value);
    data.scenes[index]=scene;
   });
   await api('/api/projects/'+activeProject.id,{method:'PUT',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)});
   const job=await api('/api/projects/'+activeProject.id+'/render',{method:'POST'});
   notice.textContent='تم حفظ التعديلات وبدء إنتاج نسخة جديدة.';watch(job.job_id);refreshJobs();
  }catch(error){alert('تعذر بدء الرندر: '+error.message)}
  finally{renderUpdated.disabled=false}
 };
 host.appendChild(renderUpdated);
 data.scenes.forEach((scene,index)=>{
  const card=document.createElement('div');card.className='item';card.dataset.sceneIndex=index;
  const title=document.createElement('b');title.textContent='المشهد '+(index+1);card.appendChild(title);
  const fields={narration:'التعليق الصوتي',visual:'الوصف البصري',caption:'عنوان المشهد',lower_third:'الشريط السفلي / اسم المتحدث',subtitle:'نص الترجمة',svg_overlay:'طبقة رسومات SVG (أشكال متجهية آمنة)'};
  Object.entries(fields).forEach(([key,label])=>{const l=document.createElement('label');l.textContent=label;const input=document.createElement('textarea');input.value=scene[key]||'';if(key==='svg_overlay')input.placeholder='<svg viewBox="0 0 1080 1920"><circle cx="540" cy="850" r="180" fill="#00e5ff"/><rect x="140" y="1200" width="800" height="12" fill="#ffffff"/></svg>';input.dataset.field=key;card.append(l,input)});
  const l=document.createElement('label');l.textContent='المدة بالثواني';const duration=document.createElement('input');duration.type='number';duration.min='1';duration.max='600';duration.value=scene.duration;duration.dataset.field='duration';card.append(l,duration);
  const cameraLabel=document.createElement('label');cameraLabel.textContent='حركة الكاميرا';const camera=document.createElement('select');camera.dataset.field='camera_movement';[['slow_zoom','تقريب بطيء'],['pan_left','تحريك لليسار'],['pan_right','تحريك لليمين'],['static','ثابت'],['parallax','عمق متوازي بطبقة SVG']].forEach(([value,label])=>{const option=document.createElement('option');option.value=value;option.textContent=label;camera.appendChild(option)});camera.value=scene.camera_movement||'slow_zoom';card.append(cameraLabel,camera);
  const transitionLabel=document.createElement('label');transitionLabel.textContent='الانتقال إلى هذا المشهد';
  const transition=document.createElement('select');transition.dataset.field='transition';
  [['cut','قطع مباشر'],['crossfade','تلاشي متداخل']].forEach(([value,label])=>{const option=document.createElement('option');option.value=value;option.textContent=label;transition.appendChild(option)});
  transition.value=scene.transition==='fade'?'crossfade':(scene.transition||'cut');
  const transitionDurationLabel=document.createElement('label');transitionDurationLabel.textContent='مدة التداخل بالثواني';
  const transitionDuration=document.createElement('input');transitionDuration.type='number';transitionDuration.min='0.1';transitionDuration.max='1.5';transitionDuration.step='0.1';transitionDuration.value=scene.transition_duration??0.6;transitionDuration.dataset.field='transition_duration';
  const transitionDurationWrap=document.createElement('div');transitionDurationWrap.append(transitionDurationLabel,transitionDuration);
  const syncTransition=()=>{transitionDurationWrap.hidden=transition.value!=='crossfade'};
  transition.onchange=syncTransition;syncTransition();card.append(transitionLabel,transition,transitionDurationWrap);
  const titleAnimationLabel=document.createElement('label');titleAnimationLabel.textContent='حركة العنوان';
  const titleAnimation=document.createElement('select');titleAnimation.dataset.field='title_animation';
  [['slide_up','صعود متحرك'],['slide_right','دخول من اليمين'],['fade','ظهور تدريجي'],['pop_in','انبثاق نابض'],['typewriter','كتابة من اليمين إلى اليسار'],['static','ثابت']].forEach(([value,label])=>{const option=document.createElement('option');option.value=value;option.textContent=label;titleAnimation.appendChild(option)});
  titleAnimation.value=scene.title_animation||'fade';card.append(titleAnimationLabel,titleAnimation);
  const mediaLabel=document.createElement('label');mediaLabel.textContent='خلفية من مكتبة الصور والفيديو';
  const mediaSelect=document.createElement('select');mediaSelect.dataset.field='media_filename';
  const noMedia=document.createElement('option');noMedia.value='';noMedia.textContent='استخدم الخلفية الأصلية';mediaSelect.appendChild(noMedia);mediaSelect.value=scene.media_filename||'';
  const timestampLabel=document.createElement('label');timestampLabel.textContent='موضع الإطار داخل الفيديو (بالثواني)';
  const timestampInput=document.createElement('input');timestampInput.type='number';timestampInput.min='0';timestampInput.max='86400';timestampInput.step='0.1';timestampInput.value=scene.media_timestamp??0;timestampInput.dataset.field='media_timestamp';
  const timestampWrap=document.createElement('div');timestampWrap.append(timestampLabel,timestampInput);
  const syncTimestamp=()=>{const selected=mediaSelect.selectedOptions[0];timestampWrap.hidden=!(selected&&selected.dataset.kind==='video')};
  mediaSelect.onchange=syncTimestamp;
  api('/api/media').then(result=>result.assets.filter(asset=>asset.mime.startsWith('image/')||asset.mime.startsWith('video/')).forEach(asset=>{const option=document.createElement('option');option.value=asset.filename;option.textContent=(asset.mime.startsWith('video/')?'فيديو — ':'صورة — ')+asset.original_name;option.dataset.kind=asset.mime.startsWith('video/')?'video':'image';mediaSelect.appendChild(option);mediaSelect.value=scene.media_filename||'';syncTimestamp()})).catch(()=>{});
  card.append(mediaLabel,mediaSelect,timestampWrap);
  const preview=document.createElement('img');preview.alt='معاينة المشهد '+(index+1);preview.hidden=true;preview.style.maxWidth='100%';preview.style.maxHeight='360px';
  const previewButton=document.createElement('button');previewButton.textContent='معاينة المشهد';previewButton.onclick=()=>{preview.src='/api/projects/'+activeProject.id+'/scenes/'+index+'/preview?t='+Date.now();preview.hidden=false};
  card.append(previewButton,preview);
  const subtitlePositionLabel=document.createElement('label');subtitlePositionLabel.textContent='موضع الترجمة المحروقة';
  const subtitlePosition=document.createElement('select');subtitlePosition.dataset.field='subtitle_position';
  [['upper','أعلى'],['middle','وسط'],['lower','أسفل']].forEach(([value,label])=>{const option=document.createElement('option');option.value=value;option.textContent=label;subtitlePosition.appendChild(option)});
  subtitlePosition.value=scene.subtitle_position||'lower';card.append(subtitlePositionLabel,subtitlePosition);
  const subtitleStyle=document.createElement('div');subtitleStyle.className='grid';
  const subtitleColorLabel=document.createElement('label');subtitleColorLabel.textContent='لون الترجمة';
  const subtitleColor=document.createElement('select');subtitleColor.dataset.field='subtitle_color';
  [['white','أبيض'],['yellow','أصفر دافئ'],['cyan','سماوي']].forEach(([value,label])=>{const option=document.createElement('option');option.value=value;option.textContent=label;subtitleColor.appendChild(option)});
  subtitleColor.value=scene.subtitle_color||'white';subtitleColorLabel.appendChild(subtitleColor);
  const subtitleFontLabel=document.createElement('label');subtitleFontLabel.textContent='عائلة خط الترجمة';
  const subtitleFont=document.createElement('select');subtitleFont.dataset.field='subtitle_font_family';
  availableSubtitleFonts.forEach(({id,label})=>{const option=document.createElement('option');option.value=id;option.textContent=label;subtitleFont.appendChild(option)});
  const requestedFont=scene.subtitle_font_family||'auto';
  subtitleFont.value=availableSubtitleFonts.some(font=>font.id===requestedFont)?requestedFont:'auto';
  subtitleFontLabel.appendChild(subtitleFont);
  const subtitleSizeLabel=document.createElement('label');subtitleSizeLabel.textContent='حجم خط الترجمة (24–56)';
  const subtitleSize=document.createElement('input');subtitleSize.type='range';subtitleSize.min='24';subtitleSize.max='56';subtitleSize.step='2';subtitleSize.value=scene.subtitle_font_size??36;subtitleSize.dataset.field='subtitle_font_size';subtitleSizeLabel.appendChild(subtitleSize);
  const subtitlePanelLabel=document.createElement('label');subtitlePanelLabel.textContent='عتامة خلفية الترجمة (0–220)';
  const subtitlePanel=document.createElement('input');subtitlePanel.type='range';subtitlePanel.min='0';subtitlePanel.max='220';subtitlePanel.step='5';subtitlePanel.value=scene.subtitle_bg_opacity??165;subtitlePanel.dataset.field='subtitle_bg_opacity';subtitlePanelLabel.appendChild(subtitlePanel);
  const subtitleOutlineLabel=document.createElement('label');subtitleOutlineLabel.textContent='سماكة حدود النص (0–8)';
  const subtitleOutline=document.createElement('input');subtitleOutline.type='range';subtitleOutline.min='0';subtitleOutline.max='8';subtitleOutline.step='1';subtitleOutline.value=scene.subtitle_outline_width??2;subtitleOutline.dataset.field='subtitle_outline_width';subtitleOutlineLabel.appendChild(subtitleOutline);
  const subtitleShadowLabel=document.createElement('label');subtitleShadowLabel.textContent='تمويه ظل الترجمة (0–12)';
  const subtitleShadow=document.createElement('input');subtitleShadow.type='range';subtitleShadow.min='0';subtitleShadow.max='12';subtitleShadow.step='1';subtitleShadow.value=scene.subtitle_shadow_blur??0;subtitleShadow.dataset.field='subtitle_shadow_blur';subtitleShadowLabel.appendChild(subtitleShadow);
  subtitleStyle.append(subtitleColorLabel,subtitleFontLabel,subtitleSizeLabel,subtitlePanelLabel,subtitleOutlineLabel,subtitleShadowLabel);card.appendChild(subtitleStyle);
  const save=document.createElement('button');save.textContent='حفظ المشهد';save.onclick=()=>saveScene(index,card);
  const up=document.createElement('button');up.textContent='أعلى';up.disabled=index===0;up.onclick=()=>moveScene(index,-1);
  const down=document.createElement('button');down.textContent='أسفل';down.disabled=index===data.scenes.length-1;down.onclick=()=>moveScene(index,1);
  const copy=document.createElement('button');copy.textContent='نسخ';copy.onclick=()=>sceneAction(index,'duplicate');
  const del=document.createElement('button');del.textContent='حذف';del.onclick=()=>sceneAction(index,'delete');
  card.append(save,up,down,copy,del);host.appendChild(card);
 });
 const add=document.createElement('button');add.textContent='إضافة مشهد';add.onclick=addScene;host.appendChild(add);
}
async function saveScene(index,card){try{const scene={...activeProject.data.scenes[index]};card.querySelectorAll('[data-field]').forEach(el=>scene[el.dataset.field]=['duration','media_timestamp','transition_duration','subtitle_font_size','subtitle_bg_opacity','subtitle_outline_width'].includes(el.dataset.field)?Number(el.value):el.value);await api('/api/projects/'+activeProject.id+'/scenes/'+index,{method:'PUT',headers:{'Content-Type':'application/json'},body:JSON.stringify(scene)});await openProject(activeProject.id);notice.textContent='تم حفظ المشهد.'}catch(e){alert(e.message)}}
async function moveScene(index,delta){try{const order=activeProject.data.scenes.map((_,i)=>i);[order[index],order[index+delta]]=[order[index+delta],order[index]];await api('/api/projects/'+activeProject.id+'/scenes/reorder',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({order})});await openProject(activeProject.id)}catch(e){alert(e.message)}}
async function reorderScenes(from,to){try{const order=activeProject.data.scenes.map((_,i)=>i);const moved=order.splice(from,1)[0];order.splice(to,0,moved);await api('/api/projects/'+activeProject.id+'/scenes/reorder',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({order})});await openProject(activeProject.id)}catch(e){alert('تعذر إعادة ترتيب المشاهد: '+e.message)}}
async function sceneAction(index,action){try{const method=action==='delete'?'DELETE':'POST';if(action==='delete'&&!confirm('حذف هذا المشهد؟'))return;await api('/api/projects/'+activeProject.id+'/scenes/'+index+(action==='duplicate'?'/duplicate':''),{method});await openProject(activeProject.id)}catch(e){alert(e.message)}}
async function addScene(){try{await api('/api/projects/'+activeProject.id+'/scenes',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({duration:4,narration:'اكتب التعليق الصوتي',visual:'اكتب وصف المشهد',caption:'عنوان المشهد',style:activeProject.data.style||'documentary'})});await openProject(activeProject.id)}catch(e){alert(e.message)}}
async function duplicate(id){try{await api('/api/projects/'+id+'/duplicate',{method:'POST'});refresh()}catch(e){alert(e.message)}}
async function removeProject(id){if(!confirm('هل تريد حذف المشروع؟ لن يتم حذف ملفات الوسائط المرفوعة.'))return;try{await api('/api/projects/'+id,{method:'DELETE'});refresh()}catch(e){alert(e.message)}}
document.getElementById('tts-form').onsubmit=async event=>{event.preventDefault();const form=event.target,button=form.querySelector('button'),result=document.getElementById('tts-result');button.disabled=true;result.textContent='جارٍ توليد الصوت محلياً…';try{const payload=Object.fromEntries(new FormData(form));const data=await api('/api/audio/synthesize',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)});result.replaceChildren();const audio=document.createElement('audio');audio.controls=true;audio.src=data.preview_url;audio.style.width='100%';const link=document.createElement('a');link.href=data.download_url;link.download=data.asset.original_name;link.textContent='تنزيل ملف WAV';link.className='links';const note=document.createElement('p');note.textContent='المدة: '+data.asset.duration.toFixed(1)+' ثانية — حُفظ في مكتبة الوسائط ويمكن اختياره مباشرة في خلاط الصوت.';result.append(note,audio,link);form.elements.text.value='';refreshMedia()}catch(error){result.textContent='تعذر توليد الصوت: '+error.message}finally{button.disabled=false}};
document.getElementById('audio').onclick=async()=>{try{document.getElementById('audio-result').textContent=JSON.stringify(await api('/api/audio/capabilities'),null,2)}catch(e){document.getElementById('audio-result').textContent=e.message}};
document.getElementById('health').onclick=async()=>{try{document.getElementById('health-result').textContent=JSON.stringify(await api('/api/system/health'),null,2)}catch(e){document.getElementById('health-result').textContent=e.message}};
document.getElementById('upload').onsubmit=async e=>{e.preventDefault();try{const r=await fetch('/api/media',{method:'POST',body:new FormData(e.target)}),j=await r.json();if(!r.ok)throw Error(j.error);document.getElementById('upload-result').textContent='تم الرفع: '+j.filename+' — الترخيص: '+j.license;e.target.reset();refreshMedia()}catch(x){document.getElementById('upload-result').textContent=x.message}};
async function refreshMedia(){try{const data=await api('/api/media'),host=document.getElementById('media-assets');host.innerHTML='';data.assets.forEach(asset=>{const card=document.createElement('div');card.className='item';const title=document.createElement('b');title.textContent=asset.original_name+' — '+Math.round(asset.size/1024)+' KB';card.appendChild(title);const note=document.createElement('p');note.className='muted';note.textContent='الترخيص/المصدر: '+asset.license;card.appendChild(note);const url='/media/'+encodeURIComponent(asset.filename);let preview;if(asset.mime.startsWith('image/')){preview=document.createElement('img');preview.src=url;preview.alt=asset.original_name;preview.style.maxWidth='100%';preview.style.maxHeight='220px'}else if(asset.mime.startsWith('video/')){preview=document.createElement('video');preview.src=url;preview.controls=true;preview.style.maxWidth='100%'}else{preview=document.createElement('audio');preview.src=url;preview.controls=true}card.appendChild(preview);const chooser=document.createElement('input');chooser.type='file';chooser.hidden=true;chooser.accept=asset.mime.startsWith('image/')?'image/*':asset.mime.startsWith('video/')?'video/*':'audio/*';const replace=document.createElement('button');replace.textContent='استبدال الملف';replace.onclick=()=>chooser.click();chooser.onchange=async()=>{if(!chooser.files.length)return;const form=new FormData();form.append('file',chooser.files[0]);form.append('license',asset.license||'');try{const response=await fetch('/api/media/'+encodeURIComponent(asset.filename),{method:'PUT',body:form}),result=await response.json();if(!response.ok)throw Error(result.error);refreshMedia()}catch(error){alert(error.message)}};card.append(chooser,replace);host.appendChild(card)})}catch(e){document.getElementById('media-assets').textContent=e.message}}
document.getElementById('import-project').onsubmit=async event=>{event.preventDefault();const result=document.getElementById('import-result');try{const response=await fetch('/api/projects/import',{method:'POST',body:new FormData(event.target)}),data=await response.json();if(!response.ok)throw Error(data.error);result.textContent='تم استيراد المشروع: '+data.id;event.target.reset();refresh()}catch(error){result.textContent=error.message}};
refresh();refreshMedia();refreshJobs();
</script></body></html>"""

def _json_error(message,code=400): return jsonify(error=message),code

def _resolve_scene_media(project,workdir=None):
    """Resolve an uploaded image or extract one bounded still frame from an uploaded video."""
    for index,scene in enumerate(project.get("scenes",[])):
        filename=scene.get("media_filename")
        if not filename: continue
        if filename!=secure_filename(filename): raise ValueError("اسم وسيط المشهد غير صالح")
        ext=filename.rsplit(".",1)[-1].lower() if "." in filename else ""
        if ext not in {"png","jpg","jpeg","webp","mp4","mov"}:
            raise ValueError("خلفية المشهد يجب أن تكون صورة أو فيديو")
        path=os.path.realpath(os.path.join(UPLOADS,filename))
        upload_root=os.path.realpath(UPLOADS)
        if os.path.commonpath([path,upload_root])!=upload_root or not os.path.isfile(path):
            raise ValueError("ملف خلفية المشهد غير موجود")
        if ext in {"png","jpg","jpeg","webp"}:
            scene["_media_path"]=path
            continue
        try: timestamp=float(scene.get("media_timestamp",0) or 0)
        except (TypeError,ValueError): raise ValueError("زمن استخراج إطار الفيديو غير صالح")
        if not (0<=timestamp<86400): raise ValueError("زمن استخراج الإطار يجب أن يكون بين صفر و24 ساعة")
        report=probe_media(path)
        if not report.get("ok"): raise ValueError("تعذر قراءة الفيديو: "+str(report.get("error","خطأ غير معروف")))
        if timestamp>=report["duration"]: raise ValueError("زمن استخراج الإطار يتجاوز مدة الفيديو")
        if not shutil.which("ffmpeg"): raise RuntimeError("يلزم تثبيت FFmpeg لاستخراج إطار الفيديو")
        if workdir is None: raise RuntimeError("مساحة مؤقتة مطلوبة لاستخراج إطار الفيديو")
        os.makedirs(workdir,exist_ok=True)
        frame=os.path.join(workdir,f"video-scene-{index}-{uuid.uuid4().hex}.jpg")
        result=subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-ss",f"{timestamp:.3f}","-i",path,
                               "-frames:v","1","-vf","scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920",
                               "-q:v","2",frame],capture_output=True,text=True,timeout=45)
        if result.returncode or not os.path.isfile(frame) or os.path.getsize(frame)<128:
            raise RuntimeError("فشل استخراج إطار الفيديو: "+result.stderr[-1000:])
        scene["_media_path"]=frame

def _run_job(job_id,project,cancel_event=None):
    folder=os.path.join(OUT,job_id)
    try:
        store.update_job(job_id,status="running",progress=5,message="التحقق من المشروع")
        report=validate_project(project)
        if not report["ok"]: raise ValueError("فشل فحص المشروع: "+"؛ ".join(report["errors"]))
        os.makedirs(folder,exist_ok=True)
        with open(os.path.join(folder,"script.json"),"w",encoding="utf-8") as f: json.dump(project,f,ensure_ascii=False,indent=2)
        make_srt(project["scenes"],os.path.join(folder,"subtitles.srt"))
        store.update_job(job_id,progress=15,message="إنشاء المشاهد وتركيب الفيديو")
        with tempfile.TemporaryDirectory(prefix="studio-scene-media-") as media_workdir:
            _resolve_scene_media(project,media_workdir)
            video=render(project,folder, progress_callback=lambda value: store.update_job(job_id,progress=15+int(value*0.8),message="رندر المشاهد"), cancel_event=cancel_event)
        if cancel_event is not None and cancel_event.is_set(): raise RuntimeError("تم إلغاء عملية الرندر")
        store.update_job(job_id,progress=90,message="التحقق من ملف الفيديو")
        media=probe_media(video)
        if not media["ok"]: raise RuntimeError("فشل التحقق من الفيديو: "+media["error"])
        w,h=media["video"]["width"],media["video"]["height"]
        expected={"vertical":(1080,1920),"landscape":(1920,1080),"square":(1080,1080)}[project.get("profile","vertical")]
        if (w,h)!=expected: raise RuntimeError(f"أبعاد غير متوقعة: {w}x{h}")
        report.update({"render":{"ok":True,"duration":media["duration"],"width":w,"height":h,"codec":media["video"].get("codec_name"),"has_audio":media["has_audio"]}})
        with open(os.path.join(folder,"quality.json"),"w",encoding="utf-8") as f: json.dump(report,f,ensure_ascii=False,indent=2)
        if cancel_event is not None and cancel_event.is_set(): raise RuntimeError("تم إلغاء عملية الرندر")
        store.update_job(job_id,status="done",progress=100,message="اكتمل الرندر والتحقق من MP4")
    except Exception as exc:
        if cancel_event is not None and cancel_event.is_set():
            store.update_job(job_id,status="cancelled",message="تم إلغاء المهمة",error=None)
        else:
            logger.exception("render job failed job_id=%s",job_id)
            store.update_job(job_id,status="error",message="فشل إنشاء الفيديو",error=str(exc))
    finally:
        CANCEL_EVENTS.pop(job_id,None)

def _system_health():
    disk=shutil.disk_usage(ROOT)
    ram_available=None
    try:
        with open("/proc/meminfo",encoding="ascii") as stream:
            for line in stream:
                if line.startswith("MemAvailable:"):
                    ram_available=int(line.split()[1])//1024
                    break
    except (OSError,ValueError):
        try: ram_available=(os.sysconf("SC_AVPHYS_PAGES")*os.sysconf("SC_PAGE_SIZE"))//(1024*1024)
        except (ValueError,OSError,AttributeError): pass
    tools={"ffmpeg":shutil.which("ffmpeg"),"ffprobe":shutil.which("ffprobe")}
    database_ok=True
    try: store.list_projects(1)
    except Exception: database_ok=False
    return {"ok":bool(tools["ffmpeg"] and tools["ffprobe"] and database_ok and disk.free>256*1024*1024),
            "tools":tools,"database":database_ok,"storage_free_mb":disk.free//(1024*1024),
            "storage_total_mb":disk.total//(1024*1024),"ram_available_mb":ram_available,
            "low_memory":ram_available is not None and ram_available<512}

@app.get("/api/fonts")
def list_local_fonts():
    return jsonify(fonts=available_font_families())

@app.get("/health")
def health():
    status=_system_health()
    return jsonify(status),200 if status["ok"] else 503

@app.get("/api/system/health")
def system_health():
    return jsonify(_system_health())

def _cleanup_render_temporaries():
    output_root=os.path.realpath(OUT)
    removed=0;freed=0
    for job in store.list_jobs(200):
        if job["status"] in {"queued","running"}: continue
        folder=os.path.realpath(job.get("output_dir") or os.path.join(OUT,job["id"]))
        try: safe=os.path.commonpath([folder,output_root])==output_root
        except ValueError: safe=False
        if not safe or not os.path.isdir(folder): continue
        for name in os.listdir(folder):
            temporary=(name=="list.txt" or
                (name.startswith("scene_") and name.endswith(".jpg") and name[6:-4].isdigit()) or
                (name.startswith("title_") and name.endswith(".png") and name[6:-4].isdigit()) or
                (name.startswith("clip_") and name.endswith(".mp4") and name[5:-4].isdigit()) or
                (name.startswith("vector_") and name.endswith(".png") and name[7:-4].isdigit()))
            path=os.path.join(folder,name)
            if not temporary or os.path.islink(path) or not os.path.isfile(path): continue
            try:
                size=os.path.getsize(path);os.remove(path);removed+=1;freed+=size
            except OSError:
                logger.exception("temporary render cleanup failed job_id=%s filename=%s",job["id"],name)
    return {"removed_files":removed,"freed_bytes":freed}

@app.post("/api/storage/cleanup")
def cleanup_storage():
    result=_cleanup_render_temporaries()
    logger.info("temporary render cleanup removed=%s freed_bytes=%s",result["removed_files"],result["freed_bytes"])
    return jsonify(ok=True,**result)


@app.get("/")
def home(): return render_template_string(PAGE)

@app.get("/api/projects")
def projects(): return jsonify(projects=[{k:p[k] for k in ("id","title","updated_at")} for p in store.list_projects()])

def _start_render_job(project_id,project):
    job_id=store.create_job(project_id=project_id,output_dir=os.path.join(OUT,uuid.uuid4().hex))
    store.update_job(job_id,output_dir=os.path.join(OUT,job_id))
    cancel_event=threading.Event()
    CANCEL_EVENTS[job_id]=cancel_event
    threading.Thread(target=_run_job,args=(job_id,project,cancel_event),daemon=True).start()
    return job_id


@app.post("/api/projects")
def create_project():
    data=request.get_json(silent=True) or {}
    topic=data.get("topic","")
    if not isinstance(topic,str) or not topic.strip() or len(topic)>180: return _json_error("أدخل موضوعًا صحيحًا لا يتجاوز 180 حرفًا")
    try: duration=int(data.get("duration",30))
    except (TypeError,ValueError): return _json_error("المدة غير صالحة")
    if not 15<=duration<=180: return _json_error("المدة يجب أن تكون بين 15 و180 ثانية")
    style=data.get("style","documentary")
    if style not in {"documentary","story","education","advertising","news","facts","motivation"}: return _json_error("نوع المحتوى غير مدعوم")
    profile=data.get("profile","vertical")
    if profile not in {"vertical","landscape","square"}: return _json_error("صيغة الفيديو غير مدعومة")
    quality=data.get("quality","standard")
    if quality not in {"draft","standard","high"}: return _json_error("مستوى الجودة غير مدعوم")
    brief=data.get("brief",""); notes=data.get("research_notes",""); refs=data.get("references","")
    if not isinstance(brief,str) or len(brief)>2000 or not isinstance(notes,str) or len(notes)>8000 or not isinstance(refs,str) or len(refs)>12000:
        return _json_error("ملخص البحث أو المراجع تتجاوز الحدود المسموحة")
    references=[line.strip() for line in refs.splitlines() if line.strip()][:30]
    project=make_project(topic,duration,style,brief,notes,references); project.update({"profile":profile,"quality":quality})
    pid=store.save_project(project); jid=_start_render_job(pid,project)
    return jsonify(id=pid,job_id=jid),202

@app.route("/api/projects/<project_id>",methods=["GET","PUT","DELETE"])
def project_detail(project_id):
    p=store.get_project(project_id)
    if not p: return _json_error("المشروع غير موجود",404)
    if request.method=="GET": return jsonify(project=p)
    if request.method=="DELETE": store.delete_project(project_id); return jsonify(deleted=True)
    data=request.get_json(silent=True)
    if not isinstance(data,dict): return _json_error("بيانات المشروع غير صالحة")
    if "scenes" in data:
        report=validate_project(data)
        if not report["ok"]: return jsonify(error="بيانات المشاهد غير صالحة",report=report),400
    store.save_project(data,project_id); return jsonify(saved=True)

@app.post("/api/projects/<project_id>/render")
def render_saved_project(project_id):
    saved=store.get_project(project_id)
    if not saved: return _json_error("المشروع غير موجود",404)
    active=[job for job in store.list_jobs(200) if job.get("project_id")==project_id and job.get("status") in {"queued","running"}]
    if active: return _json_error("يوجد رندر نشط لهذا المشروع بالفعل",409)
    report=validate_project(saved["data"])
    if not report["ok"]: return jsonify(error="المشروع يحتاج إلى تصحيح قبل الرندر",report=report),400
    job_id=_start_render_job(project_id,saved["data"])
    return jsonify(job_id=job_id),202

@app.get("/api/projects/<project_id>/export")
def export_project(project_id):
    project=store.get_project(project_id)
    if not project: return _json_error("المشروع غير موجود",404)
    data=project["data"]
    include_library=request.args.get("include_library","").lower() in {"1","true","yes"}
    buffer=BytesIO()
    try:
        upload_root=os.path.realpath(UPLOADS)
        with zipfile.ZipFile(buffer,"w",compression=zipfile.ZIP_DEFLATED) as archive:
            project_bytes=json.dumps(data,ensure_ascii=False,indent=2).encode("utf-8")
            archive.writestr("project.json",project_bytes)
            total_bytes=len(project_bytes)
            included=set()
            media_names=[]
            for scene in data.get("scenes",[]):
                filename=scene.get("media_filename")
                if filename and filename not in included:
                    media_names.append((filename,True))
                    included.add(filename)
            if include_library:
                for entry in os.scandir(upload_root):
                    if not entry.name.endswith(".json") or not entry.is_file(follow_symlinks=False):
                        continue
                    try:
                        with open(entry.path,encoding="utf-8") as sidecar_stream:
                            metadata=json.load(sidecar_stream)
                    except (OSError,ValueError):
                        continue
                    filename=metadata.get("filename")
                    if not isinstance(filename,str) or entry.name!=filename+".json":
                        continue
                    if filename not in included:
                        media_names.append((filename,False))
                        included.add(filename)
            entry_count=1
            for filename,required in media_names:
                if filename!=secure_filename(filename) or "/" in filename or "\\" in filename:
                    if required: raise ValueError("مرجع وسيط غير صالح")
                    continue
                path=os.path.join(upload_root,filename)
                if os.path.islink(path) or not os.path.isfile(path):
                    if required: raise ValueError("ملف وسيط مفقود: "+filename)
                    continue
                try:
                    if os.path.commonpath([os.path.realpath(path),upload_root])!=upload_root:
                        if required: raise ValueError("ملف الوسيط خارج مجلد الرفع")
                        continue
                except ValueError:
                    if required: raise ValueError("مسار وسيط غير صالح")
                    continue
                sidecar=path+".json"
                sidecar_ok=os.path.isfile(sidecar) and not os.path.islink(sidecar)
                size=os.path.getsize(path)+(os.path.getsize(sidecar) if sidecar_ok else 0)
                entry_count+=1+int(sidecar_ok)
                if entry_count>100: raise ValueError("عدد ملفات مكتبة الوسائط يتجاوز حد حزمة المشروع (100)")
                if total_bytes+size>250*1024*1024: raise ValueError("حجم حزمة المشروع بعد التصدير يتجاوز 250MB")
                archive.write(path,"media/"+filename)
                if sidecar_ok: archive.write(sidecar,"media/"+filename+".json")
                total_bytes+=size
        buffer.seek(0)
        suffix="-library" if include_library else ""
        return send_file(buffer,mimetype="application/zip",as_attachment=True,download_name="studio-project-"+project_id+suffix+".zip")
    except Exception as exc:
        return _json_error("تعذر تصدير المشروع: "+str(exc),400)

@app.post("/api/projects/import")
def import_project():
    upload=request.files.get("file")
    if not upload or not upload.filename or not upload.filename.lower().endswith(".zip"):
        return _json_error("اختر ملف مشروع ZIP")
    raw=upload.read()
    if len(raw)>250*1024*1024: return _json_error("حجم حزمة المشروع يتجاوز 250MB")
    saved=[]
    try:
        with zipfile.ZipFile(BytesIO(raw)) as archive:
            entries=archive.infolist()
            if len(entries)>100: raise ValueError("عدد ملفات الحزمة كبير")
            if len({entry.filename for entry in entries})!=len(entries): raise ValueError("الحزمة تحتوي أسماء مكررة")
            total=sum(entry.file_size for entry in entries)
            if total>250*1024*1024: raise ValueError("الحجم بعد فك الضغط يتجاوز 250MB")
            for entry in entries:
                name=entry.filename
                mode=entry.external_attr>>16
                if name.startswith("/") or "\\" in name or ".." in name.split("/") or stat.S_ISLNK(mode):
                    raise ValueError("مسار غير آمن داخل الحزمة")
                if name not in {"project.json"} and not (name.startswith("media/") and name.count("/")==1):
                    raise ValueError("الحزمة تحتوي مسارًا غير مسموح")
            data=json.loads(archive.read("project.json").decode("utf-8"))
            report=validate_project(data)
            if not report["ok"]: raise ValueError("بيانات المشروع غير صالحة: "+"; ".join(report["errors"]))
            mapping={}
            for entry in entries:
                name=entry.filename
                if not name.startswith("media/") or name.endswith(".json"): continue
                filename=name.split("/",1)[1]
                ext=filename.rsplit(".",1)[-1].lower() if "." in filename else ""
                if filename!=secure_filename(filename) or ext not in {"png","jpg","jpeg","webp","mp4","mov"}:
                    raise ValueError("وسيط مشهد غير مسموح")
                content=archive.read(name)
                if len(content)>250*1024*1024: raise ValueError("ملف وسيط كبير")
                stream=BytesIO(content)
                if not _valid_upload_signature(stream,ext): raise ValueError("توقيع الوسيط غير صالح")
                new_name=uuid.uuid4().hex+"."+ext
                new_path=os.path.join(UPLOADS,new_name)
                with open(new_path,"wb") as target: target.write(content)
                saved.append(new_path)
                _verify_media_file(new_path,ext)
                mapping[filename]=new_name
                meta_name=name+".json"
                try: meta=json.loads(archive.read(meta_name).decode("utf-8"))
                except KeyError: meta={"license":"مستوردة — المصدر الأصلي غير مرفق"}
                meta.update({"filename":new_name,"original_name":meta.get("original_name",filename),
                             "size":len(content),"mime":mimetypes.guess_type(filename)[0] or "image/"+ext})
                with open(new_path+".json","w",encoding="utf-8") as target: json.dump(meta,target,ensure_ascii=False)
                saved.append(new_path+".json")
            for scene in data.get("scenes",[]):
                old=scene.get("media_filename")
                if old:
                    if old not in mapping: raise ValueError("حزمة المشروع لا تحتوي وسيط المشهد: "+old)
                    scene["media_filename"]=mapping[old]
            project_id=store.save_project(data)
            return jsonify(id=project_id,imported_media=len(mapping)),201
    except Exception as exc:
        for path in saved:
            if os.path.exists(path): os.remove(path)
        return _json_error("تعذر استيراد المشروع: "+str(exc),400)

@app.post("/api/projects/<project_id>/duplicate")
def duplicate_project(project_id):
    p=store.get_project(project_id)
    if not p: return _json_error("المشروع غير موجود",404)
    data=p["data"]; data["title"]=str(data.get("title","مشروع"))+" — نسخة"
    return jsonify(id=store.save_project(data)),201

@app.post("/api/projects/<project_id>/scenes")
def add_scene(project_id):
    p=store.get_project(project_id)
    if not p: return _json_error("المشروع غير موجود",404)
    scene=request.get_json(silent=True)
    if not isinstance(scene,dict): return _json_error("بيانات المشهد غير صالحة")
    scenes=p["data"].setdefault("scenes",[])
    scene=dict(scene); scene["number"]=len(scenes)+1
    scenes.append(scene)
    report=validate_project(p["data"])
    if not report["ok"]: return jsonify(error="المشهد غير صالح",report=report),400
    store.save_project(p["data"],project_id)
    return jsonify(scene=scene,index=len(scenes)-1),201

@app.put("/api/projects/<project_id>/scenes/<int:index>")
def edit_scene(project_id,index):
    p=store.get_project(project_id)
    if not p: return _json_error("المشروع غير موجود",404)
    scenes=p["data"].get("scenes",[])
    if index<0 or index>=len(scenes): return _json_error("المشهد غير موجود",404)
    scene=request.get_json(silent=True)
    if not isinstance(scene,dict): return _json_error("بيانات المشهد غير صالحة")
    scene["number"]=index+1; scenes[index]=scene
    report=validate_project(p["data"])
    if not report["ok"]: return jsonify(error="المشهد غير صالح",report=report),400
    store.save_project(p["data"],project_id)
    return jsonify(saved=True,scene=scene)

@app.post("/api/projects/<project_id>/scenes/reorder")
def reorder_scenes(project_id):
    p=store.get_project(project_id)
    if not p: return _json_error("المشروع غير موجود",404)
    order=(request.get_json(silent=True) or {}).get("order")
    scenes=p["data"].get("scenes",[])
    if not isinstance(order,list) or len(order)!=len(scenes) or sorted(order)!=list(range(len(scenes))):
        return _json_error("ترتيب المشاهد يجب أن يحتوي كل فهرس مرة واحدة")
    p["data"]["scenes"]=[scenes[i] for i in order]
    for i,scene in enumerate(p["data"]["scenes"],1): scene["number"]=i
    store.save_project(p["data"],project_id)
    return jsonify(saved=True,scenes=p["data"]["scenes"])

@app.post("/api/projects/<project_id>/scenes/<int:index>/duplicate")
def duplicate_scene(project_id,index):
    p=store.get_project(project_id)
    if not p: return _json_error("المشروع غير موجود",404)
    scenes=p["data"].get("scenes",[])
    if index<0 or index>=len(scenes): return _json_error("المشهد غير موجود",404)
    copied=dict(scenes[index]); copied["number"]=index+2
    scenes.insert(index+1,copied)
    for i,scene in enumerate(scenes,1): scene["number"]=i
    store.save_project(p["data"],project_id)
    return jsonify(saved=True,index=index+1),201

@app.delete("/api/projects/<project_id>/scenes/<int:index>")
def delete_scene(project_id,index):
    p=store.get_project(project_id)
    if not p: return _json_error("المشروع غير موجود",404)
    scenes=p["data"].get("scenes",[])
    if index<0 or index>=len(scenes): return _json_error("المشهد غير موجود",404)
    if len(scenes)==1: return _json_error("لا يمكن حذف آخر مشهد")
    scenes.pop(index)
    for i,scene in enumerate(scenes,1): scene["number"]=i
    store.save_project(p["data"],project_id)
    return jsonify(saved=True,scene_count=len(scenes))

@app.get("/api/media")
def list_media():
    assets=[]
    for name in os.listdir(UPLOADS):
        if not name.endswith(".json"): continue
        try:
            with open(os.path.join(UPLOADS,name),encoding="utf-8") as f: assets.append(json.load(f))
        except (OSError,ValueError): continue
    assets.sort(key=lambda item:item.get("filename",""))
    return jsonify(assets=assets)

@app.get("/api/projects/<project_id>/scenes/<int:index>/preview")
def scene_preview(project_id,index):
    project=store.get_project(project_id)
    if not project: return _json_error("المشروع غير موجود",404)
    scenes=project["data"].get("scenes",[])
    if index<0 or index>=len(scenes): return _json_error("المشهد غير موجود",404)
    try:
        scene=dict(scenes[index])
        with tempfile.TemporaryDirectory(prefix="studio-preview-media-") as media_workdir:
            _resolve_scene_media({"scenes":[scene]},media_workdir)
            preview=render_scene_preview(scene,index,project["data"].get("profile","vertical"))
        return send_file(BytesIO(preview),mimetype="image/jpeg",max_age=0)
    except Exception as exc:
        return _json_error("تعذر إنشاء معاينة المشهد: "+str(exc),400)

@app.get("/api/jobs")
def list_job_history():
    jobs=[]
    root=os.path.realpath(OUT)
    for job in store.list_jobs(100):
        folder=os.path.realpath(job.get("output_dir") or os.path.join(OUT,job["id"]))
        downloads=[]
        try: safe=os.path.commonpath([folder,root])==root
        except ValueError: safe=False
        if safe and job["status"]=="done":
            downloads=[name for name in sorted(DOWNLOADS) if os.path.isfile(os.path.join(folder,name))]
        jobs.append({key:job.get(key) for key in ("id","status","progress","message","created_at","project_title")}|{"downloads":downloads})
    return jsonify(jobs=jobs)

@app.get("/api/jobs/<job_id>")
def job_status(job_id):
    j=store.get_job(job_id)
    if not j: return _json_error("المهمة غير موجودة",404)
    return jsonify({k:j[k] for k in ("id","status","progress","message","error")})

@app.post("/api/jobs/<job_id>/cancel")
def cancel_job(job_id):
    job=store.get_job(job_id)
    if not job: return _json_error("المهمة غير موجودة",404)
    if job["status"] not in {"queued","running"}: return _json_error("لا يمكن إلغاء مهمة ليست قيد التنفيذ",409)
    event=CANCEL_EVENTS.get(job_id)
    if event is None: return _json_error("المهمة لا تملك عامل تنفيذ نشطًا",409)
    event.set()
    store.update_job(job_id,status="cancelled",message="جارٍ إيقاف المهمة بعد نقطة الرندر الحالية")
    return jsonify(cancel_requested=True)

@app.post("/api/jobs/<job_id>/retry")
def retry_job(job_id):
    previous=store.get_job(job_id)
    if not previous: return _json_error("المهمة غير موجودة",404)
    if previous["status"] not in {"error","cancelled"}: return _json_error("إعادة المحاولة متاحة للمهام الفاشلة أو الملغاة فقط",409)
    project=store.get_project(previous.get("project_id"))
    if not project: return _json_error("المشروع الأصلي غير موجود",404)
    new_id=_start_render_job(project["id"],project["data"])
    return jsonify(job_id=new_id),202

@app.post("/api/jobs/<job_id>/mix-audio")
def mix_job_audio(job_id):
    job=store.get_job(job_id)
    if not job: return _json_error("المهمة غير موجودة",404)
    if job["status"]!="done": return _json_error("يجب اكتمال الرندر قبل إضافة الصوت",409)
    narration=request.files.get("narration")
    narration_asset=request.form.get("narration_asset","").strip()
    music=request.files.get("music")
    music_asset=request.form.get("music_asset","").strip()
    if (not narration or not narration.filename) and not narration_asset:
        return _json_error("ارفع ملف التعليق الصوتي أو اختر تسجيلاً من المكتبة")
    folder=os.path.realpath(os.path.join(OUT,job_id))
    if os.path.commonpath([folder,os.path.realpath(OUT)])!=os.path.realpath(OUT): return _json_error("مسار غير صالح",400)
    audio_ext={"wav","mp3","m4a","ogg"}
    saved=[]
    audio_token=uuid.uuid4().hex
    mixed=os.path.join(folder,"final.with-audio-"+audio_token+".mp4")
    def accept_audio(upload,label):
        ext=upload.filename.rsplit(".",1)[-1].lower()
        if ext not in audio_ext or not _valid_upload_signature(upload.stream,ext):
            raise ValueError("ملف صوتي غير صالح: "+label)
        path=os.path.join(folder,label+"-"+audio_token+"."+ext)
        upload.save(path)
        _verify_media_file(path,ext)
        saved.append(path)
        return path
    def accept_library_audio(filename,label):
        if filename!=secure_filename(filename) or filename.rsplit(".",1)[-1].lower() not in audio_ext:
            raise ValueError("مرجع صوت المكتبة غير صالح")
        path=os.path.realpath(os.path.join(UPLOADS,filename))
        if os.path.commonpath([path,os.path.realpath(UPLOADS)])!=os.path.realpath(UPLOADS) or not os.path.isfile(path):
            raise ValueError("ملف الصوت المحدد غير موجود في المكتبة")
        _verify_media_file(path,filename.rsplit(".",1)[-1].lower())
        return path
    try:
        voice_path=accept_audio(narration,"narration") if narration and narration.filename else accept_library_audio(narration_asset,"narration")
        music_path=(accept_audio(music,"background") if music and music.filename else
                    accept_library_audio(music_asset,"background") if music_asset else None)
        video=os.path.join(folder,"final.mp4")
        mix_audio(video,voice_path,mixed,music_path,
                  request.form.get("narration_volume",1.0),
                  request.form.get("music_volume",0.18),
                  request.form.get("narration_start",0),
                  request.form.get("trim_start",0),
                  request.form.get("trim_end"),
                  request.form.get("fade_in",0),
                  request.form.get("fade_out",0),
                  request.form.get("ducking")=="true",
                  request.form.get("normalize")=="true")
        report=probe_media(mixed)
        if not report["ok"] or not report["has_audio"]:
            raise RuntimeError("لم يتم التحقق من المسار الصوتي الناتج")
        os.replace(mixed,video)
        quality_path=os.path.join(folder,"quality.json")
        try:
            with open(quality_path,encoding="utf-8") as stream: quality=json.load(stream)
        except (OSError,ValueError): quality={}
        quality.setdefault("render",{}).update({"has_audio":True,"audio_mixed":True})
        with open(quality_path,"w",encoding="utf-8") as stream: json.dump(quality,stream,ensure_ascii=False,indent=2)
        store.update_job(job_id,message="تم تركيب التعليق الصوتي والتحقق من مسار AAC")
        return jsonify(ok=True,has_audio=True,duration=report["duration"])
    except Exception as exc:
        logger.exception("audio mix failed job_id=%s",job_id)
        return _json_error("فشل تركيب الصوت: "+str(exc),400)
    finally:
        for path in saved+[mixed]:
            if os.path.exists(path): os.remove(path)

@app.get("/api/audio/capabilities")
def audio_capabilities(): return jsonify(discover_audio())

@app.post("/api/audio/synthesize")
def synthesize_audio():
    payload=request.get_json(silent=True) or {}
    filename=uuid.uuid4().hex+".wav"
    path=os.path.join(UPLOADS,filename)
    try:
        result=synthesize_narration(payload.get("text",""),path,
                                    voice=payload.get("voice","ar"),
                                    speed=payload.get("speed",155),
                                    pitch=payload.get("pitch",50))
        meta={"filename":filename,"original_name":"تعليق عربي مولد محلياً.wav",
              "license":"توليد محلي بواسطة eSpeak NG — لا يتطلب API خارجي",
              "mime":"audio/wav","size":os.path.getsize(path),
              "duration":result["duration"],"voice":result["voice"]}
        with open(path+".json","w",encoding="utf-8") as stream:
            json.dump(meta,stream,ensure_ascii=False)
        return jsonify(asset=meta,preview_url="/media/"+filename,
                       download_url="/media/"+filename),201
    except (ValueError,RuntimeError) as exc:
        for candidate in (path,path+".json"):
            if os.path.exists(candidate): os.remove(candidate)
        return _json_error(str(exc),400)
    except Exception:
        logger.exception("local Arabic TTS failed")
        for candidate in (path,path+".json"):
            if os.path.exists(candidate): os.remove(candidate)
        return _json_error("حدث خطأ أثناء توليد التعليق الصوتي المحلي",500)

def _valid_upload_signature(stream, ext):
    head=stream.read(32)
    stream.seek(0)
    signatures={
        "png":head.startswith(b"\x89PNG\r\n\x1a\n"),
        "jpg":head.startswith(b"\xff\xd8\xff"),
        "jpeg":head.startswith(b"\xff\xd8\xff"),
        "webp":head.startswith(b"RIFF") and head[8:12]==b"WEBP",
        "mp4":len(head)>=12 and head[4:8]==b"ftyp",
        "mov":len(head)>=12 and head[4:8]==b"ftyp",
        "wav":head.startswith(b"RIFF") and head[8:12]==b"WAVE",
        "mp3":head.startswith(b"ID3") or (len(head)>=2 and head[0]==0xff and (head[1]&0xe0)==0xe0),
        "m4a":len(head)>=12 and head[4:8]==b"ftyp",
        "ogg":head.startswith(b"OggS"),
    }
    return signatures.get(ext,False)

def _verify_media_file(path,ext):
    if ext in {"png","jpg","jpeg","webp"}:
        with Image.open(path) as image: image.verify()
    else:
        if not shutil.which("ffprobe"):
            raise RuntimeError("يلزم تثبيت ffprobe للتحقق من ملفات الصوت والفيديو")
        probe=subprocess.run(["ffprobe","-v","error","-show_entries","stream=codec_type","-of","csv=p=0",path],capture_output=True,text=True,timeout=20)
        expected="video" if ext in {"mp4","mov"} else "audio"
        if probe.returncode or expected not in probe.stdout.splitlines():
            raise ValueError("نوع المسار داخل الملف لا يطابق الامتداد")

@app.put("/api/media/<filename>")
def replace_media(filename):
    if filename!=secure_filename(filename) or "." not in filename: return _json_error("اسم ملف غير صالح",400)
    path=os.path.join(UPLOADS,filename); sidecar=path+".json"
    if not os.path.isfile(path) or not os.path.isfile(sidecar): return _json_error("الأصل غير موجود",404)
    file=request.files.get("file")
    if not file or not file.filename: return _json_error("اختر ملف الاستبدال")
    ext=filename.rsplit(".",1)[1].lower()
    if file.filename.rsplit(".",1)[-1].lower()!=ext or ext not in ALLOWED: return _json_error("يجب أن يكون امتداد الملف البديل مطابقًا للأصل")
    if not _valid_upload_signature(file.stream,ext): return _json_error("محتوى الملف لا يطابق امتداده")
    temp_path=path+".replacement"
    try:
        file.save(temp_path)
        if os.path.getsize(temp_path)>250*1024*1024: raise ValueError("حجم الملف يتجاوز 250MB")
        _verify_media_file(temp_path,ext)
        with open(sidecar,encoding="utf-8") as stream: meta=json.load(stream)
        os.replace(temp_path,path)
        meta["original_name"]=secure_filename(file.filename) or meta.get("original_name",filename)
        meta["size"]=os.path.getsize(path)
        meta["mime"]=mimetypes.guess_type(meta["original_name"])[0] or meta.get("mime","application/octet-stream")
        if request.form.get("license"): meta["license"]=str(request.form["license"])[:300]
        with open(sidecar,"w",encoding="utf-8") as stream: json.dump(meta,stream,ensure_ascii=False)
        return jsonify(meta)
    except Exception as exc:
        if os.path.exists(temp_path): os.remove(temp_path)
        return _json_error("فشل استبدال الوسيط: "+str(exc))

@app.post("/api/media")
def upload_media():
    file=request.files.get("file")
    if not file or not file.filename: return _json_error("اختر ملفًا")
    filename=secure_filename(file.filename)
    if not filename or "." not in filename: return _json_error("اسم الملف غير صالح")
    ext=filename.rsplit(".",1)[1].lower()
    if ext not in ALLOWED: return _json_error("نوع الملف غير مسموح")
    if not _valid_upload_signature(file.stream,ext):
        return _json_error("محتوى الملف لا يطابق امتداده")
    media_id=uuid.uuid4().hex
    saved=f"{media_id}.{ext}"
    path=os.path.join(UPLOADS,saved)
    file.save(path)
    if os.path.getsize(path)>250*1024*1024:
        os.remove(path); return _json_error("حجم الملف يتجاوز 250MB")
    try:
        _verify_media_file(path,ext)
    except Exception:
        logger.exception("media upload validation failed extension=%s",ext)
        if os.path.exists(path): os.remove(path)
        return _json_error("تعذر التحقق من سلامة ملف الوسائط")
    meta={"filename":saved,"original_name":filename,"license":str(request.form.get("license","غير محدد"))[:300],"mime":mimetypes.guess_type(filename)[0] or "application/octet-stream","size":os.path.getsize(path)}
    with open(path+".json","w",encoding="utf-8") as f: json.dump(meta,f,ensure_ascii=False)
    return jsonify(meta),201

@app.get("/media/<filename>")
def media_file(filename):
    if filename!=secure_filename(filename): return _json_error("مسار غير صالح",400)
    return send_from_directory(UPLOADS,filename,as_attachment=False)

@app.get("/download/<job_id>/<filename>")
def download(job_id,filename):
    if filename not in DOWNLOADS or not job_id.isalnum(): return _json_error("طلب تنزيل غير صالح",400)
    j=store.get_job(job_id)
    if not j or j["status"]!="done": return _json_error("الملف غير متاح",404)
    folder=os.path.realpath(os.path.join(OUT,job_id))
    if os.path.commonpath([folder,os.path.realpath(OUT)])!=os.path.realpath(OUT): return _json_error("مسار غير صالح",400)
    return send_from_directory(folder,filename,as_attachment=True)

@app.errorhandler(413)
def too_large(_): return _json_error("حجم الرفع يتجاوز 250MB",413)

if __name__=="__main__":
    app.run(host="127.0.0.1",port=int(os.environ.get("PORT",8080)),debug=False)
