"""Build the Educator Guide, Lesson Plans and Learner Journal for The Weather Within.

    python3 build/the-weather-within/build_pdfs.py          # HTML only, into build/the-weather-within/out/
    python3 build/the-weather-within/build_pdfs.py --pdf    # also PDFs, into build/the-weather-within/out/

Local drafts only: nothing is written into docs/ or published.
"""
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import content as C  # noqa: E402
import lessons as L  # noqa: E402

ROOT = HERE.parent.parent
DOCS = ROOT / "docs"
OUT = HERE / "out"
DL = DOCS / "downloads" / "the-weather-within"
MEDIA = DOCS / "media" / "the-weather-within"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

PDFS = {
    "guide": "The-Weather-Within-Educator-Guide.pdf",
    "plans": "The-Weather-Within-Lesson-Plans.pdf",
    "journal": "The-Weather-Within-Learner-Journal.pdf",
}

CSS = (HERE.parent / "relating-intelligently" / "print.css").read_text(encoding="utf-8")
CSS = CSS.replace('content: "Relating Intelligently"', 'content: "The Weather Within"')
CSS += """
.cover-art { right: 20mm; bottom: 66mm; width: 90mm; }
.cover-art img { width: 100%; height: 84mm; object-fit: cover; border-radius: 4mm; box-shadow: 0 2mm 8mm rgba(29,26,46,.12); }
.story { font-family: "Fraunces", Georgia, serif; font-size: 10.6pt; line-height: 1.55; }
.story p { margin-bottom: 2mm; }
.story-src { font-size: 8pt; color: var(--ink-soft); font-style: italic; margin-top: 2mm; }
.fig { float: right; width: 58mm; margin: 0 0 3mm 5mm; }
.fig img { width: 100%; border-radius: 3mm; }
.clear { clear: both; }
.weathers { width: 100%; border-collapse: collapse; font-size: 9pt; margin-bottom: 4mm; }
.weathers th, .weathers td { text-align: left; padding: 1.8mm 2mm; border-bottom: .6pt solid var(--line); vertical-align: top; }
.weathers th { font-family: "Fraunces", serif; font-weight: 600; }
.cycle { display: grid; grid-template-columns: repeat(4, 1fr); gap: 3mm; margin: 2mm 0 4mm; }
.cycle div { background: var(--teal-soft); border-radius: 3mm; padding: 3mm; font-size: 9pt; }
.cycle strong { display: block; font-family: "Fraunces", serif; font-size: 11pt; color: #17735d; }
.protocol { border-left: 1.5mm solid var(--teal); background: var(--teal-soft); padding: 3.5mm 5mm; border-radius: 0 3mm 3mm 0; font-family: "Fraunces", serif; font-size: 11.5pt; break-inside: avoid; margin: 4mm 0; }
.brand { font-family: "Fraunces", serif; font-weight: 700; letter-spacing: .02em; }
.circle4 { width: 80mm; height: 80mm; border-radius: 50%; border: 1pt solid var(--ink-soft); margin: 4mm auto; position: relative; }
.circle4::before { content: ""; position: absolute; left: 50%; top: 0; bottom: 0; border-left: .7pt solid var(--ink-soft); }
.circle4::after { content: ""; position: absolute; top: 50%; left: 0; right: 0; border-top: .7pt solid var(--ink-soft); }
.circle4 span { position: absolute; font-size: 8.5pt; font-weight: 600; color: var(--ink-soft); }
.lines.free { height: 52mm; }
.lines.mid { height: 34mm; }
"""


def img(name):
    return (MEDIA / name).as_uri()


