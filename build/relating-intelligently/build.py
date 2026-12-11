#!/usr/bin/env python3
"""Build the Relating Intelligently course page and its printable PDFs.

    python3 build/relating-intelligently/build.py          # page + print HTML
    python3 build/relating-intelligently/build.py --pdf    # also print PDFs with Chrome

Outputs
    docs/courses/relational-intelligence.html
    docs/downloads/relating-intelligently/*.pdf   (with --pdf)
"""
import pathlib, subprocess, sys, shutil

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from content import (COURSE, MODULES, FURTHER, FURTHER_LINKS, GLOSSARY, PRINCIPLE, CHARTER, STAGES,  # noqa: E402
                     OUTCOMES, RESONANCE, FOUR_CLAIMS, LEAVING, CLOSING, LABS, LAB_NOTE, PROVENANCE, AVATAR, BIO)

ROOT = HERE.parent.parent
DOCS = ROOT / "docs"
OUT = HERE / "out"
DL_DIR = DOCS / "downloads" / "relating-intelligently"
MEDIA = "../media/relating-intelligently"
DL = "../downloads/relating-intelligently"

PDFS = {
    "guide": "Relating-Intelligently-Teacher-Guide.pdf",
    "plans": "Relating-Intelligently-Lesson-Plans.pdf",
    "journal": "Relating-Intelligently-Learner-Journal.pdf",
}

LOGO_PATHS = """<g fill="currentColor"><g>
<path id="pt" d="M300,38 C338,96 354,158 300,222 C246,158 262,96 300,38 Z"/>
<use href="#pt" transform="rotate(45 300 300)"/><use href="#pt" transform="rotate(90 300 300)"/>
<use href="#pt" transform="rotate(135 300 300)"/><use href="#pt" transform="rotate(180 300 300)"/>
<use href="#pt" transform="rotate(225 300 300)"/><use href="#pt" transform="rotate(270 300 300)"/>
<use href="#pt" transform="rotate(315 300 300)"/></g>
<path d="M176,300 Q300,206 424,300 Q300,394 176,300 Z" stroke="var(--paper)" stroke-width="24"/>
<circle cx="300" cy="300" r="56" fill="var(--paper)"/><circle cx="300" cy="300" r="32"/></g>"""


def logo(cls="mark"):
    return f'<svg class="{cls}" viewBox="0 0 600 600" aria-hidden="true">{LOGO_PATHS}</svg>'


# The "space between", with boundaries preserved: two distinct participants,
# a small negotiated overlap, and a core on each side that stays its own.
BETWEEN_SVG = """<svg class="between" viewBox="0 0 460 330" role="img" aria-label="Two circles, one labelled you and one labelled another person or AI. They overlap only a little, in a space labelled what you choose to share. Inside each circle is a dashed core labelled stays yours. Connection is not entitlement to context.">
  <circle cx="148" cy="150" r="115" class="c-you"/>
  <circle cx="312" cy="150" r="115" class="c-other"/>
  <circle cx="118" cy="165" r="54" class="core core-you"/>
  <circle cx="342" cy="165" r="54" class="core core-other"/>
  <text x="118" y="88" class="lbl">you</text>
  <text x="342" y="78" class="lbl">another</text>
  <text x="342" y="96" class="lbl sm">person · or AI</text>
  <text x="118" y="162" class="lbl xs">stays</text><text x="118" y="177" class="lbl xs">yours</text>
  <text x="342" y="162" class="lbl xs">stays</text><text x="342" y="177" class="lbl xs">theirs</text>
  <text x="230" y="150" class="lbl mid">shared</text>
  <text x="230" y="166" class="lbl xs">by choice</text>
  <text x="230" y="305" class="lbl motto">Connection is not entitlement to context.</text>
</svg>"""


