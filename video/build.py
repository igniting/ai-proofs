"""Narrate scenes (Kokoro or Piper text-to-speech), then assemble the video with ffmpeg."""
import json, os, re, sys, wave, subprocess, textwrap
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.environ.get("ENGINE", "kokoro")    # "kokoro" (audiobook-like, default) or "piper"
VOICE = os.environ.get("VOICE", "af_heart" if ENGINE == "kokoro" else "en_US-ryan-high")
SPEED = float(os.environ.get("SPEED", "0.95"))  # Kokoro speaking rate
LEN = float(os.environ.get("LENSCALE", "1.15"))  # Piper length scale
WPS = float(os.environ.get("WPS", "2.6" if ENGINE == "kokoro" else "2.75"))  # target pace, words a second
FPS = 25
LEAD, TAIL, GAP = 0.55, 0.85, 0.32      # seconds of silence: before, after, between sentences

# Spellings for the speech engine only. On-screen text and subtitles keep the real spelling.
SAY = [
    (r"Erdős's", "Air-dishes"), (r"Erdős", "Air-dish"), (r"Erdos", "Air-dish"),
    (r"Alpöge's", "Al-puh-gay's"), (r"Alpöge", "Al-puh-gay"), (r"Levent", "Leh-vent"),
    (r"Tsimerman", "Tsimmer-man"), (r"Duminil-Copin", "Dumee-neel Copan"),
    (r"Lupsasca", "Loop-sasca"), (r"Radziwiłł", "Rah-jee-veew"), (r"Knuth's", "Kanooth's"), (r"Knuth", "Kanooth"),
    (r"Coiculescu", "Koy-koo-lesscoo"), (r"Martínez-Zoroa", "Marteeness Zoroa"), (r"Córdoba", "Cordoba"),
    (r"van Doorn", "van Dorn"), (r"Calegari", "Kalleh-gahri"), (r"Bubeck", "Boo-beck"),
    (r"Strominger", "Strommin-jer"), (r"Bhargava", "Bar-gava"), (r"Sarnak", "Sar-nak"),
    (r"Masullo", "Mah-sool-lo"), (r"Mathew", "Matthew"), (r"Kontorovich", "Kon-toro-vitch"),
    (r"\bAIs\b", "A eyes"), (r"\bGRH\b", "G R H"), (r"\bRH\b", "R H"), (r"\bLLM\b", "L L M"), (r"\bAI\b", "A I"),
    (r"GPT-5\.4", "G P T five point four"), (r"GPT5\.4", "G P T five point four"), (r"Opus 4\.6", "Opus four point six"),
    (r"PhD", "P H D"), (r"\bSF\b", "S F"), (r"Mathlib", "Math-lib"), (r"Navier–Stokes", "Navvy-ay Stokes"),
    (r"Navier-Stokes", "Navvy-ay Stokes"), (r"Yang–Mills", "Yang Mills"), (r"Fields medalist", "Fields medallist"),
    (r"Zoroa", "Zoroa"), (r"Herculaneum", "Hercu-lay-neum"), (r"Quanta", "Kwanta"), (r"Numberphile", "Number-file"),
    (r"#", "number "), (r"—", ", "), (r"–", " to "), (r"\. \. \.", "..."),
]

def speechify(s):
    for a, b in SAY:
        s = re.sub(a, b, s)
    return s

def sentences(text):
    text = re.sub(r"\s+", " ", text.strip())
    # split after . ! ? (or after a closing quote that follows one) when a new sentence starts
    out = []
    for p in re.split(r"(?<=[.!?][’”'\"])\s+|(?<=[.!?])\s+(?=[‘“'\"A-Z0-9])", text):
        p = p.strip()
        if p:
            out.append(p)
    return out

def dur(path):
    with wave.open(path) as w:
        return w.getnframes() / w.getframerate()

def silence(path, secs, rate):
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate)
        w.writeframes(b"\x00\x00" * int(secs * rate))

def fmt(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}".replace(".", ",")

