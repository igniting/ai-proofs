"""Render scene cards to PNG (2304x1296, cropped/zoomed to 1080p later)."""
import html, json, sys, os, asyncio

FONT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "fonts")
W, H = 2304, 1296  # 1.2 x 1080p, so a slow zoom can downscale without blurring
IMG_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images")

CSS = f"""
@font-face {{ font-family: CMU; src: url(file://{FONT_DIR}/cmu-serif-500-roman.woff2); font-weight: 400; font-style: normal; }}
@font-face {{ font-family: CMU; src: url(file://{FONT_DIR}/cmu-serif-500-italic.woff2); font-weight: 400; font-style: italic; }}
@font-face {{ font-family: CMU; src: url(file://{FONT_DIR}/cmu-serif-700-roman.woff2); font-weight: 700; font-style: normal; }}
@font-face {{ font-family: CMU; src: url(file://{FONT_DIR}/cmu-serif-700-italic.woff2); font-weight: 700; font-style: italic; }}
:root {{ --bg:#13120f; --ink:#f0eadc; --mute:#a59d8d; --faint:#5f594e; --accent:#d9b97a; }}
* {{ box-sizing:border-box; margin:0; padding:0; }}
html,body {{ width:{W}px; height:{H}px; background:var(--bg); color:var(--ink); font-family:CMU, serif; }}
body {{ position:relative; overflow:hidden; font-kerning:normal; font-variant-ligatures:common-ligatures; }}
.safe {{ position:absolute; left:{int(W*0.12)}px; right:{int(W*0.12)}px; top:{int(H*0.13)}px; bottom:{int(H*0.13)}px;
        display:flex; flex-direction:column; justify-content:center; }}
.run {{ position:absolute; top:{int(H*0.055)}px; left:0; right:0; text-align:center; font-variant:small-caps;
        letter-spacing:.08em; font-size:30px; color:var(--faint); }}
.foot {{ position:absolute; bottom:{int(H*0.055)}px; left:{int(W*0.12)}px; right:{int(W*0.12)}px; text-align:center;
        font-size:28px; color:var(--faint); font-style:italic; }}
.kicker {{ font-variant:small-caps; letter-spacing:.09em; color:var(--accent); font-size:46px; margin-bottom:38px; }}
.center {{ text-align:center; align-items:center; }}
h1 {{ font-weight:400; line-height:1.12; }}
.big {{ font-size:120px; }}
.title {{ font-size:150px; line-height:1.08; }}
.sub {{ font-style:italic; color:var(--mute); font-size:56px; margin-top:44px; line-height:1.3; }}
.body {{ font-size:60px; line-height:1.38; color:var(--ink); }}
.body p + p {{ margin-top:26px; }}
.small {{ font-size:46px; color:var(--mute); line-height:1.4; margin-top:30px; }}
.q {{ font-style:italic; line-height:1.34; text-indent:-0.42em; }}
.who {{ margin-top:46px; font-size:46px; color:var(--mute); }}
.who b {{ font-weight:400; color:var(--ink); font-variant:small-caps; letter-spacing:.05em; }}
.rule {{ width:220px; height:2px; background:var(--faint); margin:46px auto; }}
.part {{ font-variant:small-caps; letter-spacing:.12em; font-size:84px; }}
.epi {{ font-style:italic; font-size:56px; line-height:1.4; color:var(--ink); max-width:1500px; margin:0 auto; }}
.epiby {{ font-size:40px; color:var(--mute); margin-top:30px; }}
.post {{ border:2px solid var(--faint); border-radius:28px; padding:64px 72px; max-width:1500px; margin:0 auto; text-align:left; }}
.post .h {{ font-size:40px; color:var(--mute); margin-bottom:34px; }}
.post .t {{ font-size:74px; line-height:1.3; }}
.cols {{ display:flex; gap:120px; align-items:stretch; justify-content:center; }}
.col {{ flex:1; text-align:center; border-top:2px solid var(--faint); padding-top:50px; }}
.col .n {{ font-size:110px; line-height:1.05; }}
.col .l {{ font-size:46px; color:var(--mute); margin-top:24px; line-height:1.35; }}
.lin {{ display:flex; flex-direction:column; gap:110px; align-items:center; }}
.chain {{ display:flex; align-items:center; gap:40px; }}
.node {{ text-align:center; min-width:380px; }}
.node .n {{ font-size:70px; }}
.node .r {{ font-size:36px; color:var(--mute); font-style:italic; margin-top:10px; }}
.arrow {{ font-size:70px; color:var(--accent); }}
.dim {{ opacity:.32; }}
.credits {{ columns:2; column-gap:110px; font-size:31px; line-height:1.42; color:var(--mute); }}
.credits div {{ break-inside:avoid; margin-bottom:14px; }}
.credits b {{ color:var(--ink); font-weight:400; }}
/* background photographs: toned to one warm, dark palette so every slide reads as part of the same film */
.bgimg {{ position:absolute; inset:0; background-size:cover; background-repeat:no-repeat;
         filter: grayscale(.78) sepia(.32) brightness(.74) contrast(1.08); }}
.shade {{ position:absolute; inset:0; }}
.shade.left {{ background: linear-gradient(90deg, rgba(19,18,15,.93) 0%, rgba(19,18,15,.84) 42%, rgba(19,18,15,.42) 78%, rgba(19,18,15,.28) 100%),
                           linear-gradient(0deg, rgba(19,18,15,.55) 0%, rgba(19,18,15,0) 30%); }}
.shade.center {{ background: radial-gradient(ellipse 75% 70% at 50% 50%, rgba(19,18,15,.76) 0%, rgba(19,18,15,.52) 60%, rgba(19,18,15,.85) 100%); }}
.shade.light {{ background: radial-gradient(ellipse 80% 75% at 50% 50%, rgba(19,18,15,.55) 0%, rgba(19,18,15,.45) 55%, rgba(19,18,15,.85) 100%); }}
body.has-bg .safe, body.has-bg .run {{ text-shadow: 0 2px 28px rgba(0,0,0,.75), 0 0 2px rgba(0,0,0,.5); }}
body.has-bg .post {{ background: rgba(19,18,15,.72); border-color: rgba(240,234,220,.28); }}
.panel {{ position:absolute; top:0; bottom:0; right:0; width:47%; background-size:cover; background-repeat:no-repeat;
         filter: grayscale(.8) sepia(.32) brightness(.66) contrast(1.08);
         -webkit-mask-image: linear-gradient(90deg, transparent 0%, rgba(0,0,0,.65) 22%, #000 48%);
         mask-image: linear-gradient(90deg, transparent 0%, rgba(0,0,0,.65) 22%, #000 48%); }}
body.paneled .safe {{ right:{int(W*0.43)}px; }}
.panelshade {{ position:absolute; inset:0; background: linear-gradient(0deg, rgba(19,18,15,.6) 0%, rgba(19,18,15,0) 35%); }}
.safe, .run, .foot {{ z-index:2; }}
"""

