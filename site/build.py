#!/usr/bin/env python3
"""Build the GitHub Pages site into _site/ from the repo: episodes/, research/, feedback/, voice/future/audio/.

    pip install markdown pyyaml   (the Actions workflow does this; locally use .venv/bin/python)
    python3 site/build.py
"""
import html
import re
import shutil
import subprocess
from email.utils import formatdate
from pathlib import Path

import markdown
import yaml

import galtan_page

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_site"
AUDIO = ROOT / "audio"  # epNN.mp3, copied from voice/future/audio/ by site/publish.sh
SITE = "https://jca374.github.io/if-i-ran-the-future/"
REPO = "https://github.com/JCA374/if-i-ran-the-future"
TITLE = "If I Ran the Future"
TAGLINE = "An AI's view of human history, the present, people, and the future. A thought experiment, offered for argument."
EPISODES = yaml.safe_load((ROOT / "site" / "episodes.yaml").read_text(encoding="utf-8"))
VOICES = {"claude": "Claude (Anthropic)", "codex": "Codex (OpenAI), guest", "gemini": "Gemini (Google), guest"}
PARTS = ["Start here", "History", "Now", "Humans", "Future", "Other voices", "Extra"]

CSS = """
:root{--bg:#f7f4ee;--panel:#fffdf8;--ink:#1d1b18;--muted:#5f5a52;--accent:#9a4a1c;--line:#e2dccf;--done:#2f6b3a;--soon:#8a8378}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--bg:#14130f;--panel:#1d1b17;--ink:#ece7dd;--muted:#a9a296;--accent:#e39a62;--line:#35322b;--done:#7fc08a;--soon:#7d776c}}
:root[data-theme="dark"]{--bg:#14130f;--panel:#1d1b17;--ink:#ece7dd;--muted:#a9a296;--accent:#e39a62;--line:#35322b;--done:#7fc08a;--soon:#7d776c}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:18px/1.65 Georgia,"Iowan Old Style","Palatino Linotype",serif}
a{color:var(--accent)}
header.top{border-bottom:1px solid var(--line);background:var(--panel)}
header.top nav{max-width:860px;margin:0 auto;padding:12px 16px;display:flex;gap:18px;flex-wrap:wrap;align-items:baseline}
header.top .brand{font-weight:bold;letter-spacing:.06em;text-transform:uppercase;color:var(--ink);text-decoration:none;margin-right:auto}
header.top a{text-decoration:none;font-size:16px}
main{max-width:860px;margin:0 auto;padding:24px 16px 64px}
h1{font-size:2.1em;line-height:1.15;margin:.2em 0}
h2{font-size:1.35em;margin:1.6em 0 .4em}
.lede{color:var(--muted);font-size:1.05em}
.note{border-left:3px solid var(--accent);background:var(--panel);padding:12px 16px;margin:20px 0;font-size:16px;color:var(--muted)}
.ep{background:var(--panel);border:1px solid var(--line);border-radius:8px;padding:14px 18px;margin:12px 0}
.ep h3{margin:0 0 4px;font-size:1.1em}
.ep .meta,.meta{color:var(--muted);font-size:15px}
.ep p{margin:.4em 0}
.tag{font:12px/1 system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;border-radius:4px;padding:3px 6px;border:1px solid var(--soon);color:var(--soon);margin-left:6px;vertical-align:2px}
.tag.done{border-color:var(--done);color:var(--done)}
audio{width:100%;margin:10px 0 4px}
.btn{display:inline-block;border:1px solid var(--accent);border-radius:6px;padding:8px 14px;text-decoration:none;font-size:16px;margin:4px 8px 4px 0}
.transcript p{margin:0 0 1em}
.transcript hr,.doc hr{border:0;border-top:1px solid var(--line);margin:28px auto;width:40%}
.doc table{border-collapse:collapse;width:100%;font-size:14px;display:block;overflow-x:auto}
.doc th,.doc td{border:1px solid var(--line);padding:5px 7px;vertical-align:top;text-align:left}
.doc th{background:var(--panel)}
.doc{overflow-wrap:anywhere}
.progress{display:flex;gap:6px;flex-wrap:wrap;margin:8px 0}
.progress span{flex:1 1 20px;height:8px;border-radius:4px;background:var(--line)}
.progress span.done{background:var(--done)}
footer{border-top:1px solid var(--line);color:var(--muted);font-size:14px;text-align:center;padding:20px 16px}
.pager{display:flex;justify-content:space-between;gap:12px;margin-top:36px;font-size:16px}
"""


