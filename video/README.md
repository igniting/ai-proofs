# The film

A 23-minute documentary companion to the book, built from typeset cards and a synthetic narrator. The published copy is on the site at `/film/` (files in `assets/film/`).

Everything is generated from **`scenes.py`**: one entry per scene, with what appears on screen and the narration (`say`). Edit the script there; every quotation must trace to a source in `CREDITS`, the same rule as the book.

| File | What it does |
|---|---|
| `scenes.py` | The script, scene by scene, and the source list |
| `render.py` | Writes each scene as an HTML card (CMU Serif, from `../assets/fonts`) |
| `shoot.js` | Screenshots the cards with Playwright at 2304×1296 |
| `build.py` | Narrates each sentence with Piper TTS, times the subtitles, encodes each scene with a slow push-in, and muxes video, narration and subtitles |
| `make_page.py` | Regenerates `../film.md` (the site page with transcript and sources) and `script.md` |
| `script.md` | Readable script: what is on screen, then what is said |

## Rebuild

```sh
pip install piper-tts                       # Node Playwright and ffmpeg are also needed
mkdir -p voices && cd voices
curl -LO https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/ryan/high/en_US-ryan-high.onnx
curl -LO https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/ryan/high/en_US-ryan-high.onnx.json
cd ..
python3 scenes.py scenes.json               # prints scene and word counts
python3 render.py scenes.json work/png && node shoot.js work/png
python3 build.py scenes.json work work/film.mp4
python3 make_page.py
```

`build.py` caches narration by sentence and clips by duration, so a rebuild after small script edits only redoes what changed. Set `VOICE=en_GB-alan-medium` (after downloading it) to change the narrator; `LENSCALE` and `WPS` control the pace.

For the site, the master is re-encoded under GitHub's file-size limit:

```sh
ffmpeg -i work/film.mp4 -map 0:v -map 0:a -c:v libx264 -preset slow -crf 26 -tune stillimage \
  -c:a aac -b:a 112k -movflags +faststart ../assets/film/the-year-ai-started-finding-things.mp4
ffmpeg -i work/subs.srt ../assets/film/the-year-ai-started-finding-things.vtt
```

Names the speech engine mispronounces are respelled in `SAY` in `build.py`; the subtitles and cards keep the real spelling.