def cue_lines(text, maxw=62):
    """Split a sentence into subtitle cues of two balanced lines, with no stranded words."""
    import math
    n = max(1, math.ceil(len(text) / (2 * maxw)))
    words, cues = text.split(), []
    per = math.ceil(len(words) / n)
    for k in range(n):
        part = " ".join(words[k * per:(k + 1) * per])
        if not part:
            continue
        lines = [part]
        if len(part) > maxw:
            for w in range(max(20, math.ceil(len(part) / 2)), maxw + 11):
                lines = textwrap.wrap(part, w)
                if len(lines) <= 2:
                    break
        cues.append("\n".join(lines))
    return cues

class Narrator:
    """One interface over both engines: speak(text, path, slow) writes a 16-bit mono WAV."""
    def __init__(self):
        if ENGINE == "kokoro":
            from kokoro_onnx import Kokoro
            self.k = Kokoro(f"{HERE}/kokoro/model.onnx", f"{HERE}/kokoro/voices.npz")
            self.lang = "en-gb" if VOICE.startswith("b") else "en-us"
            self.rate = 24000
        else:
            from piper import PiperVoice
            self.v = PiperVoice.load(f"{HERE}/voices/{VOICE}.onnx")
            self.rate = self.v.config.sample_rate

    def speak(self, text, path, slow=1.0):
        if ENGINE == "kokoro":
            import numpy as np
            audio, sr = self.k.create(text, voice=VOICE, speed=SPEED / slow, lang=self.lang)
            pcm = (np.clip(audio, -1, 1) * 32767).astype("<i2").tobytes()
            with wave.open(path, "wb") as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm)
        else:
            from piper import SynthesisConfig
            cfg = SynthesisConfig(length_scale=LEN * slow, noise_scale=0.6, noise_w_scale=0.8)
            with wave.open(path, "wb") as w:
                self.v.synthesize_wav(text, w, syn_config=cfg)

