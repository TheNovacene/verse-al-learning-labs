"""Build the course page and a plain-text draft of The Weather Within.

    python3 build/the-weather-within/preview.py

Writes docs/courses/the-weather-within.html (live on learning5d.com)
and build/the-weather-within/DRAFT.md. Published with Kirstin's OK, December 2026.
"""
import html
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import content as C  # noqa: E402

ROOT = HERE.parent.parent
OUT_HTML = ROOT / "docs" / "courses" / "the-weather-within.html"
OUT_MD = HERE / "DRAFT.md"


def strip(s):
    s = re.sub(r"<a href=\"([^\"]+)\">([^<]+)</a>", r"\2 (\1)", s)
    s = s.replace("<strong>", "**").replace("</strong>", "**").replace("<em>", "*").replace("</em>", "*")
    return re.sub(r"<[^>]+>", "", s)


def cycle_html():
    items = "".join(f'<li><strong>{n}</strong><span>{d}</span></li>' for n, d in C.CYCLE)
    return f'<ol class="ww-cycle">{items}</ol>'


def locations_html():
    items = "".join(f'<li><strong>{n}</strong><span>{q}</span></li>' for n, q in C.LOCATIONS)
    return f'<ol class="ww-cycle">{items}</ol><p>{C.LOCATIONS_NOTE}</p>'


def capacity_html():
    return f'<p class="ww-callout"><strong>{C.CAPACITY_LITERACY[0]}:</strong> {C.CAPACITY_LITERACY[1]}</p>'


BLOCKS = {"CYCLE": lambda: cycle_html() + f'<p class="ww-fine">{C.CYCLE_NOTE}</p>', "LOCATIONS": locations_html, "CAPACITY": capacity_html}


def parable_html(p):
    if p.get("placeholder"):
        return (f'<div class="ww-placeholder"><p><strong>Story text to come.</strong> {p["source"]}.</p>'
                f'<p><em>What happens, in Eve’s words:</em> {p["summary"]}</p></div>')
    body = "".join("<p>[…]</p>" if t == "[...]" else f"<p>{t}</p>" for t in p["text"])
    if p.get("image"):
        src, alt = p["image"]
        body = f'<figure class="ww-fig"><img src="{src}" alt="{alt}" loading="lazy"></figure>' + body
    return f'<div class="ww-story">{body}</div><p class="ww-src">{p["source"]}</p>'


def module_html(m):
    p = m["parable"]
    principle = "".join(BLOCKS[x]() if x in BLOCKS else f"<p>{x}</p>" for x in m["principle"])
    comp = ""
    if m.get("companion"):
        c = m["companion"]
        comp = f'<section class="ww-p"><h3><span>+</span> {c["title"]}</h3><p class="ww-src">{c["label"]}</p><div class="ww-story">{(f'<figure class="ww-fig"><img src="{c["image"][0]}" alt="{c["image"][1]}" loading="lazy"></figure>' if c.get("image") else "")}{"".join(f"<p>{t}</p>" for t in c["text"])}</div></section>'
    steps = "".join(f"<li>{s}</li>" for s in m["practice"]["steps"])
    return f'''
      <article class="ww-module" id="module-{m["n"]}">
        <p class="ww-mnum">Module {m["n"]}</p>
        <h2>{m["title"]}</h2>
        <p class="ww-tag">{m["tagline"]}</p>
        <p class="ww-outcome"><strong>By the end:</strong> {m["outcome"]}</p>
        <div class="ww-film" aria-hidden="true">Film for Module {m["n"]}: coming later</div>
        <section class="ww-p"><h3><span>1</span> The Parable · {p["title"]}</h3>{parable_html(p)}</section>{comp}
        <section class="ww-p"><h3><span>2</span> The Principle</h3>{principle}</section>
        <section class="ww-p"><h3><span>3</span> The Practice · {m["practice"]["title"]}</h3><p class="ww-need">You need: paper, a pen, and (if you like) another person.</p><ol>{steps}</ol><p class="ww-ai">{m["practice"]["with_ai"]}</p></section>
        <section class="ww-p ww-protocol"><h3><span>4</span> The Protocol</h3><p>{m["protocol"]}</p></section>
        <details class="ww-teacher"><summary>For teachers and parents</summary><p>{m["teacher"]}</p></details>
      </article>'''


