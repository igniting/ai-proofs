"""Search Wikimedia Commons for freely licensed background images, politely (honours Retry-After).

Usage: python3 find_images.py queries.json candidates.json
queries.json: {"key": "search terms", ...}. Results keep only public-domain, CC0, CC BY and CC BY-SA files.
"""
import json, os, re, sys, time, html, urllib.parse, urllib.request, urllib.error

UA = "ai-proofs-film/1.0 (https://github.com/igniting/ai-proofs; documentary background images, low request rate) python-urllib"
API = "https://commons.wikimedia.org/w/api.php"
OK = re.compile(r"^(public domain|pd|cc0|cc by(-sa)? ?\d|cc-by(-sa)?-\d)", re.I)
BAD = re.compile(r"\b(nc|nd)\b|non-?commercial|no ?deriv|fair use", re.I)

def get(params):
    url = API + "?" + urllib.parse.urlencode(params)
    while True:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 429:
                wait = int(e.headers.get("Retry-After", "30")) + 2
                print(f"  rate limited, waiting {wait}s", flush=True)
                time.sleep(wait)
                continue
            raise

def text(m, k):
    return html.unescape(re.sub(r"<[^>]+>", "", (m.get(k) or {}).get("value", ""))).strip()

def main(qfile, out):
    queries = json.load(open(qfile))
    res = json.load(open(out)) if os.path.exists(out) else {}
    for key, q in queries.items():
        if key in res:
            continue
        d = get({"action": "query", "format": "json", "generator": "search", "gsrnamespace": 6,
                 "gsrsearch": q, "gsrlimit": 14, "prop": "imageinfo",
                 "iiprop": "url|size|mime|extmetadata", "iiurlwidth": 360,
                 "iiextmetadatafilter": "LicenseShortName|Artist|Credit|ObjectName|DateTimeOriginal"})
        cands = []
        for p in sorted((d.get("query") or {}).get("pages", {}).values(), key=lambda p: p.get("index", 99)):
            ii = (p.get("imageinfo") or [{}])[0]; m = ii.get("extmetadata", {})
            lic = text(m, "LicenseShortName")
            if ii.get("mime") not in ("image/jpeg", "image/png") or not OK.search(lic) or BAD.search(lic):
                continue
            if ii.get("width", 0) < 560:
                continue
            cands.append({"title": p["title"], "w": ii["width"], "h": ii["height"], "license": lic,
                          "artist": text(m, "Artist")[:120], "credit": text(m, "Credit")[:120],
                          "page": ii.get("descriptionurl"), "url": ii.get("url"), "thumb": ii.get("thumburl")})
        res[key] = {"q": q, "cands": cands}
        json.dump(res, open(out, "w"), indent=1, ensure_ascii=False)
        print(f"{key}: {len(cands)} usable", flush=True)
        time.sleep(3)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