def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def ol(items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


def doc(title, body, kind):
    css = CSS.replace("FONTS/", (DOCS / "fonts").as_uri() + "/")
    return f'<!DOCTYPE html><html lang="en-GB"><head><meta charset="utf-8"><title>{title}</title><style>{css}</style></head><body class="{kind}">{body}</body></html>'


def cover(label, blurb, art):
    return f"""<section class="cover">
  <div class="cover-top"><span class="brand">The Novacene · Learning5D</span></div>
  <div class="cover-mid">
    <p class="c-series">{C.COURSE['series']} · Course {C.COURSE['course_no']}</p>
    <h1>{C.COURSE['title']}</h1>
    <p class="c-sub">{C.COURSE['subtitle']}</p>
    <p class="c-label">{label}</p>
  </div>
  <div class="cover-art"><img src="{img(art)}" alt=""></div>
  <div class="cover-foot"><p>{blurb}</p><p class="fine">learning5d.com · Free to use under {C.COURSE['licence']}</p></div>
</section>"""


def contents(entries):
    return '<ol class="contents">' + "".join(f'<li><span class="cn">{a}</span><span class="ct">{b}</span></li>' for a, b in entries) + "</ol>"


def opener(m, label):
    return f"""<header class="m-open"><p class="m-k">Module {m['n']} · {label}</p><h2>{m['title']}</h2><p class="m-tag">{m['tagline']}</p></header>"""


def weathers_table():
    rows = "".join(f"<tr><th>{n}</th><td><em>{k}</em></td><td>{d}</td><td>{r}</td></tr>" for n, k, d, r in C.WEATHERS)
    return f'<table class="weathers"><thead><tr><th>Weather</th><th></th><th>What it can feel like</th><th>What to watch for</th></tr></thead><tbody>{rows}</tbody></table>'


def cycle():
    return '<div class="cycle">' + "".join(f"<div><strong>{a}</strong>{b}</div>" for a, b in C.CYCLE) + "</div>" + f'<p class="small">{C.CYCLE_NOTE}</p>'


def locations():
    return ul([f"<strong>{a}:</strong> {b}" for a, b in C.LOCATIONS]) + f'<p class="small">{C.LOCATIONS_NOTE}</p>'


def capacity():
    t, d = C.CAPACITY_LITERACY
    return f'<div class="box soft"><h3>{t}</h3><p>{d}</p></div>'


BLOCKS = {"CYCLE": cycle, "LOCATIONS": locations, "CAPACITY": capacity}


def principle(m):
    return "".join(BLOCKS[x]() if x in BLOCKS else f"<p>{x}</p>" for x in m["principle"])


def story(p, fig=True):
    body = "".join("<p>[…]</p>" if t == "[...]" else f"<p>{t}</p>" for t in p["text"])
    f = ""
    if fig and p.get("image"):
        f = f'<figure class="fig"><img src="{img(pathlib.Path(p["image"][0]).name)}" alt="{p["image"][1]}"></figure>'
    src = p.get("source") or p.get("label", "")
    return f'<div class="story">{f}{body}</div><p class="story-src">{src}</p><div class="clear"></div>'


def closing_and_provenance(extra=""):
    refs = "".join(f"<li>{t} {u}</li>" for t, u in C.PROVENANCE["refs"])
    return f"""<section class="page">
  <h2 class="sec">Closing words</h2>
  {''.join(f'<p class="lead">{x}</p>' for x in C.CLOSING)}
  <div class="box soft" style="margin-top:6mm"><h3>If you need help</h3><p>{C.SAFEGUARDING}</p></div>
  {extra}
  <div class="colophon">
    {''.join(f'<p class="small">{x}</p>' for x in C.PROVENANCE['paras'])}
    <h3>References</h3><ul class="small">{refs}</ul>
    <p class="small"><strong>{C.COURSE['title']}</strong> is Course {C.COURSE['course_no']} of the {C.COURSE['series']} series from The Novacene. Shared under {C.COURSE['licence']}: use, adapt and translate freely with credit, but not for resale. Agent companion: {C.COURSE['agent_companion'][0]}.</p>
  </div>
</section>"""


# ---------------------------------------------------------------- Educator Guide
def guide_doc():
    intro = f"""
<section class="page">
  <h2 class="sec">Welcome</h2>
  {''.join(f'<p>{x}</p>' for x in L.GUIDE_INTRO)}
  <p class="small">{C.SIBLINGS_NOTE}</p>
  <div class="cols2">
    <div class="box"><h3>Who it’s for</h3>{ul(L.WHO_FOR)}</div>
    <div class="box"><h3>What you need</h3>{ul(L.WHAT_YOU_NEED)}</div>
  </div>
  <p class="small" style="margin-top:4mm">Each module takes one lesson of 45–60 minutes. Module 4 has the longest story and works well over two shorter sessions.</p>
  <h3>Two principles that run through everything</h3>
  {ul([f"<strong>{a}</strong> {b}" for a, b in C.PRINCIPLES])}
</section>
<section class="page">
  <h2 class="sec">Creating a safe space</h2>
  <div class="cols2">{''.join(f'<div class="box"><h3>{a}</h3><p>{b}</p></div>' for a, b in L.SAFE_SPACE)}</div>
  <h3>Our privacy promise to learners</h3>{ul(C.PRIVACY_PROMISE)}
  <div class="box leave"><p class="who">Safeguarding</p><p>{L.SAFEGUARDING_STAFF}</p><p>{C.SAFEGUARDING}</p></div>
  <h3>Adapting for age</h3>
  {''.join(f'<div class="box soft"><h3>{a}</h3><p>{b}</p></div>' for a, b in L.AGE_NOTES)}
</section>
<section class="page">
  <h2 class="sec">The language of the course</h2>
  <p>{C.LAKE_INTRO}</p>
  {weathers_table()}
  <h3>Three locations of weather</h3>{locations()}
  {capacity()}
</section>
<section class="page">
  <h2 class="sec">Where the ideas come from</h2>
  <p>The five questions below are translated from the five parts of Verse-Nerves, open-source software that helps AI systems notice overload. Learners don’t need to know the technical names; they are here for teachers who want to connect the two courses.</p>
  <table class="weathers"><tbody>{''.join(f'<tr><th>{s} {t}</th><td>{q}</td><td class="small">{tech}</td></tr>' for s, t, q, tech in C.FIVE_QUESTIONS)}</tbody></table>
  <h3>The four-part cycle</h3>{cycle()}
  <div class="box soft"><p>{C.ANALOGY_NOTE}</p></div>
</section>"""
    mods = ""
    for m in C.MODULES:
        les = L.LESSONS[m["n"]]
        mods += f"""
<section class="page module-page">
  {opener(m, 'Educator Guide')}
  <div class="box"><h3>By the end</h3><p>{m['outcome']}</p><p class="small">Time: {les['time']}. Parable: <em>{m['parable']['title']}</em>{f" with <em>{m['companion']['title']}</em>" if m.get('companion') else ''}.</p></div>
  <h3>The Principle</h3>{principle(m)}
  <h3>The Practice · {m['practice']['title']}</h3>{ol(m['practice']['steps'])}
  <p class="small"><strong>With AI (optional):</strong> {m['practice']['with_ai']}</p>
  <div class="protocol">{m['protocol']}</div>
  <div class="cols2">
    <div class="box"><h3>Delivery notes</h3><p>{m['teacher']}</p></div>
    <div class="box soft"><h3>Questions for discussion</h3>{ul(les['discuss'])}</div>
  </div>
</section>"""
    bridge = f"""
<section class="page">
  <h2 class="sec">The bridge: {C.BRIDGE['title']}</h2>
  <p class="small">{C.BRIDGE['label']}</p>
  <p>{L.BRIDGE_TEACHER}</p>
  {ol(C.BRIDGE['questions'])}
  <div class="protocol">{C.BRIDGE['protocol']}</div>
  <p>{C.BRIDGE['note']}</p>
  <h3>Further reading for older learners and educators</h3>
  {''.join(f"<p><strong>{r['title']}</strong> ({r['when']}). {r['desc']}</p>" for r in C.FURTHER_READING)}
</section>"""
    toc = contents([("Welcome", "What the course is, who it’s for"), ("Creating a safe space", "Pass, privacy, safeguarding, age"),
                    ("The language of the course", "Six weathers, three locations, Capacity Literacy"), ("Where the ideas come from", "Verse-Nerves and the four-part cycle")] +
                   [(f"Module {m['n']}", m['title']) for m in C.MODULES] +
                   [("The bridge", C.BRIDGE['title']), ("Closing words", "Help, references and licence")])
    body = cover("Educator Guide", "For teachers, parents and anyone leading a group. Aims, language, delivery notes and discussion questions for all five modules.", "nimbus-weather-hair.jpg") + \
        f'<section class="page"><h2 class="sec">Contents</h2>{toc}</section>' + intro + mods + bridge + closing_and_provenance()
    return doc("The Weather Within · Educator Guide", body, "guide")


# ---------------------------------------------------------------- Lesson Plans
def plans_doc():
    mods = ""
    for m in C.MODULES:
        les = L.LESSONS[m["n"]]
        steps = "".join(f'<div class="step"><div class="step-h"><h3>{t}</h3><span class="time">{tm}</span></div>{"".join(f"<p>{x}</p>" for x in ps)}</div>' for t, tm, ps in les["steps"])
        comp = ""
        if m.get("companion"):
            c = m["companion"]
            comp = f'<h3>Companion parable · {c["title"]}</h3>{story(c)}'
        mods += f"""
<section class="page module-page">
  {opener(m, 'Lesson Plan')}
  <p class="small">Length: {les['time']}. You need: paper, pens, and the story below.</p>
  <div class="box"><h3>Learning outcome</h3><p>{m['outcome']}</p></div>
  <h3>Your introduction</h3><p class="small">Read aloud, or put it in your own words.</p>
  <blockquote class="script"><p>{les['script']}</p></blockquote>
  {steps}
  <div class="box soft"><h3>Extension or homework</h3><p>{les['extension']}</p></div>
</section>
<section class="page">
  <p class="m-k">Module {m['n']} · the story to read aloud</p>
  <h2 class="sec">{m['parable']['title']}</h2>
  {story(m['parable'])}
  {comp}
  <div class="protocol">{m['protocol']}</div>
</section>"""
    b = C.BRIDGE
    bridge = f"""
<section class="page">
  <p class="m-k">After Module 5 · optional · 15 minutes</p>
  <h2 class="sec">Bridge lesson: {b['title']}</h2>
  <p>{L.BRIDGE_TEACHER}</p>
  {story(b)}
  <h3>Discuss</h3>{ol(b['questions'])}
  <div class="protocol">{b['protocol']}</div>
</section>"""
    toc = contents([(f"Module {m['n']}", f"{m['title']} · <em>{m['tagline']}</em>") for m in C.MODULES] + [("Bridge", b['title'])])
    before = '<div class="box soft" style="margin-top:12mm"><h3>Before you start</h3><p>Every lesson follows Parable, Principle, Practice, Protocol. All sharing is optional and pass is always an ordinary answer. Nothing learners write is collected or scored. Breathing and movement are invitations, never instructions. AI activities are optional, use made-up characters, and should follow your setting’s AI policy and each tool’s age requirements.</p></div>'
    body = cover("Lesson Plans", "Five ready-to-teach lessons, each with a spoken introduction, timed steps, the story to read aloud and an extension task.", "ruth-at-the-sunken-ark-door.jpg") + \
        f'<section class="page"><h2 class="sec">Contents</h2>{toc}{before}</section>' + mods + bridge
    return doc("The Weather Within · Lesson Plans", body, "plans")


# ---------------------------------------------------------------- Learner Journal
def journal_doc():
    pages = ""
    for m in C.MODULES:
        a, b = L.JOURNAL_PROMPTS[m["n"]]
        extra = ""
        if m["n"] == 4:
            extra = '<div class="circle4"><span style="left:8mm;top:14mm">Receive</span><span style="right:8mm;top:14mm">Resonate</span><span style="right:10mm;bottom:14mm">Release</span><span style="left:14mm;bottom:14mm">Rest</span></div>'
        pages += f"""
<section class="page module-page j">
  {opener(m, 'Learner Journal')}
  <p class="small">Story: <em>{m['parable']['title']}</em>. {m['outcome']}</p>
  <div class="j-box"><h3>Try this: {m['practice']['title']}</h3>{ol(m['practice']['steps'])}{extra}<div class="lines free"></div></div>
</section>
<section class="page j">
  <p class="m-k">Module {m['n']} · keep going</p>
  <div class="j-box"><h3>{a}</h3><div class="lines mid"></div></div>
  <div class="j-box"><h3>{b}</h3><div class="lines mid"></div></div>
  <div class="j-box draw"><h3>Draw it, map it or doodle it</h3><p class="small">Your weather as a picture, a symbol or a map.</p></div>
  <div class="protocol">{m['protocol']}</div>
</section>"""
    lake = "".join(f"<tr><th>{n}</th><td>{d}</td></tr>" for n, k, d, r in C.WEATHERS)
    plan = f"""
<section class="page j charter">
  <p class="m-k">Bringing it together</p>
  <h2>My Weather Plan</h2>
  <p class="m-tag">This plan is yours. You decide who, if anyone, sees it.</p>
  {''.join(f'<div class="j-box"><h3>{s}</h3><div class="lines l2"></div></div>' for s in L.JOURNAL_CLOSING)}
  {''.join(f'<p class="lead">{x}</p>' for x in C.CLOSING[-2:])}
</section>"""
    help_page = f"""
<section class="page j">
  <h2 class="sec">If you need help</h2>
  <p class="lead">{C.SAFEGUARDING}</p>
  <p class="small">{C.ANALOGY_NOTE}</p>
  <p class="small">{C.COURSE['title']} · Course {C.COURSE['course_no']} of {C.COURSE['series']} from The Novacene · learning5d.com · {C.COURSE['licence']}</p>
</section>"""
    body = cover("Learner Journal", "A private place to write, draw and think. This journal belongs to:<span class='owner'></span>", "moonlit-seaside-house-beyond-the-gate.jpg") + \
        f"""<section class="page j">
  <h2 class="sec">How to use this journal</h2>
  <p class="lead">There are no wrong answers in here, and no right weather. This is your space.</p>
  {ul(C.PRIVACY_PROMISE)}
  <h3>The six weathers</h3>
  <p class="small">{C.LAKE_INTRO}</p>
  <table class="weathers"><tbody>{lake}</tbody></table>
</section>""" + pages + plan + help_page
    return doc("The Weather Within · Learner Journal", body, "journal")


def to_pdf(html_path, pdf_path):
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--allow-file-access-from-files",
                    f"--print-to-pdf={pdf_path}", html_path.as_uri()], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def main():
    OUT.mkdir(exist_ok=True)
    docs = {"guide": guide_doc(), "plans": plans_doc(), "journal": journal_doc()}
    for k, html in docs.items():
        (OUT / f"{k}.html").write_text(html, encoding="utf-8")
        if "--pdf" in sys.argv:
            DL.mkdir(parents=True, exist_ok=True)
            to_pdf(OUT / f"{k}.html", DL / PDFS[k])
    print("built", ", ".join(docs))


if __name__ == "__main__":
    main()
