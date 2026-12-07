import re, glob, os, yaml, markdown, html, datetime, shutil, json

ROOT = os.path.dirname(os.path.abspath(__file__))
POSTS = f"{ROOT}/posts"
OUT = f"{ROOT}/site"
SITE_URL = "https://amitforhealth.in"

SECTIONS = [
    ("asthma", "Asthma in India", "Why a controllable disease kills so many Indians, and where the gap opens.",
     ["the-breath-india-keeps-losing", "the-inhaler-nobody-picks-up", "the-long-wait-to-say-asthma",
      "gasping-for-relief", "the-united-airway", "the-right-to-inhalation", "every-breath-matters"]),
    ("medicines", "Medicines we misuse", "Relievers sold as treatment, tablets sold as controllers, and the inhaler left on the shelf.",
     ["the-wrong-best-seller", "montelukast-friend-or-enemy", "nebuliser-in-every-home",
      "zoya-deserves-ice-cream", "expensive-air"]),
    ("business", "The business of respiratory care", "What twenty-six years inside Indian pharma taught me about why this market keeps failing patients.",
     ["deep-pockets-shallow-breaths", "the-sales-model-nobody-changed", "the-ethics-of-influence",
      "navigating-uncertainty-1", "navigating-uncertainty-2", "navigating-uncertainty-3"]),
    ("doctors", "Healthcare providers: field issues", "What doctors and other healthcare providers (HCPs) face on the ground, starting with a three-part series on violence against India's doctors.",
     ["the-wages-of-fear", "the-poster-will-not-save-you", "the-man-who-beat-his-own-hospital"]),
    ("trials", "Reading the trials", "The big respiratory trials, recalculated: absolute numbers, NNTs, and how fragile the headline claims really are.",
     ["impact-recalculated", "fulfil-recalculated"]),
    ("books", "Book notes", "A monthly letter: one book, read for people who build, sell and measure in Indian healthcare.",
     ["how-will-you-measure-your-work"]),
    ("copd", "COPD", "The lung disease India keeps explaining away: why it is diagnosed late, and what early diagnosis can change.",
     ["the-breathlessness-we-explain-away", "the-prescription-patients-can-read"]),
]
START_HERE = "every-breath-is-a-right"
DEEP_BREATHS = ["the-breath-india-keeps-losing", "the-right-to-inhalation", "the-wrong-best-seller",
                "impact-recalculated", "the-prescription-patients-can-read", "navigating-uncertainty-3"]