def main(scenes_json, work):
    scenes = json.load(open(scenes_json))
    narrator = Narrator()
    rate = narrator.rate
    os.makedirs(f"{work}/aud", exist_ok=True); os.makedirs(f"{work}/clips", exist_ok=True)
    sil = {k: f"{work}/aud/sil_{k}.wav" for k in ("lead", "tail", "gap")}
    for k, v in (("lead", LEAD), ("tail", TAIL), ("gap", GAP)):
        silence(sil[k], v, rate)
    timeline, cues, t0 = [], [], 0.0
    concat_audio = []
    for i, sc in enumerate(scenes):
        say = sc.get("say", "").strip()
        pieces = [sil["lead"]]
        t = t0 + LEAD
        if say:
            for j, s in enumerate(sentences(say)):
                if j:
                    pieces.append(sil["gap"]); t += GAP
                wp = f"{work}/aud/{i:03d}_{j:02d}.wav"
                key = f"{ENGINE}|{VOICE}|{SPEED if ENGINE == 'kokoro' else LEN}|{WPS}|{speechify(s)}"
                kp = wp + ".key"
                if not (os.path.exists(wp) and os.path.exists(kp) and open(kp).read() == key):
                    narrator.speak(speechify(s), wp)
                    # some short quoted lines come out rushed; slow any sentence well above the target pace
                    nwords = len(s.split())
                    pace = nwords / max(dur(wp), 0.1)
                    if nwords >= 4 and pace > WPS * 1.15:
                        narrator.speak(speechify(s), wp, slow=min(pace / WPS, 1.75 if nwords <= 10 else 1.45))
                    # if it is still rushed (short questions mostly), stretch it without changing pitch
                    pace = nwords / max(dur(wp), 0.1)
                    if nwords >= 4 and pace > WPS * 1.25:
                        tmp = wp + ".tmp.wav"
                        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wp, "-filter:a",
                                        f"atempo={max(0.75, WPS * 1.2 / pace):.3f}", tmp], check=True)
                        os.replace(tmp, wp)
                    open(kp, "w").write(key)
                d = dur(wp)
                chunks = cue_lines(s)
                total = sum(len(c) for c in chunks)
                ct = t
                for c in chunks:
                    cd = d * len(c) / total
                    cues.append((ct, ct + cd, c)); ct += cd
                pieces.append(wp); t += d
        hold = sc.get("hold", 0)
        if hold:
            silence(f"{work}/aud/hold_{i:03d}.wav", hold, rate); pieces.append(f"{work}/aud/hold_{i:03d}.wav"); t += hold
        pieces.append(sil["tail"]); t += TAIL
        D = max(t - t0, sc.get("min", 4.0))
        if D > t - t0:
            silence(f"{work}/aud/pad_{i:03d}.wav", D - (t - t0), rate); pieces.append(f"{work}/aud/pad_{i:03d}.wav")
        # round scene length to whole frames, pad audio to match
        frames = round(D * FPS); Dr = frames / FPS
        if Dr > D + 1e-6:
            silence(f"{work}/aud/fr_{i:03d}.wav", Dr - D, rate); pieces.append(f"{work}/aud/fr_{i:03d}.wav")
        concat_audio += pieces
        timeline.append((i, t0, Dr))
        t0 += Dr
    # audio
    with open(f"{work}/aud/list.txt", "w") as f:
        for p in concat_audio:
            f.write(f"file '{os.path.abspath(p)}'\n")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{work}/aud/list.txt",
                    "-af", "highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=120,loudnorm=I=-16:TP=-1.5:LRA=9",
                    "-ar", "48000", "-ac", "2", f"{work}/narration.wav"], check=True)
    # subtitles
    with open(f"{work}/subs.srt", "w") as f:
        for k, (a, b, c) in enumerate(cues, 1):
            f.write(f"{k}\n{fmt(a)} --> {fmt(b)}\n{c}\n\n")
    if os.environ.get("AUDIO_ONLY"):
        print(f"narration only: {(timeline[-1][1] + timeline[-1][2]) / 60:.1f} min, {len(cues)} cues"); return
    # video clips
    def clip(item):
        i, _, D = item
        out = f"{work}/clips/{i:03d}.mp4"
        key = f"{out}.key"; k = f"{D:.3f}|{os.path.getmtime(f'{work}/png/{i:03d}.png')}"
        if os.path.exists(out) and os.path.exists(key) and open(key).read() == k:
            return
        z = 0.025 if scenes[i]["type"] not in ("black", "credits") else 0.0
        vf = (f"scale=w='trunc(2304*(0.8334+{z}*t/{D:.3f})/2)*2':h=-2:eval=frame:flags=lanczos,"
              f"crop=1920:1080,fade=t=in:st=0:d=0.6,fade=t=out:st={max(D-0.6,0):.3f}:d=0.6,format=yuv420p")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", str(FPS), "-t", f"{D:.3f}",
                        "-i", f"{work}/png/{i:03d}.png", "-vf", vf, "-c:v", "libx264", "-preset", "medium",
                        "-crf", "18", "-tune", "stillimage", "-r", str(FPS), out], check=True)
        open(key, "w").write(k)
    with ThreadPoolExecutor(2) as ex:
        list(ex.map(clip, timeline))
    with open(f"{work}/clips/list.txt", "w") as f:
        for i, _, _ in timeline:
            f.write(f"file '{os.path.abspath(work)}/clips/{i:03d}.mp4'\n")
    out = sys.argv[3] if len(sys.argv) > 3 else f"{work}/film.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{work}/clips/list.txt",
                    "-i", f"{work}/narration.wav", "-i", f"{work}/subs.srt",
                    "-map", "0:v", "-map", "1:a", "-map", "2:s", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                    "-c:s", "mov_text", "-metadata:s:s:0", "language=eng", "-movflags", "+faststart", out], check=True)
    total = timeline[-1][1] + timeline[-1][2]
    json.dump([{"i": i, "start": round(s, 2), "dur": round(d, 2)} for i, s, d in timeline], open(f"{work}/timeline.json", "w"))
    print(f"done {out}  {total/60:.1f} min, {len(cues)} cues")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