def esc(s):
    import re
    s = re.sub(r"(\w)'(\w)", "\\1’\\2", s)          # contractions and possessives
    s = re.sub(r"(\s|^)'", "\\1‘", s).replace("'", "’")
    return html.escape(s, quote=False)

def qsize(text):
    n = len(text)
    if n < 70: return 104
    if n < 130: return 86
    if n < 200: return 74
    if n < 290: return 64
    if n < 380: return 58
    return 52

def background(sc):
    """Return the image and shading layers for a scene, or '' for a plain card."""
    if not sc.get("bg"):
        return ""
    path = os.path.join(IMG_DIR, sc["bg"] + ".jpg")
    if not os.path.exists(path):
        raise FileNotFoundError(path)
    if sc.get("mode") == "panel":                # portraits: a toned panel on the right, text on the left
        pos = sc.get("bgpos", "center 22%")
        return (f'<div class="panel" style="background-image:url(file://{path}); background-position:{pos}"></div>'
                f'<div class="panelshade"></div>')
    side = sc.get("shade") or ("left" if sc["type"] in ("quote", "card") else "center")
    pos = sc.get("bgpos", "center")
    return (f'<div class="bgimg" style="background-image:url(file://{path}); background-position:{pos}"></div>'
            f'<div class="shade {side}"></div>')