AUDIO = {  # slug: (mp3 file at site root, length m:ss, voice note)
    "every-breath-is-a-right": ("afh-audio-every-breath-is-a-right-v3.mp3", "6:10", "AI voice"),
    "the-breath-india-keeps-losing": ("afh-audio-the-breath-india-keeps-losing.mp3", "12:38", "AI voice"),
    "the-right-to-inhalation": ("afh-audio-the-right-to-inhalation.mp3", "8:33", "AI voice"),
    "the-wrong-best-seller": ("afh-audio-the-wrong-best-seller.mp3", "11:44", "AI voice"),
    "zoya-deserves-ice-cream": ("afh-audio-zoya-deserves-ice-cream.mp3", "8:40", "AI voice"),
    "the-prescription-patients-can-read": ("afh-audio-the-prescription-patients-can-read.mp3", "11:42", "AI voice"),
    "how-will-you-measure-your-work": ("afh-audio-how-will-you-measure-your-work.mp3", "7:53", "AI voice"),
    "navigating-uncertainty-1": ("afh-audio-navigating-uncertainty-1.mp3", "11:44", "AI voice"),
    "navigating-uncertainty-2": ("afh-audio-navigating-uncertainty-2.mp3", "15:09", "AI voice"),
    "navigating-uncertainty-3": ("afh-audio-navigating-uncertainty-3.mp3", "16:08", "AI voice"),
    "the-breathlessness-we-explain-away": ("afh-audio-the-breathlessness-we-explain-away.mp3", "15:21", "AI voice"),
    "the-inhaler-nobody-picks-up": ("afh-audio-the-inhaler-nobody-picks-up.mp3", "12:16", "AI voice"),
    "the-long-wait-to-say-asthma": ("afh-audio-the-long-wait-to-say-asthma.mp3", "12:32", "AI voice"),
    "gasping-for-relief": ("afh-audio-gasping-for-relief.mp3", "7:03", "AI voice"),
    "the-united-airway": ("afh-audio-the-united-airway.mp3", "7:25", "AI voice"),
    "every-breath-matters": ("afh-audio-every-breath-matters.mp3", "5:44", "AI voice"),
    "montelukast-friend-or-enemy": ("afh-audio-montelukast-friend-or-enemy.mp3", "6:12", "AI voice"),
    "nebuliser-in-every-home": ("afh-audio-nebuliser-in-every-home.mp3", "6:57", "AI voice"),
    "expensive-air": ("afh-audio-expensive-air.mp3", "4:28", "AI voice"),
    "deep-pockets-shallow-breaths": ("afh-audio-deep-pockets-shallow-breaths.mp3", "5:24", "AI voice"),
    "the-sales-model-nobody-changed": ("afh-audio-the-sales-model-nobody-changed.mp3", "2:39", "AI voice"),
    "the-wages-of-fear": ("afh-audio-the-wages-of-fear.mp3", "13:17", "AI voice"),
    "the-poster-will-not-save-you": ("afh-audio-the-poster-will-not-save-you.mp3", "5:12", "AI voice"),
    "the-man-who-beat-his-own-hospital": ("afh-audio-the-man-who-beat-his-own-hospital.mp3", "8:45", "AI voice"),
    "the-ethics-of-influence": ("afh-audio-the-ethics-of-influence.mp3", "7:24", "AI voice"),
}
# order of the Listen page
LISTEN_ORDER = ["every-breath-is-a-right", "the-breath-india-keeps-losing", "the-right-to-inhalation",
                "every-breath-matters", "expensive-air", "the-inhaler-nobody-picks-up", "the-long-wait-to-say-asthma",
                "zoya-deserves-ice-cream", "the-breathlessness-we-explain-away", "gasping-for-relief", "the-united-airway",
                "nebuliser-in-every-home", "montelukast-friend-or-enemy", "the-wrong-best-seller",
                "the-prescription-patients-can-read", "deep-pockets-shallow-breaths", "the-sales-model-nobody-changed",
                "the-ethics-of-influence", "the-wages-of-fear", "the-poster-will-not-save-you",
                "the-man-who-beat-his-own-hospital", "how-will-you-measure-your-work",
                "navigating-uncertainty-1", "navigating-uncertainty-2", "navigating-uncertainty-3"]
OG = {"navigating-uncertainty-1": "og-navigating-uncertainty.png", "navigating-uncertainty-2": "og-navigating-uncertainty.png",
      "navigating-uncertainty-3": "og-navigating-uncertainty.png"}
COL = {}
_i = 0
_FIXED = {"navigating-uncertainty-1": 0, "navigating-uncertainty-2": 1, "navigating-uncertainty-3": 2,
          "the-prescription-patients-can-read": 2, START_HERE: 0}
for _sec in SECTIONS:
    for _s in _sec[3]:
        if _s in _FIXED: continue
        COL[_s] = _i % 5; _i += 1
COL.update(_FIXED)
LINKEDIN = "https://www.linkedin.com/in/amitforhealth"
BUTTONDOWN = "amitforhealth"


def subscribe_box(idsuffix=""):
    return f'''<section class="subscribe col3" id="subscribe{idsuffix}">
<h2>Get the monthly email</h2>
<p>One email a month with new essays and field reports from Indian healthcare. No spam; unsubscribe any time.</p>
<form action="https://buttondown.com/api/emails/embed-subscribe/{BUTTONDOWN}" method="post" class="sub-form">
<label for="bd-email{idsuffix}" class="sr">Email address</label>
<input type="email" name="email" id="bd-email{idsuffix}" placeholder="you@example.com" required autocomplete="email">
<input type="hidden" value="1" name="embed">
<button type="submit">Subscribe</button>
</form>
<p class="sub-note">Prefer a feed reader? <a href="/feed.xml">RSS</a></p>
</section>'''

