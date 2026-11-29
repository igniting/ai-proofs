"""Download the chosen background images and record their credits.

Usage: python3 fetch_images.py      (reads images.json, writes images/<key>.jpg, fills in licence details)

images.json entries are either
  {"title": "File:...", "label": ...}                      Wikimedia Commons; licence and author are looked up
  {"nasa_id": "...", "label", "artist", "license", "page"} NASA Image and Video Library
Optional "crop": [x0, y0, x1, y1] as fractions of the image.
"""
import io, json, os, re, sys, time, html, urllib.parse, urllib.request, urllib.error
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
UA = "ai-proofs-film/1.0 (https://github.com/igniting/ai-proofs; documentary background images, low request rate) python-urllib"
API = "https://commons.wikimedia.org/w/api.php"
FREE = re.compile(r"^(public domain|pd|cc0|cc by(-sa)?\b|cc-by(-sa)?\b)", re.I)
NONFREE = re.compile(r"\b(nc|nd)\b|non-?commercial|no ?deriv|fair use", re.I)

def fetch(url, binary=False):
    while True:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read() if binary else json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 429:
                wait = int(e.headers.get("Retry-After", "30")) + 2
                print(f"  rate limited, waiting {wait}s", flush=True); time.sleep(wait); continue
            raise

STANDARD = (3840, 1920, 1280, 960, 500)    # https://www.mediawiki.org/wiki/Common_thumbnail_sizes

def standard_thumb(url, width, mime):
    """Wikimedia asks automated clients to use its standard, pre-rendered thumbnail sizes, not originals."""
    url = url.split("?", 1)[0]                   # the API appends tracking parameters; drop them
    want = 1920
    w = want if mime == "image/svg+xml" else next((s for s in STANDARD if s <= min(want, width - 1)), None)
    if not w:
        return url
    head, name = url.rsplit("/", 1)
    head = head.replace("/wikipedia/commons/", "/wikipedia/commons/thumb/", 1).replace("//upload.wikimedia.org/", "//thumb.wikimedia.org/")
    suffix = ".png" if name.lower().endswith(".svg") else ""
    return f"{head}/{name}/{w}px-{name}{suffix}"

def text(m, k):
    return html.unescape(re.sub(r"<[^>]+>", "", (m.get(k) or {}).get("value", ""))).strip()

def save(data, out, crop=None):
    im = Image.open(io.BytesIO(data))
    if im.mode in ("RGBA", "LA", "P"):                       # diagrams: put transparency on the film's dark ground
        im = im.convert("RGBA"); bg = Image.new("RGBA", im.size, (19, 18, 15, 255)); bg.alpha_composite(im); im = bg
    im = im.convert("RGB")
    if crop:
        w, h = im.size; im = im.crop((int(crop[0] * w), int(crop[1] * h), int(crop[2] * w), int(crop[3] * h)))
    if im.width != 2304:
        im = im.resize((2304, round(im.height * 2304 / im.width)), Image.LANCZOS)
    im.save(out, quality=90)
    return im.size

def main():
    man_path = os.path.join(HERE, "images.json")
    man = json.load(open(man_path))
    os.makedirs(os.path.join(HERE, "images"), exist_ok=True)
    titles = sorted({v["title"] for v in man.values() if "title" in v})
    info = {}
    for i in range(0, len(titles), 40):
        d = fetch(API + "?" + urllib.parse.urlencode({
            "action": "query", "format": "json", "titles": "|".join(titles[i:i + 40]), "prop": "imageinfo",
            "iiprop": "url|size|mime|extmetadata",
            "iiextmetadatafilter": "LicenseShortName|LicenseUrl|Artist|Credit"}))
        norm = {n["to"]: n["from"] for n in d["query"].get("normalized", [])}
        for p in d["query"]["pages"].values():
            info[norm.get(p["title"], p["title"])] = p
    problems = []
    for key, v in man.items():
        out = os.path.join(HERE, "images", key + ".jpg")
        if "title" in v:
            p = info.get(v["title"], {})
            if "imageinfo" not in p:
                problems.append(f"{key}: not found on Commons ({v['title']})"); continue
            ii = p["imageinfo"][0]; m = ii.get("extmetadata", {})
            lic = text(m, "LicenseShortName")
            if not FREE.search(lic) or NONFREE.search(lic):
                problems.append(f"{key}: licence not usable ({lic})"); continue
            v.update(license=lic, license_url=text(m, "LicenseUrl"),
                     artist=(text(m, "Artist") or text(m, "Credit"))[:160], page=ii["descriptionurl"])
            src = standard_thumb(ii["url"], ii.get("width", 0), ii.get("mime", ""))
        else:
            assets = fetch(f"https://images-api.nasa.gov/asset/{v['nasa_id']}")["collection"]["items"]
            hrefs = [a["href"] for a in assets]
            src = next((h for suf in ("~large.jpg", "~orig.jpg", "~medium.jpg") for h in hrefs if h.endswith(suf)), hrefs[0])
            src = src.replace("http://", "https://")
        if not os.path.exists(out):
            size = save(fetch(src, binary=True), out, v.get("crop"))
            print(f"{key}: {size[0]}x{size[1]}  {v.get('license')}", flush=True)
            time.sleep(3)
        v["ok"] = True
    json.dump(man, open(man_path, "w"), indent=1, ensure_ascii=False)
    for p in problems:
        print("PROBLEM", p)

if __name__ == "__main__":
    main()