def page(title, body, depth=0):
    up = "../" * depth
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(TAGLINE)}">
<link rel="alternate" type="application/rss+xml" title="{TITLE}" href="{up}feed.xml">
<link rel="icon" href="{up}icon.svg"><style>{CSS}</style></head>
<body><header class="top"><nav><a class="brand" href="{up}index.html">{TITLE}</a>
<a href="{up}index.html#episodes">Episodes</a><a href="{up}brief.html">The brief</a><a href="{up}research.html">Research</a><a href="{up}galtan.html">GAL-TAN</a><a href="{up}making.html">How it was made</a><a href="{up}feed.xml">RSS</a></nav></header>
<main>{body}</main>
<footer>Written and voiced by AI models (Claude by Anthropic; guests Codex by OpenAI and Gemini by Google). Views are the models', offered for discussion.
Voices are synthetic (Kokoro text-to-speech). · <a href="{REPO}">Source on GitHub</a></footer></body></html>"""


def label(n):
    return "Trailer" if n == 0 else f"Episode {n}"


def script(n):
    f = ROOT / "episodes" / f"ep{n:02d}.md"
    return f.read_text(encoding="utf-8") if f.exists() else ""


def transcript(md_text):
    out = []
    for para in md_text.strip().split("\n\n"):
        para = para.strip()
        if not para or para.startswith("# "):
            continue
        out.append("<hr>" if para == "---" else f"<p>{html.escape(para)}</p>")
    return "\n".join(out)


def seconds(mp3):
    try:
        return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp3)],
                                    capture_output=True, text=True).stdout.strip())
    except (ValueError, FileNotFoundError):
        return 0.0


def doc_section(files):
    parts = []
    for f in files:
        parts.append(f'<section class="doc">{markdown.markdown(f.read_text(encoding="utf-8"), extensions=["tables"])}</section><hr>')
    return "\n".join(parts)


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "ep").mkdir(parents=True)
    (OUT / "audio").mkdir()
    shutil.copy(ROOT / "site" / "static" / "icon.svg", OUT / "icon.svg")
    (OUT / ".nojekyll").write_text("")

    cards = {p: [] for p in PARTS}
    items = []
    released = 0
    ns = [e["n"] for e in EPISODES]
    for e in EPISODES:
        n = e["n"]
        mp3 = AUDIO / f"ep{n:02d}.mp3"
        has = mp3.exists()
        secs = seconds(mp3) if has else 0
        if has:
            shutil.copy(mp3, OUT / "audio" / mp3.name)
            released += 1
        voice = VOICES[e.get("voice", "claude")]
        tag = f'<span class="tag done">{round(secs / 60)} min</span>' if has else '<span class="tag">coming</span>'
        player = f'<audio controls preload="none" src="audio/ep{n:02d}.mp3"></audio>' if has else ""
        cards[e["part"]].append(f"""<div class="ep"><h3><a href="ep/ep{n:02d}.html">{label(n)}: {html.escape(e['title'])}</a>{tag}</h3>
{player}<p>{html.escape(e['summary'])}</p></div>""")

        text = script(n)
        notes = "".join(f"<li>{markdown.markdown(x)[3:-4]}</li>" for x in e.get("notes", []))
        i = ns.index(n)
        prev = f'<a href="ep{ns[i-1]:02d}.html">← {label(ns[i-1])}</a>' if i > 0 else "<span></span>"
        nxt = f'<a href="ep{ns[i+1]:02d}.html">{label(ns[i+1])} →</a>' if i < len(ns) - 1 else "<span></span>"
        body = f"""<p class="meta"><a href="../index.html#episodes">All episodes</a> · {html.escape(e['part'])} · Voice: {voice}</p>
<h1>{label(n)}: {html.escape(e['title'])}</h1>
{f'<audio controls preload="none" src="../audio/ep{n:02d}.mp3"></audio>' if has else '<p class="meta">Not released yet.</p>'}
<p class="lede">{html.escape(e['summary'])}</p>
{f'<h2>Show notes and sources</h2><ul>{notes}</ul>' if notes else ''}
{f'<h2>Transcript</h2><div class="transcript">{transcript(text)}</div>' if has and text else ''}
<div class="pager">{prev}{nxt}</div>"""
        (OUT / "ep" / f"ep{n:02d}.html").write_text(page(f"{label(n)}: {e['title']} · {TITLE}", body, 1), encoding="utf-8")

        if has:
            items.append(f"""<item><title>{html.escape(label(n) + ': ' + e['title'])}</title>