BAYU = "https://bayuhealthcare.in"


def load():
    posts = {}
    for f in glob.glob(f"{POSTS}/*.md"):
        raw = open(f).read()
        _, fm, body = raw.split("---", 2)
        meta = yaml.safe_load(fm)
        meta["body_md"] = body.strip()
        meta["words"] = len(re.findall(r"\w+", body))
        meta["minutes"] = max(1, round(meta["words"] / 230))
        d = meta["date"]
        if isinstance(d, str):
            d = datetime.date.fromisoformat(d)
        meta["date"] = d
        meta["date_label"] = d.strftime("%B %Y")
        posts[meta["slug"]] = meta
    return posts


def render_body(md_text, link):
    # split off sources section
    m = re.search(r"(?m)^## (Sources?\b.*)$", md_text)
    main, sources = (md_text[: m.start()], md_text[m.start():]) if m else (md_text, "")
    # internal links: (slug) -> link(slug)
    def fix(t):
        return re.sub(r"\]\(([a-z0-9-]+)\)", lambda mm: f"]({link(mm.group(1))})", t)
    ext = ["tables", "sane_lists", "smarty"]
    h = markdown.markdown(fix(main), extensions=ext)
    h = re.sub(r"<a href=\"http", "<a rel=\"noopener\" href=\"http", h)
    if sources:
        s = markdown.markdown(fix(sources), extensions=ext)
        s = re.sub(r"<a href=\"http", "<a rel=\"noopener\" href=\"http", s)
        h += f'<aside class="sources">{s}</aside>'
    h = re.sub(r"<table>", '<div class="table-wrap"><table>', h).replace("</table>", "</table></div>")
    # strip the dateline bold for Gasping
    return h


def esc(s):
    return html.escape(str(s), quote=True)


CSS = open(f"{ROOT}/assets/style.css").read()
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Merriweather:wght@400;700&family=Lora:ital,wght@0,400;0,600;1,400&family=Lato:wght@400;700&display=swap">'


