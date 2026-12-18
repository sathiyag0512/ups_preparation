import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from syllabus import S
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CSS = """:root{--bg:#fff;--fg:#1c1e21;--mut:#5f6368;--acc:#1a56db;--box:#f3f6fb;--bd:#d8dee9;--ok:#e8f5e9;--warn:#fff8e1}
@media(prefers-color-scheme:dark){:root{--bg:#14161a;--fg:#e6e8eb;--mut:#9aa0a6;--acc:#7aa7ff;--box:#1e222a;--bd:#323946;--ok:#17301c;--warn:#34290d}}
body{font:16px/1.7 system-ui,'Noto Sans Tamil',sans-serif;background:var(--bg);color:var(--fg);max-width:900px;margin:0 auto;padding:24px}
a{color:var(--acc)}h1,h2,h3{line-height:1.3}h2{border-bottom:2px solid var(--bd);padding-bottom:4px;margin-top:2em}
.box{background:var(--box);border:1px solid var(--bd);border-radius:8px;padding:12px 16px;margin:14px 0}
.def,.thm,.ex,.note{border:1px solid var(--bd);border-radius:8px;padding:12px 16px;margin:14px 0}
.def{background:var(--box);border-left:4px solid var(--acc)}
.thm{background:var(--box);border-left:4px solid #8e24aa}
.ex{background:var(--ok)}.note{background:var(--warn)}
.box.def,.box.thm,.box.ex,.box.note{padding:12px 16px}
.nav{display:flex;justify-content:space-between;margin:2em 0}table{border-collapse:collapse}td,th{border:1px solid var(--bd);padding:4px 10px}
details{margin:8px 0}summary{cursor:pointer;color:var(--acc)}.planned{color:var(--mut)}
"""


# Tamil subtitles for chapters that are bilingual (Tamil + English)
BILINGUAL_TA = {
 "01-historical-background-making": "வரலாற்றுப் பின்னணி, அரசியலமைப்பு நிர்ணய சபை, மூலங்கள்",
 "02-preamble-features-schedules": "முகவுரை, சிறப்பம்சங்கள், அட்டவணைகள், குடியுரிமை, நிலப்பரப்பு",
 "03-fundamental-rights": "அடிப்படை உரிமைகள், நீதிப் பேராணைகள் (writs)",
 "04-dpsp-fundamental-duties": "வழிகாட்டு நெறிமுறைகள் (DPSP), அடிப்படைக் கடமைகள்",
 "05-amendments-basic-structure": "திருத்தங்கள், அடிப்படைக் கட்டமைப்பு, முக்கிய வழக்குகள்",
 "06-president-pm-council": "குடியரசுத் தலைவர், துணைத் தலைவர், பிரதமர், அமைச்சரவை",
 "07-parliament": "நாடாளுமன்றம்: அமைப்பு, நடைமுறை, குழுக்கள், சிறப்புரிமைகள்",
 "08-state-government-ut": "ஆளுநர், முதலமைச்சர், மாநிலச் சட்டமன்றம், யூனியன் பிரதேசங்கள்",
 "09-judiciary": "உச்ச நீதிமன்றம், உயர் நீதிமன்றங்கள், கீழமை நீதிமன்றங்கள், PIL, சீர்திருத்தங்கள்",
 "10-centre-state-relations": "மத்திய-மாநில உறவுகள், நிதிக் குழு",
 "11-panchayats-municipalities": "73/74-வது திருத்தங்கள், பஞ்சாயத்துகள், நகர்ப்புற உள்ளாட்சிகள்",
 "12-constitutional-statutory-bodies": "அரசியலமைப்பு, சட்டப்பூர்வ, அரை-நீதித்துறை அமைப்புகள்",
 "13-elections-rpa-parties": "தேர்தல்கள், RPA, ECI, கட்சிகள், சீர்திருத்தங்கள்",
 "14-governance-egovernance-civil-services": "நிர்வாகம், RTI, குடிமக்கள் சாசனம், e-governance, குடிமைப் பணிகள்",
 "15-emergency-pressure-groups": "அவசரநிலை, அழுத்தக் குழுக்கள், இதர தலைப்புகள்",
}