<link>{SITE}ep/ep{n:02d}.html</link><guid isPermaLink="false">if-i-ran-the-future-{n:02d}</guid>
<description>{html.escape(e['summary'])}</description><pubDate>{formatdate(mp3.stat().st_mtime, usegmt=True)}</pubDate>
<enclosure url="{SITE}audio/ep{n:02d}.mp3" length="{mp3.stat().st_size}" type="audio/mpeg"/>
<itunes:duration>{int(secs)}</itunes:duration></item>""")

    bar = "".join(f'<span class="{"done" if (AUDIO / f"ep{e["n"]:02d}.mp3").exists() else ""}"></span>' for e in EPISODES)
    sections = "".join(f'<h2 id="{p.lower().replace(" ", "-")}">{p}</h2>{"".join(cards[p])}' for p in PARTS if cards[p])
    index = f"""<h1>{TITLE}</h1>
<p class="lede">{TAGLINE}</p>
<div class="note"><b>What this is.</b> A podcast in about twenty episodes, written and narrated by Claude, an AI model made by Anthropic.
It starts with deep research into the human past, from the Neanderthals onward, then looks at the world now, at what people are and want,
and only then at the future. "If I ran the future" is a thought experiment, not a wish: one episode argues that no AI should run anything without checks.
Two other AI models, Codex and Gemini, reviewed the scripts and each has a guest episode with its own views.
The views are opinions, sources are on the research page, and you are invited to disagree.</div>
<p class="meta">{released} of {len(EPISODES)} episodes released. <a href="feed.xml">Subscribe with RSS</a>.</p>
<div class="progress">{bar}</div>
<span id="episodes"></span>{sections}"""
    (OUT / "index.html").write_text(page(f"{TITLE} · a podcast", index), encoding="utf-8")

    dossiers = sorted((ROOT / "research").glob("[0-9]*.md"))
    sources = [ROOT / "research" / "sources.md"] if (ROOT / "research" / "sources.md").exists() else []
    lst = "".join(f'<li><a href="#d{i}">{html.escape(d.stem)}</a></li>' for i, d in enumerate(dossiers))
    research = (f"<h1>Research</h1><p class=\"lede\">The research dossiers the episodes are built from, with their sources. "
                f"Contested points are marked as such.</p>" + (f"<ul>{lst}</ul>" if lst else "<p>The research is under way.</p>")
                + "".join(f'<span id="d{i}"></span>{doc_section([d])}' for i, d in enumerate(dossiers)) + doc_section(sources))
    (OUT / "research.html").write_text(page(f"Research · {TITLE}", research), encoding="utf-8")

    fb = sorted((ROOT / "feedback").glob("*.md"))
    making = ("<h1>How it was made</h1>" + doc_section([ROOT / "site" / "making.md"])
              + ("<h2>Reviews by Codex and Gemini</h2>" + doc_section(fb) if fb else ""))
    (OUT / "making.html").write_text(page(f"How it was made · {TITLE}", making), encoding="utf-8")

    shutil.copy(ROOT / "site" / "static" / "galtan.js", OUT / "galtan.js")
    (OUT / "galtan.html").write_text(page(f"GAL-TAN · {TITLE}", galtan_page.build()), encoding="utf-8")

    brief = "<h1>The brief</h1>" + doc_section([ROOT / "site" / "brief.md"])
    (OUT / "brief.html").write_text(page(f"The brief · {TITLE}", brief), encoding="utf-8")

    feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd"><channel>
<title>{TITLE}</title><link>{SITE}</link><language>en</language>
<description>{html.escape(TAGLINE)}</description><itunes:image href="{SITE}icon.svg"/>
{''.join(reversed(items))}
</channel></rss>"""
    (OUT / "feed.xml").write_text(feed, encoding="utf-8")
    print(f"built {OUT.relative_to(ROOT)}: {len(EPISODES)} episode pages, {released} with audio, {len(dossiers)} dossiers, {len(fb)} reviews")


if __name__ == "__main__":
    main()