def index_html(posts, link):
    sh = posts[START_HERE]
    parts = []
    parts.append(f'''<header class="top"><a class="brand" href="/" aria-label="AmitForHealth home">{LOGO}</a><span><a href="{link('listen')}">listen</a> · <a href="#subscribe">subscribe</a> · <a href="{link('feed')}">rss</a> · <a href="{LINKEDIN}" rel="noopener">linkedin</a></span></header>
<section class="hero">
<h1>Every breath is a right.</h1>
<p><em>Essays on respiratory care, and on building, selling and measuring in Indian pharma, by Amit Kumar.</em></p>
<p>Personal site and notebook of <a href="{link('#about')}">Amit Kumar</a>. Twenty-six years in Indian respiratory medicine, ten of them at Cipla and sixteen building <a href="{BAYU}" rel="noopener">Bayu Healthcare</a>.</p>
<p>Currently writing about why India loses so many people to diseases we already know how to control, and building the <strong>Right to Inhalation</strong> (<em>Saans Ka Adhikaar</em>, &ldquo;the right to breathe&rdquo;).</p>
</section>
<section class="start">
<h2>Start here</h2>
<a class="feature col{COL[START_HERE]}" href="{link(sh['slug'])}"><span class="feature-title">{esc(sh['title'])}</span><span class="feature-dek">{esc(sh['dek'])}</span></a>
</section>
<section class="essays"><h2>Essays</h2>''')
    deep = "".join(f'<li class="col{i % 5}"><a href="{link(s)}">{esc(posts[s]["title"])}</a></li>' for i, s in enumerate(DEEP_BREATHS))
    parts.append(f'<div class="group" id="deep-breaths"><h3>Deep breaths</h3><p class="blurb">My favourites: the essays I would hand you first.</p><ul>{deep}</ul></div>')
    for key, name, blurb, slugs in SECTIONS:
        items = "".join(
            f'<li class="col{COL[s]}"><a href="{link(s)}">{esc(posts[s]["title"])}</a></li>' for s in slugs)
        parts.append(f'<div class="group" id="{key}"><h3>{esc(name)}</h3><p class="blurb">{esc(blurb)}</p><ul>{items}</ul></div>')
    total = sum(len(s[3]) for s in SECTIONS)
    parts.append(f'<p class="count">{total} essays, written for doctors, pharma leaders, policymakers and anyone who has watched a family member struggle to breathe.</p></section>')
    parts.append(subscribe_box())
    parts.append(f'''<section class="about col1" id="about">
<h2>About</h2>
<p>I'm Amit Kumar, a <strong>Right to Inhalation</strong> activist, building Bayu Healthcare, a respiratory-focused pharmaceutical company based in Mumbai and Lucknow, working across Uttar Pradesh, Bihar, Jharkhand and Madhya Pradesh, and aspiring to be a pan-India company, so that the benefit of the Right to Inhalation reaches every asthma and COPD patient still waiting for guideline-recommended dry powder inhalers (DPIs) at the most economical price. Beyond the Hindi belt, we plan to reach patients with the help of strategic partners and associates, and by working directly with doctors and hospitals. We are building Bayu on the Small Giants concept, from Bo Burlingham's book of that name: a company that chooses to be great rather than merely big. Before Bayu I spent a formative decade at Cipla, helping build its respiratory division.</p>
<p>None of this would have been possible without <strong>Upendra Pratap Singh</strong>, my fellow core member at Bayu, my friend, and my conscience keeper. For the last fifteen years we have worked side by side, and he is the one who keeps me honest when an easier answer is tempting. Whatever I have done or achieved professionally, I have done with him beside me. Many of the ideas in these essays come from Upendra and from Vishal Mehrotra, my other colleague in Bayu's core team.</p>
<p>This site is about a question I can't stop asking. In a country where tens of millions of people live with asthma, COPD and allergic airway disease, why is inhalation therapy still treated as a last resort instead of a first-line right? <strong>The Right to Inhalation</strong> is my attempt at an answer, built in conversation with chest physicians, paediatricians, ENT specialists and the field teams who meet patients every day.</p>
<p>I write about the parts of this business I have spent a career inside, including the parts the industry would prefer stayed in the drawer. I name dysfunctions, not individuals, and I lean on evidence wherever it exists. If you think I'm wrong, or you have a field story I can't see from where I stand, <a href="{LINKEDIN}" rel="noopener">write to me on LinkedIn</a>.</p>
<p class="small">MBA, DAVV P.I.M.R. Indore · Executive education, IIM Ahmedabad</p>
</section>
<footer class="foot">© {datetime.date.today().year} Amit Kumar · AmitForHealth · <a href="{link('feed')}">rss</a><br>Personal views, not those of Bayu Healthcare. Nothing on this site is medical advice; please talk to your doctor.</footer>''')
    return "\n".join(parts)


