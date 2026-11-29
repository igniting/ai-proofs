# The film

A 25-minute documentary companion to the book, built from typeset cards over toned photographs, with a synthetic narrator. The published copy is on the site at `/film/` (files in `assets/film/`).

Everything is generated from **`scenes.py`**: one entry per scene, with what appears on screen and the narration (`say`). Edit the script there; every quotation must trace to a source in `CREDITS`, the same rule as the book.

| File | What it does |
|---|---|
| `scenes.py` | The script, scene by scene, and the source list |
| `render.py` | Writes each scene as an HTML card (CMU Serif, from `../assets/fonts`) |
| `shoot.js` | Screenshots the cards with Playwright at 2304×1296 |
| `build.py` | Narrates each sentence with Kokoro text-to-speech, times the subtitles, encodes each scene (still backgrounds, gentle fades), and muxes video, narration and subtitles |
| `make_page.py` | Regenerates `../film.md` (the site page with transcript, sources and image credits) and `script.md` |
| `images.json` | The background images: Wikimedia Commons file or NASA id, label, licence and author |
| `fetch_images.py` | Downloads them into `images/` (not committed) and fills in licence and author from Commons |
| `find_images.py` | Optional: searches Commons for candidates, keeping only public-domain, CC0, CC BY and CC BY-SA files |
| `script.md` | Readable script: what is on screen, then what is said |

## Rebuild

```sh
pip install kokoro-onnx soundfile           # Node Playwright and ffmpeg are also needed
mkdir -p kokoro && cd kokoro
K=https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/resolve/main
curl -L -o model.onnx $K/onnx/model.onnx
for v in af_heart am_michael bm_george; do curl -L -o $v.bin $K/voices/$v.bin; done
python3 -c "import numpy as np,glob; np.savez('voices.npz', **{f[:-4]: np.fromfile(f, dtype=np.float32).reshape(-1,1,256) for f in glob.glob('*.bin')})"
cd ..
python3 fetch_images.py                     # background images (Commons pages the requests; be patient)
python3 scenes.py scenes.json               # prints scene and word counts
python3 render.py scenes.json work/png && node shoot.js work/png
python3 build.py scenes.json work work/film.mp4
python3 make_page.py
```

`build.py` caches narration by sentence and clips by duration, so a rebuild after small script edits only redoes what changed. The narrator is [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M) (Apache 2.0), voice `af_heart` by default; set `VOICE=bm_george` (or any downloaded voice) to change it, and `SPEED` to change the pace. `ENGINE=piper` switches back to the older Piper voice. `AUDIO_ONLY=1` stops after the narration and subtitles.

For the site, the master is re-encoded under GitHub's file-size limit:

```sh
ffmpeg -i work/film.mp4 -map 0:v -map 0:a -c:v libx264 -preset slow -crf 28 -tune stillimage -g 750 -keyint_min 25 -pix_fmt yuv420p \
  -ac 1 -c:a aac -b:a 64k -movflags +faststart ../assets/film/the-year-ai-started-finding-things.mp4
ffmpeg -i work/subs.srt ../assets/film/the-year-ai-started-finding-things.vtt
```

Names the speech engine mispronounces are respelled in `SAY` in `build.py`; the subtitles and cards keep the real spelling. Check a respelling with Kokoro's phonemizer before adding it: "AI" is read correctly as "ay-eye" on its own, but the respelling "A I" turned the A into the article "uh".

## Images

Every background is public domain, CC0, CC BY or CC BY-SA, from Wikimedia Commons or NASA, and is credited at the end of the film and on the site's film page. Each scene's image is chosen in `BACKGROUNDS` in `scenes.py`. A portrait appears only beside the person who is speaking or being described; places and mathematics fill in everywhere else.