def body_for(sc):
    t = sc["type"]
    run = '' if t in ("title", "black", "credits") else '<div class="run">The Year AI Started Finding Things</div>'
    foot = f'<div class="foot">{esc(sc["src"])}</div>' if sc.get("src") else ''
    if t == "black":
        return '', ''
    if t == "title":
        inner = f'<div class="safe center"><h1 class="title">{esc(sc["title"])}</h1>' + \
                (f'<div class="sub">{esc(sc["sub"])}</div>' if sc.get("sub") else '') + '</div>'
    elif t == "date":
        inner = f'<div class="safe center"><div class="kicker">{esc(sc["kicker"])}</div><h1 class="big">{esc(sc["text"])}</h1>' + \
                (f'<div class="sub">{esc(sc["sub"])}</div>' if sc.get("sub") else '') + '</div>'
    elif t == "part":
        inner = f'<div class="safe center"><div class="part">{esc(sc["part"])}</div>'
        if sc.get("epi"):
            inner += f'<div class="rule"></div><div class="epi">“{esc(sc["epi"])}”</div><div class="epiby">— {esc(sc["by"])}</div>'
        inner += '</div>'
    elif t == "quote":
        size = sc.get("size") or qsize(sc["q"])
        inner = f'<div class="safe"><div class="q" style="font-size:{size}px">“{esc(sc["q"])}”</div>' + \
                f'<div class="who">— <b>{esc(sc["who"])}</b>' + (f', {esc(sc["role"])}' if sc.get("role") else '') + '</div></div>'
    elif t == "card":
        paras = ''.join(f'<p>{esc(p)}</p>' for p in sc.get("lines", []))
        inner = '<div class="safe">' + (f'<div class="kicker">{esc(sc["kicker"])}</div>' if sc.get("kicker") else '') + \
                (f'<h1 class="big" style="font-size:{sc.get("hsize",104)}px">{esc(sc["head"])}</h1>' if sc.get("head") else '') + \
                (f'<div class="body" style="margin-top:40px">{paras}</div>' if paras else '') + \
                (f'<div class="small">{esc(sc["note"])}</div>' if sc.get("note") else '') + '</div>'
    elif t == "post":
        inner = f'<div class="safe"><div class="post"><div class="h">{esc(sc["head"])}</div><div class="t" style="font-size:{sc.get("size",74)}px">{esc(sc["text"])}</div></div></div>'
    elif t == "split":
        cols = ''.join(f'<div class="col"><div class="n">{esc(a)}</div><div class="l">{esc(b)}</div></div>' for a, b in sc["cols"])
        inner = '<div class="safe">' + (f'<div class="kicker" style="text-align:center">{esc(sc["kicker"])}</div>' if sc.get("kicker") else '') + \
                f'<div class="cols">{cols}</div></div>'
    elif t == "lineage":
        rows = ''
        for i, chain in enumerate(sc["chains"]):
            cls = 'chain' + (' dim' if i in sc.get("dim", []) else '')
            parts = []
            for name, role in chain:
                parts.append(f'<div class="node"><div class="n">{esc(name)}</div><div class="r">{esc(role)}</div></div>')
            rows += f'<div class="{cls}">' + '<div class="arrow">→</div>'.join(parts) + '</div>'
        inner = '<div class="safe center">' + (f'<div class="kicker">{esc(sc["kicker"])}</div>' if sc.get("kicker") else '') + f'<div class="lin">{rows}</div></div>'
    elif t == "credits":
        items = ''.join(f'<div>{x}</div>' for x in sc["items"])  # pre-escaped, may contain <b>
        inner = f'<div class="safe" style="justify-content:flex-start"><div class="kicker">{esc(sc["head"])}</div><div class="credits">{items}</div></div>'
    else:
        raise ValueError(t)
    return background(sc) + run + inner + foot, ''

def main(scenes_json, outdir):
    scenes = json.load(open(scenes_json))
    os.makedirs(outdir, exist_ok=True)
    for i, sc in enumerate(scenes):
        body, _ = body_for(sc)
        cls = (' class="has-bg paneled"' if sc.get("mode") == "panel" else ' class="has-bg"') if sc.get("bg") else ''
        open(f"{outdir}/{i:03d}.html", "w").write(
            f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body{cls}>{body}</body></html>")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