def esc(s): return html.escape(s)

def page(title, body, css_path):
    return f"<!doctype html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>{esc(title)}</title><link rel='stylesheet' href='{css_path}'></head><body>{body}</body></html>"

os.makedirs(ROOT + "/assets", exist_ok=True)
open(ROOT + "/assets/style.css", "w").write(CSS)

root_body = """<h1>UPSC Preparation – Master Syllabus</h1><p>Prelims + Mains + Optional (Mathematics) + Language papers (Tamil, English). ✅ = written, ⏳ = planned.</p>
<div class='box note'><h3 style='margin-top:0'>Using this corpus</h3><ul style='margin-bottom:0'>
<li><b>Maths:</b> Chapters load MathJax from a CDN — study online or save pages offline after MathJax has cached. Paper I ODE/vector chapters are shorter than Paper II; deepen those before Mains mocks.</li>
<li><b>GS subjects:</b> Facts were drafted from memory; phrases like <i>verify latest</i> mean you must cross-check (PIB, Economic Survey, official notifications). Run <code>python3 _tools/content_audit.py</code> to list thin Maths chapters and flagged files.</li>
<li><b>Languages:</b> Tamil needs a native proofread; Thirukkural couplet numbers should be checked against a standard edition. Confirm current UPSC notification for Paper A/B marks and essay word limits.</li>
<li><b>CSAT:</b> Practice answer keys are not balanced by option letter — solve each item on merit, not position.</li>
<li><b>Indexes:</b> After editing chapters, run <code>python3 _tools/gen_index.py</code> to refresh folder indexes.</li>
</ul></div>"""
for folder, (title, exam, sections) in S.items():
    os.makedirs(f"{ROOT}/{folder}", exist_ok=True)
    total = done = 0
    body = f"<p><a href='../index.html'>← Home</a></p><h1>{esc(title)}</h1><p>{esc(exam)}</p>"
    if folder == "08-Polity-Governance":
        body += "<div class='box note'>இந்த அத்தியாயங்கள் <b>தமிழ் + English</b> இருமொழிப் பதிப்பு – ஒவ்வொரு English பகுதிக்குப் பின் தமிழ் விளக்கம். <br>All 15 chapters are bilingual: Tamil follows each English point.</div>"
    if folder == "16-CSAT":
        body += "<div class='box note'><b>Practice sets:</b> Option letters in answers are <i>not</i> evenly distributed — never use position (a)/(b) as a guessing heuristic.</div>"
    for sec, chs in sections:
        body += f"<h2>{esc(sec)}</h2><ol start='1' style='list-style:none;padding:0'>"
        for slug, t in chs:
            total += 1
            ok = os.path.exists(f"{ROOT}/{folder}/{slug}.html")
            done += ok
            ta = BILINGUAL_TA.get(slug) if folder == "08-Polity-Governance" else None
            if ok and ta: body += f"<li>✅ <a href='{slug}.html'>{slug[:2]}. {esc(t)}</a><br><small lang='ta'>{esc(ta)}</small></li>"
            elif ok: body += f"<li>✅ <a href='{slug}.html'>{slug[:2]}. {esc(t)}</a></li>"
            else: body += f"<li class='planned'>⏳ {slug[:2]}. {esc(t)}</li>"
        body += "</ol>"
    open(f"{ROOT}/{folder}/index.html", "w").write(page(title, body, "../assets/style.css"))
    root_body += f"<div class='box'><h3><a href='{folder}/index.html'>{esc(title)}</a></h3><small>{esc(exam)} · {done}/{total} chapters{" · தமிழ் + English" if folder == "08-Polity-Governance" else ""}</small></div>"
open(ROOT + "/index.html", "w").write(page("UPSC Master Syllabus", root_body, "assets/style.css"))
print({f: sum(len(c) for _, c in s[2]) for f, s in S.items()})