PLAY_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>'
PAUSE_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 5h4v14H6zm8 0h4v14h-4z"/></svg>'
LISTEN_CSS = """<style>
.listen{display:flex; align-items:center; gap:.9rem; margin:1.25rem 0 0; padding:.8rem 1rem; background:var(--tint); border-left:5px solid var(--c); font-family:var(--sans)}
.listen-btn{flex:none; width:52px; height:52px; border-radius:50%; border:0; background:var(--c); color:#fff; cursor:pointer; display:grid; place-items:center}
.listen-btn svg{width:22px; height:22px; fill:currentColor}
.listen-btn:focus-visible{outline:2px solid var(--ink); outline-offset:3px}
.listen-main{flex:1; min-width:0}
.listen-title{font-size:.95rem; font-weight:700; color:var(--ink)}
.listen-note{font-size:.78rem; color:var(--muted)}
.listen-bar{display:flex; align-items:center; gap:.5rem; margin-top:.35rem}
.listen-bar input[type=range]{flex:1; min-width:0; accent-color:var(--c)}
.listen-time{font-size:.78rem; color:var(--muted); font-variant-numeric:tabular-nums; white-space:nowrap}
.listen-speed{display:flex; gap:.3rem; margin-top:.35rem}
.listen-speed button{font:inherit; font-size:.75rem; padding:.15rem .55rem; border:1px solid var(--rule); border-radius:999px; background:transparent; color:var(--muted); cursor:pointer}
.listen-speed button[aria-pressed="true"]{border-color:var(--c); color:var(--ink); font-weight:700}
.listen{margin-bottom:1.5rem}
</style>"""
LISTEN_JS = """<script>
(function(){
  var boxes=[].slice.call(document.querySelectorAll('.listen')); if(!boxes.length) return;
  function fmt(x){x=Math.max(0,Math.floor(x||0));return Math.floor(x/60)+':'+('0'+x%60).slice(-2)}
  boxes.forEach(function(box,idx){
    var a=box.querySelector('audio'), btn=box.querySelector('.listen-btn'), bar=box.querySelector('input'), t=box.querySelector('.listen-time');
    var key='afh-pos-'+box.dataset.slug, play=btn.innerHTML, pause=box.dataset.pause;
    function show(){var d=a.duration||0;t.textContent=fmt(a.currentTime)+' / '+(d?fmt(d):box.dataset.len);if(d)bar.value=a.currentTime/d*1000}
    box.start=function(){
      if(a.readyState===0){try{var p=parseFloat(localStorage.getItem(key));if(p>5)a.addEventListener('loadedmetadata',function(){if(p<a.duration-10)a.currentTime=p},{once:true})}catch(e){}}
      a.play();
    };
    btn.addEventListener('click',function(){ if(a.paused) box.start(); else a.pause(); });
    a.addEventListener('play',function(){btn.innerHTML=pause;btn.setAttribute('aria-label','Pause');
      boxes.forEach(function(o){if(o!==box){var oa=o.querySelector('audio');if(!oa.paused)oa.pause()}});
      if('mediaSession' in navigator){navigator.mediaSession.metadata=new MediaMetadata({title:box.dataset.title,artist:'Amit Kumar',album:'AmitForHealth',artwork:[{src:'/icon-512.png',sizes:'512x512',type:'image/png'}]})}});
    a.addEventListener('pause',function(){btn.innerHTML=play;btn.setAttribute('aria-label','Play')});
    a.addEventListener('timeupdate',function(){show();try{localStorage.setItem(key,a.currentTime)}catch(e){}});
    a.addEventListener('loadedmetadata',show);
    a.addEventListener('ended',function(){try{localStorage.removeItem(key)}catch(e){}
      if(document.body.dataset.autonext&&boxes[idx+1]){boxes[idx+1].scrollIntoView({behavior:'smooth',block:'center'});boxes[idx+1].start()}});
    bar.addEventListener('input',function(){if(a.duration)a.currentTime=bar.value/1000*a.duration});
    box.querySelectorAll('.listen-speed button').forEach(function(b){b.addEventListener('click',function(){
      a.playbackRate=parseFloat(b.dataset.rate);box.querySelectorAll('.listen-speed button').forEach(function(x){x.setAttribute('aria-pressed',x===b)})})});
  });
  var all=document.querySelector('.listen-all'); if(all) all.addEventListener('click',function(){boxes[0].start()});
})();
</script>"""