def ul(items, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f"<ul{c}>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def ol(items, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f"<ol{c}>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


def table(headers, rows, cls="kt"):
    h = "".join(f"<th>{x}</th>" for x in headers)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="{cls}"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'


def module_visual(m):
    """Small, module-specific teaching visual shared by web and print."""
    if "four" in m:
        cells = "".join(
            f'<div class="four-cell"><h4>{k}</h4><p>{d}</p><p class="eg">{e}</p></div>'
            for k, d, e in m["four"])
        return f'<div class="four">{cells}</div>'
    if "pairs" in m:
        rows = "".join(f'<li><span class="q">“{q}”</span><span class="a">{a}</span></li>' for q, a in m["pairs"])
        return f'<ul class="pairs">{rows}</ul>'
    if "triangle" in m:
        t, f, d = m["triangle"]
        return f"""<svg class="triangle" viewBox="0 0 360 250" role="img" aria-label="A triangle with corners labelled {t}, {f} and {d}. In the middle: coherence.">
  <polygon points="180,30 40,215 320,215" class="tri"/>
  <text x="180" y="20" class="lbl">{t}</text>
  <text x="40" y="242" class="lbl">{f}</text>
  <text x="320" y="242" class="lbl">{d}</text>
  <text x="180" y="160" class="lbl mid">coherence</text></svg>"""
    if "symbols" in m:
        return '<ul class="symbols">' + "".join(f"<li>{s}</li>" for s in m["symbols"]) + "</ul>"
    if "pillars" in m:
        cells = "".join(
            f'<div class="pillar"><span class="num">0{i}</span><h4>{k}</h4><p class="q">{q}</p><p>{w}</p></div>'
            for i, (k, q, w) in enumerate(m["pillars"], 1))
        return f'<div class="pillars">{cells}</div>'
    return ""


# ---------------------------------------------------------------- web page

TX_DIR = HERE / "transcripts"


def transcript(n):
    f = TX_DIR / f"module-{n}.txt"
    if not f.exists():
        return ""
    paras = [x.strip() for x in f.read_text(encoding="utf-8").split("\n\n") if x.strip()]
    body = "".join(f"<p>{x}</p>" for x in paras)
    return f"""<details class="transcript"><summary>Read the transcript</summary>{body}
            <p><a href="{MEDIA}/module-{n}-transcript.txt" download>Download the transcript (.txt)</a></p></details>"""


def lab_html(n):
    L = LABS[n]
    tabs = "".join(
        f'<button type="button" role="tab" id="lab{n}-t{i}" aria-controls="lab{n}-p{i}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">{name}</button>'
        for i, (name, _, _) in enumerate(L["variants"]))
    panels = "".join(
        f"""<div class="lab-panel" role="tabpanel" id="lab{n}-p{i}" aria-labelledby="lab{n}-t{i}"{'' if i == 0 else ' hidden'}>
              <p class="lab-prompt" id="lab{n}-prompt{i}">{prompt}</p>
              <button type="button" class="btn-copy" data-copy="lab{n}-prompt{i}">Copy prompt</button>
              <p class="lab-notice">{notice}</p>
            </div>"""
        for i, (_, prompt, notice) in enumerate(L["variants"]))
    return f"""<div class="lab" aria-labelledby="lab{n}-h">
          <div class="lab-head">
            <p class="panel-k">Relational lab</p>
            <h3 id="lab{n}-h">{L['title']}</h3>
            <p class="lab-q">The same starting point, three ways of relating. Try them out loud or on paper with another person, then compare.</p>
          </div>
          <div class="lab-tabs" role="tablist" aria-label="{L['title']}">{tabs}</div>
          {panels}
          <label class="lab-reflect" for="reflect-{n}"><strong>Reflect.</strong> {L['reflect']}</label>
          <textarea id="reflect-{n}" class="reflect" data-module="{n}" data-question="{L['reflect']}" rows="4"></textarea>
          <div class="lab-actions">
            <button type="button" class="btn-copy" data-copy="reflect-{n}">Copy my reflection</button>
            <span class="lab-private">Stays on this page. Nothing is saved or sent anywhere.</span>
          </div>
          <p class="lab-note">{LAB_NOTE}</p>
        </div>"""


def m3_extra():
    rows = "".join(f"<tr><th scope=\"row\">{a}</th><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in RESONANCE)
    claims = "".join(f"<li><strong>{a}</strong> <span>{b}</span><em>{c}</em></li>" for a, b, c in FOUR_CLAIMS)
    return f"""<div class="resonance">
          <h3>Feels right, or is right?</h3>
          <p>Your coherence is about <em>you</em> lining up. But an answer can sound coherent and still be wrong, and a conversation can feel deep without the other side understanding you. These four are worth keeping apart:</p>
          <div class="table-scroll"><table class="res-table">
            <thead><tr><th scope="col">What you experience</th><th scope="col">In plain words</th><th scope="col">Doesn’t prove</th><th scope="col">Because…</th></tr></thead>
            <tbody>{rows}</tbody></table></div>
          <p>None of this makes the experience less valuable. It helps you enjoy it without giving away your own judgement. One more habit: when someone, or something, tells you about AI, ask which kind of statement it is.</p>
          <ul class="claims">{claims}</ul>
        </div>"""


def m5_extra():
    return f"""<div class="leaving">
          <p class="panel-k">The last lesson</p>
          <h3>{LEAVING['title']}</h3>
          {''.join(f'<p>{p}</p>' for p in LEAVING['plain'])}
          <ul>{''.join(f'<li>{x}</li>' for x in LEAVING['practices'])}</ul>
        </div>"""


def deeper(m):
    stage, aim = STAGES[m["n"]]
    return f"""<details class="deeper"><summary>Go deeper</summary>
          <p><strong>{stage}</strong> · the deeper aim of this module is <em>{aim.lower()}</em>.</p>
          {ul(m['teacher']['deeper'])}</details>"""

def web_module(m):
    n = m["n"]
    if m["video"] and (DOCS / "media" / "relating-intelligently" / f'{m["video"]}.mp4').exists():
        film = f"""<figure class="film">
          <video controls preload="none" playsinline poster="{MEDIA}/{m['video']}-poster.jpg">
            <source src="{MEDIA}/{m['video']}.mp4" type="video/mp4">
            Your browser can’t play this film. <a href="{MEDIA}/{m['video']}.mp4">Download it instead</a>.
          </video>
          <figcaption>Film · {m['duration']} · captions on screen · presented by Kirstin’s AI avatar (<a href="#who">why?</a>)</figcaption>
          {transcript(n)}
        </figure>"""
    else:
        film = f"""<figure class="film film-soon">
          <div class="soon-card">{logo('soon-mark')}<p class="soon-k">Film coming soon</p><p class="soon-q">{m['big_idea']}</p></div>
          <figcaption>Everything you need for this module is below.</figcaption>
        </figure>"""
    words = "".join(f"<dt>{w}</dt><dd>{d}</dd>" for w, d in m["words"])
    return f"""
  <section class="module" id="module-{n}" aria-labelledby="m{n}-title">
    <div class="wrap">
      <div class="module-head">
        <div class="module-meta">
          <p class="kicker">Module {n} of 5 · {STAGES[n][0]}</p>
          <h2 id="m{n}-title">{m['title']}</h2>
          <p class="tagline">{m['tagline']}</p>
          <p class="big-idea">{m['big_idea']}</p>
          <p class="outcome"><span>By the end</span>{OUTCOMES[n]}</p>
        </div>
        {film}
      </div>

      <div class="module-body">
        <div class="plain">
          <h3>In plain words</h3>
          {''.join(f'<p>{p}</p>' for p in m['plain'])}
          {module_visual(m)}
        </div>
        {m3_extra() if n == 3 else ''}

        <div class="both">
          <div class="lens lens-people"><h3><span class="dot"></span>With people</h3><p>{m['people']}</p></div>
          <div class="lens lens-ai"><h3><span class="dot"></span>With AI</h3><p>{m['ai']}</p></div>
        </div>

        <div class="trio">
          <div class="panel try">
            <p class="panel-k">Try this</p>
            <h3>{m['try']['title']}</h3>
            {ol(m['try']['steps'])}
          </div>
          <div class="panel ask">
            <p class="panel-k">Ask yourself</p>
            {ul(m['ask'])}
          </div>
          <div class="panel words">
            <p class="panel-k">Words to keep</p>
            <dl>{words}</dl>
          </div>
        </div>
        {lab_html(n)}
        {m5_extra() if n == 5 else ''}
        {deeper(m)}
      </div>
    </div>
  </section>"""


def web_page():
    avatar_tx = "".join(f"<p>{x}</p>" for x in (HERE / "transcripts" / "avatar.txt").read_text(encoding="utf-8").split("\n\n") if x.strip())
    avatar_pts = "".join(f"<li>{x}</li>" for x in AVATAR["points"])
    bio_paras = "".join(f"<p>{x.format(book=BIO['book'][0])}</p>" for x in BIO["paras"])
    mods = "".join(web_module(m) for m in MODULES)
    pills = "".join(f'<a href="#module-{m["n"]}"><span>{m["n"]}</span>{m["title"]}</a>' for m in MODULES)
    further = "".join(
        f'<div class="further-card"><p class="who">{f["who"]}</p><h3>{f["title"]}</h3><p>{f["body"]}</p></div>'
        for f in FURTHER)
    links = "".join(f'<li><a href="{u}">{t}</a><span>{d}</span></li>' for t, u, d in FURTHER_LINKS)
    charter_items = "".join(f"<li><strong>{a}</strong><span>{b}</span></li>" for a, b in CHARTER)
    stages = "".join(f'<li><span class="st-n">0{n}</span><strong>{STAGES[n][0]}</strong><a href="#module-{n}">{m["title"]}</a></li>' for n, m in ((m["n"], m) for m in MODULES))
    closing = "".join(f"<p>{x}</p>" for x in CLOSING)
    prov = "".join(f"<p>{x}</p>" for x in PROVENANCE["paras"])
    refs = "".join(f'<li>{t} <a href="{u}">{lbl}</a></li>' if u else f"<li>{t}</li>" for t, u, lbl in PROVENANCE["refs"])
    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Relating Intelligently · a free course in Relational Intelligence · Learning5D</title>
  <meta name="description" content="Relating Intelligently: a free five-part course on how to think, feel and stay human, with people and with AI. Short films, plain-language lessons and printable guides for ages 11 to adult. Course 1 of the Relational Intelligence series from The Novacene.">
  <link rel="canonical" href="https://learning5d.com/courses/relational-intelligence.html">
  <meta property="og:title" content="Relating Intelligently · a free course">
  <meta property="og:description" content="How to think, feel and stay human, with people and with AI. Five short films, free guides, ages 11 to adult.">
  <meta property="og:image" content="https://learning5d.com/media/relating-intelligently/module-1-poster.jpg">
  <link rel="stylesheet" href="../styles.css">
  <link rel="stylesheet" href="relating-intelligently.css?v={COURSE['version']}.1">
  <link rel="icon" type="image/svg+xml" href="../assets/novacene-logo.svg">
</head>
<body class="ri">

<a class="skip" href="#start">Skip to the course</a>

<header class="site-header">
  <div class="wrap">
    <span class="brand"><a href="https://thenovacene.com/" aria-label="The Novacene"><img src="../assets/novacene-logo.svg" alt="The Novacene" class="brand-logo"></a><a class="brand-name" href="../index.html">Learning<span class="fived">5D</span></a></span>
    <nav class="site-nav">
      <a href="../index.html#curriculum">Curriculum</a>
      <a href="../labs.html" class="hide-sm">Learning Labs</a>
      <a href="../index.html#licensing" class="btn btn-accent">Licence for your school</a>
    </nav>
  </div>
</header>

<main>
  <section class="ri-hero">
    <div class="wrap ri-hero-grid">
      <div>
        <a class="crumb" href="../index.html#curriculum">← All curriculum</a>
        <p class="kicker">{COURSE['series']} · Course {COURSE['course_no']} · Free</p>
        <h1>{COURSE['title']}</h1>
        <p class="sub">{COURSE['subtitle']}</p>
        <p class="lede">Five short films, five simple lessons and five hands-on labs about the oldest skill there is, now more important than ever: how we relate. To each other, to ourselves, and to the machines that are learning to talk back.</p>
        <div class="hero-actions">
          <a class="btn btn-accent" href="#start">Start the course</a>
          <a class="btn btn-ghost" href="#guides">Free guides for teachers</a>
        </div>
        <ul class="facts">
          <li><strong>Free</strong>, for ever</li>
          <li>Ages <strong>11 to adult</strong></li>
          <li>Five films, about <strong>3 minutes</strong> each</li>
          <li>Just <strong>a pen, paper and another person</strong></li>
        </ul>
      </div>
      <div class="hero-art">{BETWEEN_SVG}</div>
    </div>
  </section>

  <section class="ri-intro" id="start">
    <div class="wrap intro-grid">
      <div>
        <h2>What is Relational Intelligence?</h2>
        <p>It’s the intelligence that lives <em>between</em> us. It’s how well we listen, ask, notice, care and decide together. It helps you be a good friend, a good classmate, a good colleague. And it turns out to be exactly what you need when you talk to an AI.</p>
        <p>This course doesn’t teach you how to use any particular app. Apps change every month. It teaches the human skills underneath, the ones that will still matter when today’s technology is long gone.</p>
      </div>
      <div class="ways">
        <h3>Three ways to take it</h3>
        <div class="way"><span class="way-n">1</span><div><h4>On your own</h4><p>Watch a film, read the plain words, try the activity. One module a day, or all at once.</p></div></div>
        <div class="way"><span class="way-n">2</span><div><h4>Together at home</h4><p>Watch with someone older or younger than you. The questions work just as well at 11 as at 55, and best of all when you swap answers.</p></div></div>
        <div class="way"><span class="way-n">3</span><div><h4>In a class or group</h4><p>Use the free Teacher Guide and Lesson Plans: one or two 45–60 minute sessions per module, ideal for PSHE, citizenship, digital literacy or staff CPD.</p></div></div>
      </div>
    </div>
  </section>

  <section class="who" id="who" aria-labelledby="who-h">
    <div class="wrap">
      <p class="kicker">Start here</p>
      <h2 id="who-h">Who’s talking to you?</h2>
      <div class="who-grid">
        <div class="who-film">
          <p class="who-lead">{AVATAR['lead']}</p>
          <figure class="film">
            <video controls preload="none" playsinline poster="{AVATAR['video']}-poster.jpg">
              <source src="{AVATAR['video']}.mp4" type="video/mp4">
              Your browser can’t play this film. <a href="{AVATAR['video']}.mp4">Download it instead</a>.
            </video>
            <figcaption>Film · {AVATAR['duration']} · captions on screen · <a href="{AVATAR['page']}">AI, synthetic media and consent</a></figcaption>
            <details class="transcript"><summary>Read the transcript</summary>{avatar_tx}</details>
          </figure>
          <p class="oxford-talk" style="margin-top:12px;padding:12px 16px;border:1px solid var(--line);border-radius:12px;font-size:.92rem;"><strong>The real me:</strong> <a href="https://www.youtube.com/watch?v=pbHW7HeiANY" rel="noopener">watch my original Oxford talk on YouTube</a>, the recording of the embodied human this likeness was made from. <span style="color:var(--ink-soft);">This opens YouTube, which sets its own cookies.</span></p>
          <ul class="who-points">{avatar_pts}</ul>
        </div>
        <aside class="bio" aria-labelledby="bio-h">
          <p class="panel-k">About the author</p>
          <figure class="bio-fig"><img class="bio-photo" src="{BIO['photo']}" alt="Kirstin Stevens, smiling, with short grey-brown wavy hair" width="240" height="240"><figcaption>{BIO['photo_note']}</figcaption></figure>
          <h3 id="bio-h">{BIO['name']}</h3>
          <p class="bio-role">{BIO['role']}</p>
          {bio_paras}
          <p class="bio-links"><a href="{BIO['linkedin']}" rel="noopener">Kirstin on LinkedIn</a> · <a href="{BIO['book'][1]}" rel="noopener">The Dream of Eve and the Child Called Deux</a></p>
        </aside>
      </div>
    </div>
  </section>

  <section class="charter-sec" id="charter" aria-labelledby="charter-h">
    <div class="wrap">
      <p class="kicker">Before you begin</p>
      <h2 id="charter-h">The Learner’s Charter</h2>
      <p class="principle">{PRINCIPLE[0]}</p>
      <p class="section-lede">{PRINCIPLE[1]} These seven freedoms come with you into every module, with people and with machines.</p>
      <ol class="charter-list">{charter_items}</ol>
    </div>
  </section>

  <section class="journey" aria-label="The five stages of the course">
    <div class="wrap"><ol class="stages">{stages}</ol></div>
  </section>

  <nav class="module-nav" aria-label="Modules">
    <div class="wrap">{pills}</div>
  </nav>
{mods}

  <section class="closing" aria-label="Closing words">
    <div class="wrap"><blockquote>{closing}</blockquote></div>
  </section>

  <section class="journal-export" id="my-reflections">
    <div class="wrap jx">
      <div>
        <h2>Keep your reflections</h2>
        <p>Anything you wrote in the labs is only in this browser tab. Nothing is saved or sent anywhere, so if you want to keep it, download it now as a simple text file.</p>
      </div>
      <div class="jx-actions">
        <button type="button" class="btn btn-accent" id="download-reflections">Download my reflections</button>
        <p class="jx-status" id="jx-status" role="status"></p>
      </div>
    </div>
  </section>

  <section class="further" id="further">
    <div class="wrap">
      <p class="kicker">When you’re ready</p>
      <h2>Take this further</h2>
      <p class="section-lede">Four challenges for after the course: small enough to start today, deep enough to keep going.</p>
      <div class="further-grid">{further}</div>
      <div class="further-links">
        <h3>Keep exploring</h3>
        <ul>{links}</ul>
      </div>
    </div>
  </section>

  <section class="guides" id="guides">
    <div class="wrap">
      <h2>Free printable guides</h2>
      <p class="section-lede">Beautifully laid out, ready to print in A4, and free to use, adapt and share in your setting.</p>
      <div class="guide-grid">
        <a class="guide" href="{DL}/{PDFS['guide']}" download>
          <span class="g-k">For teachers and facilitators</span><h3>Teacher Guide</h3>
          <p>The why and the how: aims, timings, delivery tips and deeper questions for every module, plus guidance on creating a safe space.</p>
          <span class="g-dl">Download PDF</span></a>
        <a class="guide" href="{DL}/{PDFS['plans']}" download>
          <span class="g-k">For teachers and facilitators</span><h3>Lesson Plans</h3>
          <p>Step-by-step plans with a spoken introduction for each lesson, timed activities and an extension task.</p>
          <span class="g-dl">Download PDF</span></a>
        <a class="guide" href="{DL}/{PDFS['journal']}" download>
          <span class="g-k">For learners of any age</span><h3>Learner Journal</h3>
          <p>A page for every module to write, draw and think, ending with your own Relating Charter.</p>
          <span class="g-dl">Download PDF</span></a>
      </div>
    </div>
  </section>

  <section class="series">
    <div class="wrap series-band">
      <div>
        <p class="kicker">The {COURSE['series']} series</p>
        <h2>{COURSE['series_line']}</h2>
        <p>Relating Intelligently is the first course in a new series from The Novacene. Each course takes one human skill and shows how it helps us thrive, with each other and alongside AI. More courses are on the way.</p>
      </div>
      <div class="series-cta">
        <a class="btn btn-accent" href="mailto:hello@thenovacene.com?subject=Relational%20Intelligence%20series">Hear about the next course</a>
        <a class="btn btn-light" href="mailto:hello@thenovacene.com?subject=Relating%20Intelligently%20licensing%20enquiry">Bring it to your school</a>
      </div>
    </div>
    <div class="wrap provenance" id="about">
      <h2>About this course</h2>
      <p class="version">Version {COURSE['version']} · published {COURSE['published']}</p>
      {prov}
      <h3>References</h3>
      <ol class="refs">{refs}</ol>
    </div>
    <div class="wrap licence">
      <p><strong>Licence.</strong> Shared under {COURSE['licence']}: use, adapt, remix and translate freely in your setting, with credit, but not for resale. Please credit: <em>“{COURSE['attribution']}”</em>.</p>
    </div>
  </section>
</main>

<footer class="site-footer">
  <div class="wrap">
    <div class="legal">
      <p>© The Novacene · Verse-al Learning Labs · <a href="../index.html">learning5d.com</a> · <a href="../ai-and-synthetic-media.html">AI and synthetic media</a> · <a href="../privacy.html">Privacy</a></p>
    </div>
  </div>
</footer>

<script src="relating-intelligently.js?v={COURSE['version']}" defer></script>
</body>
</html>
"""


# ---------------------------------------------------------------- print docs
PRINT_CSS = (HERE / "print.css").read_text(encoding="utf-8")


def print_doc(title, body, kind):
    fonts = (DOCS / "fonts").as_uri()
    css = PRINT_CSS.replace("FONTS/", fonts + "/")
    return f"""<!DOCTYPE html><html lang="en-GB"><head><meta charset="utf-8">
<title>{title}</title><style>{css}</style></head>
<body class="{kind}">{body}</body></html>"""


def cover(label, blurb):
    return f"""<section class="cover">
  <div class="cover-top">{logo('cover-mark')}<span>The Novacene · Learning5D</span></div>
  <div class="cover-mid">
    <p class="c-series">{COURSE['series']} · Course {COURSE['course_no']}</p>
    <h1>{COURSE['title']}</h1>
    <p class="c-sub">{COURSE['subtitle']}</p>
    <p class="c-label">{label}</p>
  </div>
  <div class="cover-art">{BETWEEN_SVG}</div>
  <div class="cover-foot"><p>{blurb}</p><p class="fine">learning5d.com · Free to use under {COURSE['licence']}</p></div>
</section>"""


def contents(entries):
    rows = "".join(f'<li><span class="cn">{a}</span><span class="ct">{b}</span></li>' for a, b in entries)
    return f'<ol class="contents">{rows}</ol>'


def module_opener(m, label):
    return f"""<header class="m-open">
  <p class="m-k">Module {m['n']} · {label}</p>
  <h2>{m['title']}</h2>
  <p class="m-tag">{m['tagline']}</p>
  <p class="m-big">{m['big_idea']}</p>
</header>"""


def p_charter(heading="The Learner’s Charter", kicker="Before Module 1"):
    rows = "".join(f'<li><strong>{a}</strong><span>{b}</span></li>' for a, b in CHARTER)
    return f"""<section class="page">
  <p class="m-k">{kicker}</p>
  <h2 class="sec">{heading}</h2>
  <p class="principle">{PRINCIPLE[0]}</p>
  <p class="lead">{PRINCIPLE[1]} These seven freedoms come with learners into every module, with people and with machines.</p>
  <ol class="charter-list">{rows}</ol>
  REST
</section>"""


def p_resonance():
    return ("<h3>Feels right, or is right?</h3>" +
            table(["Experience", "In plain words", "Doesn’t necessarily establish"], [(a, b, c) for a, b, c, d in RESONANCE]) +
            "<p class=\"small\">Help learners name which kind of statement they are hearing about AI:</p>" +
            table(["Kind of statement", "What it is", "Example"], FOUR_CLAIMS))


def p_leaving():
    return f'''<div class="box leave"><p class="who">The last lesson</p><h3>{LEAVING['title']}</h3>{''.join(f'<p>{x}</p>' for x in LEAVING['plain'])}{ul(LEAVING['practices'])}</div>'''


def p_closing():
    return '<blockquote class="closing">' + "".join(f"<p>{x}</p>" for x in CLOSING) + "</blockquote>"


def p_lab(n):
    L = LABS[n]
    rows = [(a, f"“{b}”", c) for a, b, c in L["variants"]]
    return f'''<div class="box lab"><p class="who">Relational lab</p><h3>{L['title']}</h3>{table(['Pattern', 'Prompt', 'Notice'], rows)}<p class="small"><strong>Reflect:</strong> {L['reflect']} {LAB_NOTE}</p></div>'''


def p_provenance():
    refs = "".join(f"<li>{t} {lbl}</li>" for t, u, lbl in PROVENANCE["refs"])
    return f'''<h3>About this course · version {COURSE['version']}, {COURSE['published']}</h3>{''.join(f'<p>{x}</p>' for x in PROVENANCE['paras'])}<p class="small"><strong>References</strong></p><ol class="small">{refs}</ol>'''


def guide_doc():
    intro = f"""
<section class="page">
  <h2 class="sec">Welcome</h2>
  <p class="lead">This isn’t a tech course. It’s a human one.</p>
  <p>Relating Intelligently helps people understand intelligence not as a score or a robot thing, but as something deeper: the way we see, respond, connect and grow, with people and now with machines. It is the first course in the {COURSE['series']} series: <em>{COURSE['series_line'].lower()}</em>.</p>
  <p>Every idea in the course works in two directions. Asking a good question, staying grounded, reading a symbol, respecting consent: these are the skills of a good friend, and they are the same skills that keep us wise and safe with AI. Each module shows both sides.</p>
  <div class="cols2">
    <div class="box"><h3>Who it’s for</h3>{ul(['Learners from age 11 to adult, including mixed-age groups and families','PSHE, citizenship, RSHE, computing and digital literacy lessons','Tutor time, youth programmes and online classrooms','Staff CPD on relational pedagogy and AI'])}</div>
    <div class="box"><h3>What you need</h3>{ul(['A screen to play the five short films (about 3 minutes each, captions on screen)','Paper, or the free Learner Journal','No AI accounts, no coding, no prior knowledge','Optional: an AI tool for teacher-led demonstrations'])}</div>
  </div>
  <h3>The course at a glance</h3>
  <p class="small">Each module takes one or two lessons of 45–60 minutes. The films and plain-language summaries are free at <strong>learning5d.com</strong>.</p>
  {table(['', 'Module', 'The big idea'], [(f'<span class="n">{m["n"]}</span>', f'<strong>{m["title"]}</strong>', m['big_idea']) for m in MODULES], 'glance')}
</section>
<section class="page">
  <h2 class="sec">Creating a safe space</h2>
  <p>Relating Intelligently asks learners to notice feelings, share meaning and talk about boundaries. A few habits make that safe for everyone.</p>
  <div class="cols2">
    <div class="box soft"><h3>Choice, always</h3><p>Every reflection can stay private. Every grounding activity is optional. “I’d rather not” is a complete answer.</p></div>
    <div class="box soft"><h3>Curiosity over correction</h3><p>Use “I wonder…” language. Thank unexpected answers. You are modelling how to stay human in the face of complexity, not delivering right answers.</p></div>
    <div class="box soft"><h3>Awareness, not therapy</h3><p>This course builds noticing and language. If a learner discloses something worrying, follow your setting’s safeguarding procedures.</p></div>
    <div class="box soft"><h3>AI, carefully</h3><p>Live AI activities are optional and teacher-led. Check your setting’s AI policy and each tool’s age requirements; many need users to be 13, 16 or 18 or over. Never put learners’ personal information into an AI tool.</p></div>
  </div>
  <h3>Mixed ages, one conversation</h3>
  <p>The language in the films and summaries is written to be read by an 11-year-old and still be worth reading at 55. If you are running the course with families or across generations, let the youngest person answer first. Swapping answers across ages is often where the best insight happens.</p>
  <h3>Ways to run it</h3>
  {table(['Setting', 'Suggested shape'], [('Classroom', 'Five weeks, one module a week, using the Lesson Plans.'), ('Tutor time', 'Ten short sessions: film and discussion one day, activity the next.'), ('Home or family', 'One module per evening. Watch together, then each answer the Ask yourself questions.'), ('Staff CPD', 'All five films in one session, then the Take this further challenges as a team.')], 'kt')}
</section>""" + p_charter().replace("REST", "<h3>Opening the course (10–15 minutes)</h3><p>Before Module 1, read the charter together. Ask learners which freedom surprises them, which one they already use with friends, and which one feels hardest with apps and AI. Return to it at the start of each module.</p><div class=\"keep\"><h3>The journey</h3>" + table(["", "Stage", "Module", "Deeper aim"], [(f'<span class="n">{m["n"]}</span>', STAGES[m["n"]][0], m["title"], STAGES[m["n"]][1]) for m in MODULES], "glance") + "</div>")
    mods = ""
    for m in MODULES:
        t = m["teacher"]
        key = ""
        if "key_table" in t:
            key = "<h3>Key concepts</h3>" + table(*t["key_table"])
        if "key_text" in t:
            key = f'<h3>Key concept</h3><div class="keyidea">{t["key_text"]}</div>'
        if "four" in m:
            key = "<h3>The four kinds of intelligence</h3>" + table(["Kind", "What it is", "Examples"], m["four"])
        quote = ""
        if "quote" in t:
            q, src = t["quote"]
            quote = f'<h3>Key quote to explore</h3><blockquote><p>“{q}”</p><cite>{src}</cite></blockquote><p class="small">{t["quote_note"]}</p>'
        flow = "".join(f'<li><span class="fl-t">{mins} min</span><div><strong>{h}</strong><p>{d}</p></div></li>' for h, mins, d in t["flow"])
        tips = "".join(f"<li><strong>{a}</strong> {b}</li>" for a, b in t["tips"])
        mods += f"""
<section class="page module-page">
  {module_opener(m, 'Teacher Guide')}
  <p class="lead">{t['overview']}</p>
  <div class="cols2">
    <div class="box"><h3>Learners will</h3>{ul(t['objectives'])}</div>
    <div class="box"><h3>Before the lesson</h3>{ul(t['before'])}</div>
  </div>
  {key}
  {quote}
  <div class="both-print">
    <div class="lp"><h4>With people</h4><p>{m['people']}</p></div>
    <div class="la"><h4>With AI</h4><p>{m['ai']}</p></div>
  </div>
  {p_resonance() if m['n'] == 3 else ''}
  <h3>Suggested lesson flow · 45–60 minutes</h3>
  <ol class="flow">{flow}</ol>
  {p_lab(m['n'])}
  {p_leaving() if m['n'] == 5 else ''}
  <div class="cols2">
    <div class="box"><h3>Tips for delivery</h3><ul class="tips">{tips}</ul></div>
    <div class="box soft"><h3>Questions for deeper discussion</h3>{ul(t['deeper'])}</div>
  </div>
</section>"""
    further = "".join(f'<div class="box soft"><p class="who">{f["who"]}</p><h3>{f["title"]}</h3><p>{f["body"]}</p></div>' for f in FURTHER)
    links = "".join(f"<li><strong>{t}</strong> · {d}</li>" for t, u, d in FURTHER_LINKS)
    gl = "".join(f"<dt>{w}</dt><dd>{d}</dd>" for w, d in GLOSSARY)
    end = f"""
<section class="page">
  <h2 class="sec">Take this further</h2>
  <p>Four challenges for after the course, for learners, families and staff teams alike.</p>
  <div class="cols2">{further}</div>
  <h3>Keep exploring</h3>{ul([l for l in [f"<strong>{t}</strong> · {d}" for t, u, d in FURTHER_LINKS]])}
</section>
<section class="page">
  <h2 class="sec">Words to keep</h2>
  <dl class="glossary">{gl}</dl>
</section>
<section class="page">
  <h2 class="sec">Closing words</h2>
  {p_closing()}
  <div class="colophon">
    {logo('col-mark')}
    {p_provenance()}
    <p><strong>{COURSE['title']}</strong> is Course {COURSE['course_no']} of the {COURSE['series']} series from The Novacene. Films, summaries and these guides are free at <strong>learning5d.com</strong>.</p>
    <p>Shared under {COURSE['licence']}. Use, adapt, remix and translate freely in your setting, with credit, but not for resale. Please credit: <em>“{COURSE['attribution']}”</em>.</p>
    <p>To licence Relating Intelligently for whole-school use, with staff training and a customised Strengths Map for your learners, write to <strong>hello@thenovacene.com</strong>.</p>
  </div>
</section>"""
    toc = contents([("Welcome", "What the course is, who it’s for"), ("Creating a safe space", "Choice, curiosity and care"), ("Learner’s Charter", "Seven freedoms, and the five-stage journey")] +
                   [(f"Module {m['n']}", m['title']) for m in MODULES] +
                   [("Take this further", "Challenges and links"), ("Words to keep", "Glossary"), ("Closing words", "About this course, references and licence")])
    body = cover("Teacher Guide", "Aims, timings, delivery tips and deeper questions for all five modules.") + \
        f'<section class="page"><h2 class="sec">Contents</h2>{toc}</section>' + intro + mods + end
    return print_doc("Relating Intelligently · Teacher Guide", body, "guide")


def plans_doc():
    mods = ""
    for m in MODULES:
        L = m["lesson"]
        steps = ""
        for title, time, paras in L["steps"]:
            steps += f'<div class="step"><div class="step-h"><h3>{title}</h3><span class="time">{time}</span></div>{"".join(f"<p>{p}</p>" for p in paras)}</div>'
        mods += f"""
<section class="page module-page">
  {module_opener(m, 'Lesson Plan')}
  <p class="small">Length: 1–2 lessons, 45–60 minutes each</p>
  <div class="box"><h3>Learning outcomes</h3><p class="small">By the end of this module, learners will be able to:</p>{ul(L['outcomes'])}</div>
  <h3>Your introduction</h3>
  <p class="small">Read aloud, or put it in your own words.</p>
  <blockquote class="script"><p>{L['script']}</p></blockquote>
  {module_visual(m)}
  {steps}
  {p_lab(m['n'])}
  <div class="box soft"><h3>Extension or homework</h3><p>{L['extension']}</p></div>
</section>"""
    toc = contents([("Lesson 0", "The Learner’s Charter")] + [(f"Module {m['n']}", f"{m['title']} · <em>{m['tagline']}</em>") for m in MODULES])
    body = cover("Lesson Plans", "Five ready-to-teach lessons with spoken introductions, timed activities and extension tasks.") + \
        f'<section class="page"><h2 class="sec">Contents</h2>{toc}<div class="box soft" style="margin-top:12mm"><h3>Before you start</h3><p>Each lesson includes the short film for its module (free at learning5d.com, captions on screen). All reflections can stay private, and all grounding activities are optional. Live AI activities are teacher-led and optional: check your setting’s AI policy and each tool’s age requirements first.</p></div></section>' + p_charter("Lesson 0 · The Learner’s Charter", "Opening the course · 10–15 minutes").replace("REST", "<h3>How to run it</h3><ol><li>Read the principle aloud: <em>connection is not entitlement to context</em>. Ask what it might mean with a friend, and with an app.</li><li>Read the seven freedoms together. Learners star the one that surprises them most.</li><li>Pairs: which freedom do you already use with people? Which feels hardest with technology?</li><li>Tell learners you’ll come back to the charter at the start of every module.</li></ol>") + mods
    return print_doc("Relating Intelligently · Lesson Plans", body, "plans")


def journal_doc():
    pages = ""
    for m in MODULES:
        pages += f"""
<section class="page module-page j">
  {module_opener(m, 'Learner Journal')}
  <div class="j-two">
    <div class="lp"><h4>With people</h4><p>{m['people']}</p></div>
    <div class="la"><h4>With AI</h4><p>{m['ai']}</p></div>
  </div>
  <div class="j-box"><h3>Try this: {m['try']['title']}</h3>{ol(m['try']['steps'])}<div class="lines l6"></div></div>
  <div class="j-box"><h3>{m['ask'][0]}</h3><div class="lines l4"></div></div>
  <div class="j-p2">
    <p class="m-k">Module {m['n']} · keep going</p>
    <div class="j-box"><h3>{m['ask'][1]}</h3><div class="lines l6b"></div></div>
    <div class="j-box draw"><h3>Draw it, map it, or doodle it</h3><p class="small">A picture, a symbol, a mind map: whatever helps you think.</p></div>
  </div>
</section>"""
    charter = f"""
<section class="page j charter">
  <p class="m-k">Bringing it together</p>
  <h2>My Relating Charter</h2>
  <p class="m-tag">How I want to relate, with people and with machines.</p>
  {''.join(f'<div class="j-box"><h3>{s}</h3><div class="lines l2"></div></div>' for s in [
      'I am intelligent in ways that school doesn’t always measure, like…',
      'The kind of questions I want to be known for are…',
      'When things get loud, I remember that I…',
      'If I were a symbol, I’d be…',
      'When I ask, I will remember that…',
      'Something I’m free to keep to myself, change, or leave is…',
  ])}
  <div class="sign"><span>Signed</span><span>Date</span></div>
  {p_closing()}
</section>"""
    gl = "".join(f"<dt>{w}</dt><dd>{d}</dd>" for w, d in GLOSSARY)
    body = cover("Learner Journal", "A page for every module to write, draw and think. This journal belongs to:<span class='owner'></span>") + \
        f"""<section class="page j">
  <h2 class="sec">How to use this journal</h2>
  <p class="lead">There are no wrong answers in here. This is your space.</p>
  {ul(['Watch each film at <strong>learning5d.com</strong>. They’re about 3 minutes long.', 'Then turn to that module’s page. Write, draw, or just think.', 'You don’t have to show anyone. If you want to share, share.', 'At the end, bring your best sentences together into your own Relating Charter.'])}
  <h3>Words to keep</h3><dl class="glossary">{gl}</dl>
</section>""" + p_charter("My Learner’s Charter", "Before you begin").replace("REST", "<p class=\"small\">Which one matters most to you? Circle it.</p>") + pages + charter
    return print_doc("Relating Intelligently · Learner Journal", body, "journal")


CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/opt/pw-browsers/chromium",
    shutil.which("chromium") or "", shutil.which("google-chrome") or "",
]


def to_pdf(html_path, pdf_path):
    chrome = next(c for c in CHROME_CANDIDATES if c and pathlib.Path(c).exists())
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    "--allow-file-access-from-files", f"--print-to-pdf={pdf_path}", html_path.as_uri()],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def main():
    (DOCS / "courses" / "relational-intelligence.html").write_text(web_page(), encoding="utf-8")
    OUT.mkdir(exist_ok=True)
    docs = {"guide": guide_doc(), "plans": plans_doc(), "journal": journal_doc()}
    for k, html in docs.items():
        (OUT / f"{k}.html").write_text(html, encoding="utf-8")
    if "--pdf" in sys.argv:
        DL_DIR.mkdir(parents=True, exist_ok=True)
        for k in docs:
            to_pdf(OUT / f"{k}.html", DL_DIR / PDFS[k])
    print("built")


if __name__ == "__main__":
    main()
