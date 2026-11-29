"""Write the site's film page (../film.md) and the shooting script (script.md) from scenes.py."""
import os, re, html
from scenes import S, CREDITS, IMAGES, BACKGROUNDS

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

def plain(x):
    return html.unescape(re.sub(r"<[^>]+>", "", x))

def image_credits():
    used = {b[1] for b in BACKGROUNDS}
    rows = []
    for k, v in IMAGES.items():
        if k in used and v.get("ok"):
            where = "NASA Image and Video Library" if v.get("nasa_id") else "Wikimedia Commons"
            rows.append(f"- [{v['label']}]({v['page']}) — {v.get('credit_override') or v.get('artist') or 'unknown'}, {v.get('license', '')}, via {where}")
    return "\n".join(rows)

def transcript():
    out = []
    for s in S:
        if s["type"] == "part":
            out.append(f"\n### {s['part']}\n")
            if s.get("epi"):
                out.append(f"> {s['epi']}\n>\n> — {s['by']}\n")
            continue
        if s["type"] in ("title", "credits", "black"):
            continue
        if s.get("say"):
            out.append(s["say"] + "\n")
    return "\n".join(out)

page = f"""---
title: "The Film"
permalink: /film/
dek: "A 23-minute documentary companion to the book: the teachers, the students and the machines between them, told in their own words."
---

<figure class="film">
  <video controls preload="metadata" playsinline poster="{{{{ '/assets/film/poster.jpg' | relative_url }}}}">
    <source src="{{{{ '/assets/film/the-year-ai-started-finding-things.mp4' | relative_url }}}}" type="video/mp4">
    <track kind="subtitles" srclang="en" label="English" src="{{{{ '/assets/film/the-year-ai-started-finding-things.vtt' | relative_url }}}}" default>
    <a href="{{{{ '/assets/film/the-year-ai-started-finding-things.mp4' | relative_url }}}}">Download the film (MP4)</a>
  </video>
  <figcaption>23 minutes · narrated by a synthetic voice · subtitles available</figcaption>
</figure>

The film tells the book's story from the morning the Riemann hypothesis was claimed twice, and adds what people said on Numberphile and elsewhere after the book's chapters end. It was written with Claude, an AI model made by Anthropic, one of the two companies at the centre of the story. The narration is synthetic. Every quotation is from a published source, listed below; quotations from Numberphile's podcast were taken from a machine transcription of the published audio. No footage from other films is used; the background photographs are public domain or Creative Commons, toned and cropped for the film, and credited below.

## Transcript

{transcript()}
## Sources

{chr(10).join('- ' + plain(c) for c in CREDITS)}

## Images

{image_credits()}
"""
open(os.path.join(ROOT, "film.md"), "w").write(page)

# shooting script: what is on screen, then what is said
lines = ["# The Year AI Started Finding Things — film script\n",
         "Each scene: what is on screen (in italics), then the narration. Sources are listed at the end.\n"]
for i, s in enumerate(S):
    t = s["type"]
    if t == "black":
        continue
    if t == "credits":
        lines.append(f"\n**[{i}] {s['head']}**\n")
        lines += ["- " + plain(x) for x in s["items"]]
        continue
    screen = {
        "title": lambda: f"Title: {s['title']}" + (f" / {s['sub']}" if s.get("sub") else ""),
        "date": lambda: f"{s['kicker']} — {s['text']}" + (f" — {s['sub']}" if s.get("sub") else ""),
        "part": lambda: s["part"] + (f" — epigraph: “{s['epi']}” ({s['by']})" if s.get("epi") else ""),
        "quote": lambda: f"Quote: “{s['q']}” — {s['who']}" + (f", {s['role']}" if s.get("role") else ""),
        "card": lambda: " — ".join(x for x in [s.get("kicker"), s.get("head"), *s.get("lines", []), s.get("note")] if x),
        "post": lambda: f"Post ({s['head']}): {s['text']}",
        "split": lambda: f"{s['kicker']}: " + " | ".join(f"{a} ({b})" for a, b in s["cols"]),
        "lineage": lambda: "Diagram: " + " / ".join(" → ".join(n for n, _ in c) for c in s["chains"]),
    }[t]()
    lines.append(f"\n**[{i}]** _{screen}_\n")
    if s.get("say"):
        lines.append(s["say"])
open(os.path.join(HERE, "script.md"), "w").write("\n".join(lines) + "\n")
print("wrote film.md and script.md")