def listen_html(slug, title, label="Listen to this essay", assets=True, col=None):
    if slug not in AUDIO:
        return ""
    f, length, note = AUDIO[slug]
    mins = round(int(length.split(":")[0]) + int(length.split(":")[1]) / 60)
    return f'''\n<div class="listen{' col' + str(col) if col is not None else ''}" data-slug="{slug}" data-title="{esc(title)}" data-len="{length}" data-pause='{PAUSE_SVG}'>
<button class="listen-btn" type="button" aria-label="Play">{PLAY_SVG}</button>
<div class="listen-main"><div class="listen-title">{label} · {mins} min</div><div class="listen-note">{note}</div>
<div class="listen-bar"><input type="range" min="0" max="1000" value="0" aria-label="Position"><span class="listen-time">0:00 / {length}</span></div>
<div class="listen-speed"><button type="button" data-rate="0.85" aria-pressed="false">Slow</button><button type="button" data-rate="1" aria-pressed="true">Normal</button><button type="button" data-rate="1.25" aria-pressed="false">Fast</button></div></div>
<audio preload="none" src="/{f}"></audio>
</div>{LISTEN_CSS + LISTEN_JS if assets else ""}'''


def listen_page_html(posts, link):
    slugs = [s for s in LISTEN_ORDER if s in AUDIO] + [s for s in AUDIO if s not in LISTEN_ORDER]
    total = sum(int(AUDIO[s][1].split(":")[0]) * 60 + int(AUDIO[s][1].split(":")[1]) for s in slugs)
    items = "".join(f'''<section class="listen-item"><h2><a href="{link(s)}">{esc(posts[s]['title'])}</a></h2><p class="dek">{esc(posts[s]['dek'])}</p>{listen_html(s, posts[s]['title'], "Listen", False, COL.get(s, 0))}</section>''' for s in slugs)
    return f'''<header class="top"><a class="brand" href="/" aria-label="AmitForHealth home">{LOGO}</a><span><a href="{link('')}">all essays</a> · <a href="/#subscribe">subscribe</a></span></header>
<article class="post col3"><p class="kicker">Listen</p><h1>Essays to listen to</h1>
<p class="dek">For the drive between clinics, the walk home, or whenever reading is harder than listening. {len(slugs)} essays, about {round(total / 3600, 1)} hours in all.</p>
<p class="meta">Read by an AI voice (Viraj, ElevenLabs). The written essay, with its sources, is always one tap away.</p>
<p><button class="listen-all" type="button">▶ Play all, in order</button></p>
<div class="listen-list">{items}</div>{LISTEN_CSS}<style>.listen-item{{border-top:1px solid var(--rule);padding-top:1rem;margin-top:1.25rem}}.listen-item h2{{font-family:var(--display);font-weight:400;font-size:1.3rem;margin:0 0 .3rem}}.listen-item .dek{{font-size:1rem;margin:.2rem 0 .3rem}}.listen-item .listen{{margin-bottom:.5rem}}.listen-all{{font-family:var(--sans);font-size:1rem;font-weight:700;padding:.6rem 1.1rem;border-radius:999px;border:0;background:var(--c3);color:#fff;cursor:pointer}}</style>{LISTEN_JS}</article>'''


def post_html(posts, slug, link, order):
    p = posts[slug]
    sec = next((s for s in SECTIONS if slug in s[3]), ("", "Start here", "", [slug]))
    i = sec[3].index(slug)
    nxt = sec[3][i + 1] if i + 1 < len(sec[3]) else None
    prv = sec[3][i - 1] if i > 0 else None
    nav = ""
    if prv or nxt:
        nav = '<nav class="pn">'
        nav += f'<a class="prev" href="{link(prv)}"><span>Previous</span>{esc(posts[prv]["title"])}</a>' if prv else "<span></span>"
        nav += f'<a class="next" href="{link(nxt)}"><span>Next in {esc(sec[1])}</span>{esc(posts[nxt]["title"])}</a>' if nxt else "<span></span>"
        nav += "</nav>"
    return f'''<header class="top"><a class="brand" href="/" aria-label="AmitForHealth home">{LOGO}</a><span><a href="{link('')}">all essays</a> · <a href="#subscribe">subscribe</a></span></header>
<article class="post col{COL[slug]}">
<p class="kicker"><a href="{link('#' + sec[0]) if sec[0] else link('')}">{esc(sec[1])}</a></p>
<h1>{esc(p['title'])}</h1>
<p class="dek">{esc(p['dek'])}</p>
<p class="meta">{p['date_label']} · {p['minutes']} min read</p>{listen_html(slug, p['title'])}
<div class="body">{render_body(p['body_md'], link)}</div>
</article>
<section class="signoff"><p><strong>Amit Kumar</strong> is a Right to Inhalation activist, building Bayu Healthcare, a respiratory-focused pharmaceutical company based in Mumbai and Lucknow. He has spent twenty-six years in Indian respiratory medicine. Disagree, or have a field story to share? <a href="{LINKEDIN}" rel="noopener">Write to me on LinkedIn</a>.</p></section>
{subscribe_box()}
{nav}
<footer class="foot"><a href="{link('')}">All essays</a> · © {datetime.date.today().year} Amit Kumar<br>Personal views, not those of Bayu Healthcare. Nothing on this site is medical advice; please talk to your doctor.</footer>'''


