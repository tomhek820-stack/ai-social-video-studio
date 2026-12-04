"""Deterministic Arabic content planning; intentionally not an LLM."""
import re

STYLE_COPY={
 "documentary":{
  "opening":"سنقترب اليوم من موضوع {topic}، ونفكك عناصره بهدوء.",
  "context":"لفهم الصورة، نبدأ بالسياق والخلفية التي تشرح الفكرة.",
  "detail":"تظهر التفاصيل كيف ترتبط الأجزاء الصغيرة بالصورة الأكبر.",
  "insight":"النقطة الأهم هي قراءة العلاقة بين السبب والنتيجة.",
  "ending":"بهذه النظرة تتضح الصورة، ويبقى السؤال: ما الذي يمكن أن نتعلمه؟"},
 "story":{
  "opening":"تبدأ حكايتنا مع {topic} بسؤال يفتح باب الفضول.",
  "context":"في البداية تبدو الأمور بسيطة، لكن خيطًا صغيرًا يغير المشهد.",
  "detail":"مع تقدم الحكاية، تتكشف تفاصيل تمنح الأحداث معنى أعمق.",
  "insight":"هنا تتغير زاوية النظر، ونفهم لماذا كانت هذه اللحظة مهمة.",
  "ending":"وهكذا تصل الحكاية إلى فكرتها، وتترك لنا مساحة للتأمل."},
 "education":{
  "opening":"هل تريد فهم {topic} بطريقة واضحة؟ لنقسم الفكرة إلى خطوات.",
  "context":"أولًا، نحدد المفهوم الأساسي ونشرح الكلمات التي يقوم عليها.",
  "detail":"ثانيًا، نربط المفهوم بمثال مبسط يسهل تذكره.",
  "insight":"ثالثًا، نراجع الفكرة ونوضح كيف نستخدمها عمليًا.",
  "ending":"الآن أصبحت لديك خريطة أولية؛ أعد تطبيق الخطوات لترسخ المعلومة."},
 "advertising":{
  "opening":"إذا كان {topic} يهمك، فابدأ بالنظر إلى احتياجك الحقيقي.",
  "context":"التجربة الجيدة تبدأ بفهم المشكلة قبل اختيار الحل.",
  "detail":"ركز على الفائدة العملية، وسهولة الاستخدام، وما يناسبك فعلًا.",
  "insight":"قارن الخيارات بهدوء، ولا تعتمد على الوعود وحدها.",
  "ending":"اختر ما يلائم احتياجك، واجعل قرارك مبنيًا على معلومات واضحة."},
 "news":{
  "opening":"في هذا الشرح نضع {topic} في سياقه ونفصل بين المعلومة والرأي.",
  "context":"لفهم الموضوع، نحتاج إلى تحديد الأطراف والمصطلحات الأساسية.",
  "detail":"بعد ذلك نراجع ما هو معلوم وما يحتاج إلى تحقق إضافي.",
  "insight":"من المهم عدم تحويل التوقعات أو الادعاءات إلى حقائق مؤكدة.",
  "ending":"هذه خلاصة تمهيدية؛ تحقق من المصادر الأصلية قبل تداول التفاصيل."},
 "facts":{
  "opening":"هناك جوانب لافتة في {topic} تستحق أن نتوقف عندها.",
  "context":"المعلومة الأولى تساعدنا على بناء أساس لفهم الموضوع.",
  "detail":"ومن زاوية أخرى، تظهر تفاصيل تكمل الصورة ولا ينبغي تجاهلها.",
  "insight":"اربط كل معلومة بسياقها، وانتبه إلى حدود ما تثبته.",
  "ending":"احتفظ بما تعلمته، وتحقق من التفاصيل قبل إعادة نشرها."},
 "motivation":{
  "opening":"قد يبدو {topic} تحديًا كبيرًا، لكن البداية تصنع فرقًا.",
  "context":"قسم الهدف إلى خطوات صغيرة يمكن تنفيذها بوضوح.",
  "detail":"التقدم لا يحتاج إلى الكمال؛ يحتاج إلى استمرار ومراجعة.",
  "insight":"تعلم من النتيجة، وعدل طريقتك بدل أن تتوقف.",
  "ending":"ابدأ بخطوة واقعية اليوم، ثم ابنِ عليها غدًا."}
}

ROLES=["opening","context","detail","insight","ending"]
VISUALS=[
 "لقطة افتتاحية بخلفية متدرجة وعنوان كبير يبرز الموضوع",
 "بطاقات معلومات متتابعة مع خطوط ربط وأيقونات هندسية",
 "رسم توضيحي مركزي مع عناصر جانبية تتحرك ببطء",
 "مقارنة بصرية بين فكرتين مع إبراز النقطة الرئيسية",
 "شاشة ختامية هادئة تلخص الرسالة وتعرض دعوة للتفاعل"
]

def make_project(topic,duration=60,style="documentary",brief="",research_notes="",references=None):
    if not isinstance(topic,str) or not topic.strip():
        raise ValueError("موضوع الفيديو مطلوب")
    duration=max(15,min(int(duration),180))
    style=style if style in STYLE_COPY else "documentary"
    title=re.sub(r"\s+"," ",topic).strip()[:100]
    copy=STYLE_COPY[style]
    hook=copy["opening"].format(topic=title)
    count=max(5,min(10,round(duration/8)))
    base,extra=divmod(duration,count)
    scenes=[]
    for i in range(count):
        role=ROLES[round(i*(len(ROLES)-1)/(count-1))]
        narration=copy[role].format(topic=title)
        caption=(title if i==0 else {
            "context":"السياق","detail":"تفاصيل مهمة","insight":"الفكرة الأساسية","ending":"الخلاصة"
        }[role])
        scenes.append({
            "number":i+1,"role":role,"duration":base+(1 if i<extra else 0),
            "narration":narration,"visual":VISUALS[i%len(VISUALS)]+" — "+title,
            "caption":caption,"lower_third":{"opening":"مقدمة","context":"السياق","detail":"التفاصيل","insight":"الفكرة","ending":"الخلاصة"}[role],
            "title_animation":"slide_up" if i==0 else "fade","style":style,
            "camera_movement":["slow_zoom","pan_left","slow_zoom","pan_right","static"][i%5],
            "transition":"cut",
            "subtitle":narration,
            "background_audio":{"enabled":False,"volume":0.15}
        })
    hashtags=["#"+tag for tag in ["صناعة_المحتوى","فيديو_عربي",""+re.sub(r"\s+","_",title)[:24]]]
    description=f"شرح عربي تمهيدي حول {title}. أُنشئ النص بقوالب محلية قابلة للتحرير، وليس عبر نموذج ذكاء اصطناعي متصل."
    refs=[str(item).strip()[:500] for item in (references or []) if str(item).strip()][:30]
    return {
        "title":title,"topic":title,"brief":str(brief)[:2000],
        "research_notes":str(research_notes)[:8000],"references":refs,
        "duration":duration,"style":style,"language":"ar",
        "generation_method":"deterministic_local_templates","hook":hook,
        "script":"\n\n".join(scene["narration"] for scene in scenes),
        "description":description,"hashtags":hashtags,
        "scenes":scenes
    }