def build_html():
    lake = "".join(
        f'<div class="ww-weather"><h3>{lk}</h3><p class="ww-canon">{canon}</p><p>{feel}</p><p class="ww-risk"><strong>Watch for:</strong> {risk}</p></div>'
        for lk, canon, feel, risk in C.WEATHERS)
    qs = "".join(
        f'<div class="ww-q"><span class="ww-glyph" aria-hidden="true">{g}</span><h3>{t}</h3><p>{q}</p></div>'
        for g, t, q, _ in C.FIVE_QUESTIONS)
    opts = "".join(
        f'<button type="button" class="ww-opt" data-i="{i}" aria-pressed="false"><span aria-hidden="true">{e}</span>{n}</button>'
        for i, (n, e, _, _) in enumerate(C.CHECKIN["options"]))
    data = "[" + ",".join(
        "[" + ",".join('"' + html.escape(x, quote=True) + '"' for x in (n, e, s, t)) + "]"
        for n, e, s, t in C.CHECKIN["options"]) + "]"
    mods = "".join(module_html(m) for m in C.MODULES)
    toc = "".join(f'<li><a href="#module-{m["n"]}">{m["title"]}</a></li>' for m in C.MODULES) + '<li><a href="#bridge">Bridge: The Next Photograph</a></li>'
    refs = "".join(f'<li>{t} <a href="{u}">{u}</a></li>' for t, u in C.PROVENANCE["refs"])
    oq = "".join(f"<li>{q}</li>" for q in C.OPEN_QUESTIONS)
    agent_t, agent_u = C.COURSE["agent_companion"]

    return f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>The Weather Within · Learning5D</title>
  <meta name="description" content="The Weather Within: a free five-module course on capacity, overload, loops, rest and asking for what you need. Stories, simple practices and printable guides for ages 11 to adult. Course 2 of the Relational Intelligence series from The Novacene.">
  <link rel="stylesheet" href="../styles.css">
  <link rel="icon" type="image/svg+xml" href="../assets/novacene-logo.svg">
  <style>
    :root {{ --teal:#1f8a70; --teal-soft:#e2f3ee; }}
    .ww-draft {{ background:#fdf3d7; border-bottom:1px solid #ecd592; color:#7a5d08; font-size:0.9rem; padding:10px 0; text-align:center; }}
    .ww-hero .kicker {{ color:var(--teal); }}
    .ww-body {{ max-width:780px; }}
    .ww-body h2 {{ font-size:1.7rem; margin:8px 0 6px; }}
    .ww-body p {{ color:var(--ink-soft); margin-bottom:12px; }}
    .ww-principle {{ background:var(--teal); color:#fff; border-radius:var(--radius); padding:28px 30px; margin:8px 0 24px; }}
    .ww-principle p.big {{ font-family:Fraunces,Georgia,serif; font-size:1.6rem; color:#fff; margin:0 0 6px; }}
    .ww-principle p {{ color:#d8eee7; margin:0; }}
    .ww-grid {{ display:grid; gap:14px; grid-template-columns:repeat(auto-fill,minmax(220px,1fr)); margin:16px 0 8px; }}
    .ww-weather, .ww-q {{ background:var(--card); border:1px solid var(--line); border-radius:12px; padding:16px; }}
    .ww-weather h3, .ww-q h3 {{ font-size:1.1rem; }}
    .ww-weather p, .ww-q p {{ font-size:0.92rem; margin:4px 0 0; }}
    .ww-canon {{ text-transform:uppercase; letter-spacing:0.1em; font-size:0.72rem !important; font-weight:700; color:var(--teal) !important; }}
    .ww-risk {{ font-size:0.86rem !important; }}
    .ww-glyph {{ font-family:Fraunces,Georgia,serif; font-size:1.8rem; color:var(--teal); }}
    .ww-checkin {{ background:var(--card); border:2px solid var(--teal); border-radius:var(--radius); padding:26px; margin:20px 0; }}
    .ww-checkin .kick {{ font-size:0.74rem; letter-spacing:0.12em; text-transform:uppercase; font-weight:700; color:var(--teal); }}
    .ww-opts {{ display:flex; flex-wrap:wrap; gap:10px; margin:14px 0; }}
    .ww-opt {{ font:inherit; font-weight:600; border:1.5px solid var(--line); background:var(--paper); border-radius:999px; padding:8px 16px; cursor:pointer; display:flex; gap:8px; align-items:center; }}
    .ww-opt[aria-pressed=true] {{ border-color:var(--teal); background:var(--teal-soft); }}
    .ww-result {{ min-height:3.5em; }}
    .ww-result h3 {{ font-size:1.2rem; }}
    .ww-fine {{ font-size:0.84rem !important; }}
    .ww-cycle {{ list-style:none; display:grid; grid-template-columns:repeat(auto-fit,minmax(150px,1fr)); gap:10px; margin:12px 0 16px; counter-reset:c; }}
    .ww-cycle li {{ background:var(--teal-soft); border-radius:10px; padding:12px 14px; font-size:0.92rem; color:var(--ink-soft); }}
    .ww-cycle li strong {{ display:block; color:var(--teal); font-family:Fraunces,Georgia,serif; font-size:1.05rem; }}
    .ww-module {{ border-top:1px solid var(--line); padding-top:34px; margin-top:40px; }}
    .ww-mnum {{ text-transform:uppercase; letter-spacing:0.12em; font-size:0.76rem; font-weight:700; color:var(--teal) !important; margin:0 !important; }}
    .ww-tag {{ font-style:italic; }}
    .ww-outcome {{ background:#f4f1e9; border-radius:10px; padding:10px 14px; font-size:0.93rem; }}
    .ww-p {{ margin-top:22px; }}
    .ww-story {{ border-left:3px solid var(--teal); padding:4px 0 4px 18px; font-family:Fraunces,Georgia,serif; }}
    .ww-story p {{ color:var(--ink) !important; margin-bottom:6px !important; }}
    .ww-fig {{ float:right; width:42%; margin:4px 0 12px 20px; }}
    .ww-fig img {{ width:100%; border-radius:12px; box-shadow:var(--shadow); display:block; }}
    @media (max-width:640px) {{ .ww-fig {{ float:none; width:100%; margin:0 0 12px; }} }}
    .ww-src {{ font-size:0.82rem !important; font-style:italic; }}
    .ww-placeholder {{ background:#fdf3d7; border:1px dashed #ecd592; border-radius:10px; padding:14px 18px; }}
    .ww-placeholder p {{ color:#7a5d08 !important; font-size:0.93rem; }}
    .ww-callout {{ background:var(--teal-soft); border-radius:10px; padding:12px 16px; color:var(--ink) !important; }}
    .ww-rev {{ width:100%; border-collapse:collapse; font-size:0.9rem; }}
    .ww-rev th, .ww-rev td {{ text-align:left; padding:8px 10px; border-bottom:1px solid var(--line); vertical-align:top; color:var(--ink-soft); }}
    .ww-rev th {{ color:var(--ink); }}
    .ww-film {{ border:1.5px dashed var(--line); border-radius:12px; padding:22px; text-align:center; color:var(--ink-soft); font-size:0.88rem; margin-top:14px; background:#fbfaf6; }}
    .ww-p h3 {{ font-size:1.15rem; margin-bottom:8px; display:flex; gap:10px; align-items:center; }}
    .ww-p h3 span {{ background:var(--teal); color:#fff; border-radius:999px; width:26px; height:26px; display:inline-flex; align-items:center; justify-content:center; font-size:0.85rem; font-family:Inter,sans-serif; }}
    .ww-p ol {{ margin:0 0 12px 22px; color:var(--ink-soft); }}
    .ww-p li {{ margin-bottom:6px; }}
    .ww-need {{ font-size:0.88rem; }}
    .ww-ai {{ font-size:0.9rem; border-left:3px solid var(--line); padding-left:12px; }}
    .ww-protocol p {{ font-family:Fraunces,Georgia,serif; font-size:1.2rem; color:var(--ink) !important; }}
    .ww-teacher {{ margin-top:16px; background:#fbfaf6; border:1px dashed var(--line); border-radius:10px; padding:10px 14px; }}
    .ww-teacher summary {{ cursor:pointer; font-weight:600; }}
    .ww-teacher p {{ margin:8px 0 0; font-size:0.92rem; }}
    .ww-note {{ background:#f4f1e9; border-left:4px solid var(--teal); border-radius:10px; padding:14px 18px; font-size:0.92rem; }}
    .ww-closing p {{ font-family:Fraunces,Georgia,serif; font-size:1.25rem; color:var(--ink); margin-bottom:6px; }}
    .ww-open {{ background:#fdf3d7; border:1px solid #ecd592; border-radius:10px; padding:16px 20px; }}
    .ww-open li {{ margin:0 0 6px 18px; color:#7a5d08; }}
  </style>
</head>
<body>
<header class="site-header">
  <div class="wrap">
    <span class="brand"><a href="https://thenovacene.com/" aria-label="The Novacene"><img src="../assets/novacene-logo.svg" alt="The Novacene" class="brand-logo"></a><a class="brand-name" href="../index.html">Learning<span class="fived">5D</span></a></span>
    <nav class="site-nav"><a href="../index.html#curriculum">Curriculum</a><a href="../labs.html" class="hide-sm">Labs</a></nav>
  </div>
</header>
<main>
  <section class="course-hero ww-hero">
    <div class="wrap">
      <a class="crumb" href="../index.html#curriculum">← All courses</a>
      <p class="kicker">{C.COURSE["path"]} · Course {C.COURSE["course_no"]} of the {C.COURSE["series"]} series</p>
      <h1>{C.COURSE["title"]}</h1>
      <p class="lede">{C.COURSE["subtitle"]}.</p>
      <div class="chips" style="margin-top:18px;"><span class="chip chip-neutral">Free · Ages 11+</span><span class="chip chip-neutral">5 modules</span><span class="chip chip-neutral">Paper, pen and a person</span></div>
      <p style="margin-top:14px;font-size:0.92rem;color:var(--ink-soft);">Agent companion on learning5d.ai: <a href="{agent_u}">{agent_t}</a></p>
    </div>
  </section>

  <div class="wrap ww-body" style="padding-top:36px;">
    {"".join(f"<p>{x}</p>" for x in C.INTRO)}
    {"".join(f'<div class="ww-principle"><p class="big">{a}</p><p>{b}</p></div>' for a, b in C.PRINCIPLES)}

    <h2>The lake</h2>
    <p>{C.LAKE_INTRO}</p>
    <div class="ww-grid">{lake}</div>

    <div class="ww-checkin" id="checkin">
      <p class="kick">The Weather Within · Reflection lab</p>
      <h2>{C.CHECKIN["title"]}</h2>
      <div class="ww-opts" role="group" aria-label="Choose a weather">{opts}</div>
      <div class="ww-result" aria-live="polite"></div>
      <p class="ww-fine">{C.CHECKIN["note"]}</p>
    </div>

    <h2>Five questions to ask yourself</h2>
    <p>These five questions are translated from the five parts of Verse-Nerves, the agent version of this course. You can ask them any time, in any order.</p>
    <div class="ww-grid">{qs}</div>

    <h2 style="margin-top:28px;">The modules</h2>
    <ol style="margin:0 0 0 22px;color:var(--ink-soft);">{toc}</ol>
    <p style="margin-top:10px;">{C.SIBLINGS_NOTE} {C.FILMS}</p>
    <p>Every module has four parts: a <strong>Parable</strong> to meet the idea through a story, a <strong>Principle</strong> to name it, a <strong>Practice</strong> to try it, and a <strong>Protocol</strong> to carry it with you.</p>

    {mods}

    <article class="ww-module" id="bridge">
      <p class="ww-mnum">{C.BRIDGE["label"]}</p>
      <h2>{C.BRIDGE["title"]}</h2>
      {parable_html(C.BRIDGE)}
      <section class="ww-p"><h3><span>?</span> Four questions</h3><ol>{"".join(f"<li>{q}</li>" for q in C.BRIDGE["questions"])}</ol><p>{C.BRIDGE["note"]}</p></section>
      <section class="ww-p ww-protocol"><h3><span>4</span> The Protocol</h3><p>{C.BRIDGE["protocol"]}</p></section>
    </article>

    <h2 style="margin-top:36px;">Further reading</h2>
    <ul style="margin:0 0 14px 22px;color:var(--ink-soft);"></ul>
    {"".join(f'<details class="ww-teacher"><summary><em>{r["title"]}</em> ({r["when"]}) · {r["who"]}</summary><p>{r["desc"]}</p><div class="ww-story">{"".join(f"<p>{t}</p>" for t in r["text"])}</div><p class="ww-src">{r["source"]}</p></details>' for r in C.FURTHER_READING)}

    <h2 style="margin-top:36px;" id="guides">Free guides</h2>
    <p>Printable PDFs for anyone leading a group, and a private journal for learners. Free to use under {C.COURSE["licence"]}.</p>
    <ul style="margin:0 0 14px 22px;">
      <li><a href="../downloads/the-weather-within/The-Weather-Within-Educator-Guide.pdf" download><strong>Educator Guide</strong></a>, for teachers, parents and anyone leading a group</li>
      <li><a href="../downloads/the-weather-within/The-Weather-Within-Lesson-Plans.pdf" download><strong>Lesson Plans</strong></a>, five ready-to-teach lessons with the stories to read aloud</li>
      <li><a href="../downloads/the-weather-within/The-Weather-Within-Learner-Journal.pdf" download><strong>Learner Journal</strong></a>, a private place to write, draw and think</li>
    </ul>

    <div class="ww-module ww-closing">
      {"".join(f"<p>{x}</p>" for x in C.CLOSING)}
    </div>

    <h2 style="margin-top:36px;">Our promise about check-ins</h2>
    <ul style="margin:0 0 14px 22px;color:var(--ink-soft);">{"".join(f"<li>{x}</li>" for x in C.PRIVACY_PROMISE)}</ul>
    <p class="ww-note">{C.ANALOGY_NOTE}</p>
    <p class="ww-note" style="margin-top:12px;">{C.SAFEGUARDING}</p>

    <h2 style="margin-top:36px;">How this course was made</h2>
    {"".join(f"<p>{x}</p>" for x in C.PROVENANCE["paras"])}
    <ul style="margin:0 0 14px 22px;color:var(--ink-soft);font-size:0.9rem;">{refs}</ul>


    {f'<div class="ww-open" style="margin-top:30px;"><strong>Questions for Kirstin (remove before publishing)</strong><ul style="margin-top:8px;">{oq}</ul></div>' if oq else ""}
  </div>
</main>
<footer class="site-footer"><div class="wrap"><div class="legal"><p>© The Novacene · Verse-al Learning Labs · {C.COURSE["licence"]} · <a href="../index.html">learning5d.com</a> · <a href="../ai-and-synthetic-media.html">AI and synthetic media</a> · <a href="../privacy.html">Privacy</a></p></div></div></footer>
<script>
/* Private check-in: nothing is stored, sent or logged. */
(function () {{
  var D = {data};
  var out = document.querySelector('.ww-result');
  document.querySelectorAll('.ww-opt').forEach(function (b) {{
    b.addEventListener('click', function () {{
      document.querySelectorAll('.ww-opt').forEach(function (x) {{ x.setAttribute('aria-pressed', 'false'); }});
      b.setAttribute('aria-pressed', 'true');
      var o = D[+b.dataset.i];
      out.innerHTML = '<h3>' + o[1] + ' ' + o[0] + '</h3><p>' + o[2] + '</p><p><strong>Something you might try:</strong> ' + o[3] + '</p>';
    }});
  }});
}})();
</script>
</body>
</html>
'''


def build_md():
    L = [f"# {C.COURSE['title']} (DRAFT)", "", f"*{C.COURSE['subtitle']}*", "",
         f"{C.COURSE['path']} · Course {C.COURSE['course_no']} of the {C.COURSE['series']} series · {C.COURSE['status']}",
         f"Agent companion: {C.COURSE['agent_companion'][0]}", ""]
    L += [strip(x) + "\n" for x in C.INTRO]
    L += [f"> **{a}** {b}\n" for a, b in C.PRINCIPLES]
    L += ["## The lake", "", C.LAKE_INTRO, ""]
    L += [f"- **{lk}** ({canon}): {feel} *Watch for:* {risk}" for lk, canon, feel, risk in C.WEATHERS]
    L += ["", f"## Check-in: {C.CHECKIN['title']}", "", C.CHECKIN["note"], ""]
    L += [f"- {e} **{n}**: {s} *Something you might try:* {t}" for n, e, s, t in C.CHECKIN["options"]]
    L += ["", "## About the stories", "", strip(C.SIBLINGS_NOTE) + " " + C.FILMS]
    L += ["", "## Five questions", ""]
    L += [f"- {g} **{t}**: {q} *(Verse-Nerves: {src})*" for g, t, q, src in C.FIVE_QUESTIONS]
    for m in C.MODULES:
        L += ["", f"## Module {m['n']}: {m['title']}", "", f"*{m['tagline']}*", "", f"**By the end:** {m['outcome']}", "", f"*[Film for Module {m['n']}: coming later]*", "",
              f"### 1. The Parable: {m['parable']['title']}", ""]
        pp = m["parable"]
        if pp.get("placeholder"):
            L += [f"**[Story text to come: {pp['source']}]**", "", f"*What happens, in Eve’s words:* {strip(pp['summary'])}", ""]
        else:
            L += ["> " + strip(x) + "\n>" for x in pp["text"]] + ["", f"*{pp['source']}*", ""]
        if m.get("companion"):
            c = m["companion"]
            L += [f"### Companion parable: {c['title']}", "", f"*{c['label']}*", ""] + [strip(x) + "\n" for x in c["text"]]
        L += ["### 2. The Principle", ""]
        for x in m["principle"]:
            if x == "CYCLE":
                L += [f"- **{n}**: {d}" for n, d in C.CYCLE] + ["", C.CYCLE_NOTE, ""]
            elif x == "LOCATIONS":
                L += [f"- **{n}**: {q}" for n, q in C.LOCATIONS] + ["", C.LOCATIONS_NOTE, ""]
            elif x == "CAPACITY":
                L += [f"**{C.CAPACITY_LITERACY[0]}:** {C.CAPACITY_LITERACY[1]}", ""]
            else:
                L += [strip(x) + "\n"]
        L += [f"### 3. The Practice: {m['practice']['title']}", "", "*You need: paper, a pen, and (if you like) another person.*", ""]
        L += [f"{i}. {strip(s)}" for i, s in enumerate(m["practice"]["steps"], 1)]
        L += ["", strip(m["practice"]["with_ai"]), "", "### 4. The Protocol", "", f"> {m['protocol']}", "",
              f"**For teachers and parents:** {strip(m['teacher'])}"]
    B = C.BRIDGE
    L += ["", f"## {B['label']}: {B['title']}", "", ] + ["> " + strip(x) + "\n>" for x in B["text"]] + ["", f"*{B['source']}*", ""]
    L += [f"{i}. {q}" for i, q in enumerate(B["questions"], 1)] + ["", B["note"], "", f"> {B['protocol']}"]
    L += ["", "## Further reading", ""] + [x for r in C.FURTHER_READING for x in [f"### {r['title']} ({r['when']})", "", f"*{r['who']}.* {r['desc']}", ""] + ["> " + strip(t) + "\n>" for t in r["text"]] + ["", f"*{r['source']}*"]]
    L += ["", "## Closing", ""] + [f"*{x}*  " for x in C.CLOSING]
    L += ["", "## Our promise about check-ins", ""] + [f"- {x}" for x in C.PRIVACY_PROMISE]
    L += ["", C.ANALOGY_NOTE, "", C.SAFEGUARDING, "", "## How this course was made", ""]
    L += [strip(x) + "\n" for x in C.PROVENANCE["paras"]]
    L += [f"- {t} {u}" for t, u in C.PROVENANCE["refs"]]
    L += ["", "## What changed in v0.3", "", "| v0.2 | v0.3 |", "|---|---|"] + [f"| {a} | {b} |" for a, b in C.REVISIONS]
    if C.OPEN_QUESTIONS:
        L += ["", "## Questions for Kirstin", ""] + [f"- {strip(q)}" for q in C.OPEN_QUESTIONS]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    OUT_HTML.write_text(build_html(), encoding="utf-8")
    OUT_MD.write_text(build_md(), encoding="utf-8")
    print("wrote", OUT_HTML, "and", OUT_MD)