FAVICON = "data:image/svg+xml," + "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect x='3' y='4' width='5' height='24' fill='%23112f41'/%3E%3Crect x='10' y='8' width='5' height='20' fill='%23b58427'/%3E%3Crect x='17' y='12' width='5' height='16' fill='%2347ab6c'/%3E%3Crect x='24' y='6' width='5' height='22' fill='%23ed553b'/%3E%3C/svg%3E"


import hashlib
CSS_VER = hashlib.md5(CSS.encode()).hexdigest()[:8]
LOGO = open(os.path.join(ROOT, "assets", "brand", "logo-wordmark.svg")).read().replace("<svg ", '<svg class="logo" role="img" ', 1)
FEED_XSL = open(os.path.join(ROOT, "assets", "feed.xsl")).read()


def build_static(posts):
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(f"{OUT}/essays")
    open(f"{OUT}/style.css", "w").write(CSS)
    for fn in os.listdir(f"{ROOT}/assets/img"):
        shutil.copy(f"{ROOT}/assets/img/{fn}", f"{OUT}/{fn}")
    for fn in os.listdir(f"{ROOT}/assets/audio"):
        shutil.copy(f"{ROOT}/assets/audio/{fn}", f"{OUT}/{fn}")
    for fn in os.listdir(f"{ROOT}/assets/brand"):
        shutil.copy(f"{ROOT}/assets/brand/{fn}", f"{OUT}/{fn}")
    open(f"{OUT}/site.webmanifest", "w").write('{"name":"AmitForHealth","short_name":"AmitForHealth","icons":[{"src":"/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"/icon-512.png","sizes":"512x512","type":"image/png"}],"theme_color":"#ffffff","background_color":"#ffffff","display":"browser"}')

    def link(target):
        if target == "":
            return "/"
        if target == "feed":
            return "/feed.xml"
        if target.startswith("#"):
            return "/" + target
        return f"/essays/{target}"

    def page(title, desc, body, path, kind="website", img="og-og-default.png"):
        url = SITE_URL + path
        return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
