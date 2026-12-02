"""Gemini TTS: har line alag (approved Golu / Dakia Bhaiya awaaz). Pehle se bani line (same text) dobara nahi banti.
Usage: python postal_voice/tts.py postal_voice/naye_niyam.json out_dir [cache_dir]
Env: GEMINI_API_KEYS (comma)"""
import base64, io, json, os, re, sys, time, wave
from pathlib import Path
import numpy as np
import requests

SR = 48000
cfg = json.loads(Path(sys.argv[1]).read_text())
out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
cache = Path(sys.argv[3]) if len(sys.argv) > 3 else None
KEYS = list(dict.fromkeys(k.strip() for k in os.environ.get("GEMINI_API_KEYS", "").split(",") if k.strip()))
assert KEYS, "Gemini key nahi"
BASE = "https://generativelanguage.googleapis.com/v1beta"
DEAD = set()


def find_audio(o):
    if isinstance(o, dict):
        mime = o.get("mimeType") or o.get("mime_type") or ""
        if isinstance(o.get("data"), str) and len(o["data"]) > 1000 and (not mime or "audio" in mime):
            return o["data"], mime
        for v in o.values():
            g = find_audio(v)
            if g:
                return g
    elif isinstance(o, list):
        for v in o:
            g = find_audio(v)
            if g:
                return g


def to_pcm(b64, mime):
    raw = base64.b64decode(b64)
    m = re.search(r"rate=(\d+)", mime or "")
    rate = int(m.group(1)) if m else 24000
    if raw[:4] == b"RIFF":
        with wave.open(io.BytesIO(raw)) as wf:
            rate = wf.getframerate(); raw = wf.readframes(wf.getnframes())
    pcm = np.frombuffer(raw[: len(raw) // 2 * 2], dtype="<i2").astype(np.float32) / 32768
    if rate != SR:
        pcm = np.interp(np.arange(int(len(pcm) * SR / rate)) * (rate / SR), np.arange(len(pcm)), pcm).astype(np.float32)
    return pcm


def tts(text, voice, style):
    model = cfg["model"]
    bodies = [
        (f"{BASE}/models/{model}:generateContent",
         {"contents": [{"role": "user", "parts": [{"text": text, "speech_metadata": {"style": style}}]}],
          "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"voice": voice}}}}),
        (f"{BASE}/interactions",
         {"model": model, "input": [{"type": "user_input", "content": [{"type": "text", "text": text,
          "annotations": [{"type": "speech_metadata", "style": style}]}]}],
          "response_format": {"type": "audio"}, "generation_config": {"speech_config": [{"voice": voice}]}}),
    ]
    last = ""
    for rnd in range(5):
        for k in KEYS:
            if k in DEAD:
                continue
            for url, body in bodies:
                try:
                    r = requests.post(url, params={"key": k}, json=body, timeout=300)
                except requests.RequestException as e:
                    last = str(e); continue
                if r.status_code == 200:
                    g = find_audio(r.json())
                    if g:
                        a = to_pcm(*g)
                        if len(a) > SR * .5:
                            return a
                    last = "audio nahi"; continue
                last = f"{r.status_code} {r.text[:160]}"
                if r.status_code in (400, 404) and "interactions" not in url:
                    continue  # doosra roop try
                if r.status_code == 429 and "day" not in r.text.lower():
                    break  # minute limit: agli key
                if r.status_code in (429, 401, 403):
                    DEAD.add(k)
                break
        if all(k in DEAD for k in KEYS):
            break
        print("  minute limit, 65s ruko", flush=True)
        time.sleep(65)
    raise RuntimeError("TTS fail: " + last)


def trim(a):
    idx = np.flatnonzero(np.abs(a) > .006)
    return a[max(0, idx[0] - 600):idx[-1] + 1400] if idx.size else a


old = json.loads((cache / "lines.json").read_text()) if cache and (cache / "lines.json").exists() else []
done = [None] * len(cfg["lines"])  # lines.json: sirf bani hui line (adhoora run bhi cache banta hai)
for i, (who, mood, text) in enumerate(cfg["lines"]):
    dst = out / f"voice{i}.wav"
    hit = next((j for j, r in enumerate(old) if r == [who, mood, text] and (cache / f"voice{j}.wav").exists()), None)
    if hit is not None:
        dst.write_bytes((cache / f"voice{hit}.wav").read_bytes()); print("reuse", i)
        done[i] = [who, mood, text]; (out / "lines.json").write_text(json.dumps(done, ensure_ascii=False, indent=1)); continue
    style = cfg["styles"][who] + cfg.get("moods", {}).get(mood, "")
    a = trim(tts(text, cfg["voices"][who], style))
    with wave.open(str(dst), "wb") as w:
        w.setparams((1, 2, SR, 0, "NONE", "x")); w.writeframes((np.clip(a, -1, 1) * 32767).astype("<i2").tobytes())
    print("line", i, who, mood, round(len(a) / SR, 2), "sec", flush=True)
    done[i] = [who, mood, text]
    (out / "lines.json").write_text(json.dumps(done, ensure_ascii=False, indent=1))
    time.sleep(22)  # free TTS: minute ki limit se bachne ke liye thoda ruko