<link rel="alternate" type="application/rss+xml" title="AmitForHealth" href="/feed.xml">
<meta property="og:type" content="{kind}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}"><meta property="og:site_name" content="AmitForHealth"><meta property="og:image" content="{SITE_URL}/{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{SITE_URL}/{img}">
<meta name="author" content="Amit Kumar">
{FONTS}<link rel="stylesheet" href="/style.css?v={CSS_VER}"></head>
<body><main class="wrap">{body}</main></body></html>'''

    open(f"{OUT}/index.html", "w").write(page("Amit Kumar · AmitForHealth",
        "Personal site and notebook of Amit Kumar: essays on respiratory care, pharma sales, marketing and analytics in India.",
        index_html(posts, link), "/"))
    for s, p in posts.items():
        open(f"{OUT}/essays/{s}.html", "w").write(page(f"{p['title']} · Amit Kumar", p["dek"], post_html(posts, s, link, None), f"/essays/{s}", "article", OG.get(s, f"og-{s}.png")))
    open(f"{OUT}/essays/listen.html", "w").write(page("Listen · AmitForHealth", "Listen to Amit Kumar's essays on respiratory care and Indian pharma, read aloud.", listen_page_html(posts, link), "/essays/listen").replace("<body>", '<body data-autonext="1">'))
    open(f"{OUT}/404.html", "w").write(page("Page not found · AmitForHealth", "Page not found",
        f'<header class="top"><a href="/">← Amit Kumar</a></header><article class="post col4"><h1>This page took a deep breath and vanished.</h1><p class="dek">The link may be old or mistyped.</p><p><a href="/">Go to all essays</a></p></article>', "/404"))
    # RSS
    items = sorted(posts.values(), key=lambda p: p["date"], reverse=True)
    def rfc(d): return datetime.datetime(d.year, d.month, d.day, 9, 0).strftime("%a, %d %b %Y %H:%M:%S +0530")
    rss = "".join(f"<item><title>{esc(p['title'])}</title><link>{SITE_URL}/essays/{p['slug']}</link><guid>{SITE_URL}/essays/{p['slug']}</guid><pubDate>{rfc(p['date'])}</pubDate><description>{esc(p['dek'])}</description></item>" for p in items)
    open(f"{OUT}/feed.xsl", "w").write(FEED_XSL)
    open(f"{OUT}/feed.xml", "w").write(f'<?xml version="1.0" encoding="UTF-8"?><?xml-stylesheet type="text/xsl" href="/feed.xsl"?><rss version="2.0"><channel><title>AmitForHealth</title><link>{SITE_URL}/</link><description>Essays by Amit Kumar on respiratory care and the business of Indian pharma.</description><language>en-in</language>{rss}</channel></rss>')
    urls = [SITE_URL + "/"] + [f"{SITE_URL}/essays/{s}" for s in posts] + [f"{SITE_URL}/essays/listen"]
    open(f"{OUT}/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{u}</loc></url>" for u in urls) + "</urlset>")
    open(f"{OUT}/robots.txt", "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")


def build_artifact(posts):
    def link(target):
        if target == "":
            return "#home"
        if target == "feed":
            return "#home"
        if target.startswith("#"):
            return target if target != "#about" else "#about"
        return f"#{target}"
    views = [f'<div class="view" data-view="home">{index_html(posts, link)}</div>']
    for s in posts:
        views.append(f'<div class="view" data-view="{s}" hidden>{post_html(posts, s, link, None)}</div>')
    sections = [s[0] for s in SECTIONS] + ["about"]
    js = """
const views=[...document.querySelectorAll('.view')];
const anchors=%s;
function route(){
  let h=(location.hash||'#home').slice(1);
  let target=h, anchor=null;
  if(anchors.includes(h)){target='home';anchor=h;}
  if(!views.some(v=>v.dataset.view===target)){target='home';}
  views.forEach(v=>v.hidden=v.dataset.view!==target);
  const t=views.find(v=>v.dataset.view===target).querySelector('h1');
  document.title = target==='home' ? 'AmitForHealth' : t.textContent+' · Amit Kumar';
  if(anchor){const el=document.getElementById(anchor); if(el){el.scrollIntoView();return;}}
  window.scrollTo(0,0);
}
addEventListener('hashchange',route); route();
""" % json.dumps(sections)
    doc = f'''<title>AmitForHealth</title>
<meta name="claude:viewport-fit-sides" content="cover">
{FONTS}
<style>{CSS}</style>
<main class="wrap">{"".join(views)}</main>
<script>{js}</script>'''
    open(f"{ROOT}/preview.html", "w").write(doc)


posts = load()
missing = [s for sec in SECTIONS for s in sec[3] if s not in posts]
extra = [s for s in posts if s != START_HERE and not any(s in sec[3] for sec in SECTIONS)]
assert not missing and not extra, (missing, extra)
build_static(posts)
build_artifact(posts)
print(len(posts), "posts;", sum(p["words"] for p in posts.values()), "words")
