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


_models = []
DEAD_MODEL = set()  # (key, model) jinka aaj ka kota khatam


def models():
    if not _models:
        names = []
        try:
            r = requests.get(f"{BASE}/models", params={"key": KEYS[0], "pageSize": 200}, timeout=30)
            names = [m["name"].split("/")[-1] for m in r.json().get("models", [])
                     if "tts" in m["name"].lower() and "3.8" in m["name"]]
        except Exception as e:
            print("model list nahi mili:", type(e).__name__)
        _models.extend(dict.fromkeys([cfg["model"]] + names))
        print("models:", _models, flush=True)
    return _models


def tts(text, voice, style):
    for model in models():
        if all((k, model) in DEAD_MODEL for k in KEYS):
            continue
        try:
            return tts_model(text, voice, style, model)
        except RuntimeError as e:
            print(" ", model, "->", str(e)[:120], flush=True)
    raise RuntimeError("sab model ka kota khatam")


def tts_model(text, voice, style, model):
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
            if (k, model) in DEAD_MODEL:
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
                if r.status_code == 429:  # kaun sa kota, kitna: saaf likho
                    q = re.findall(r'"(?:quotaId|quotaValue|quotaMetric)":\s*"([^"]+)"', r.text)
                    print("   429:", k[-4:], model, q[:6], flush=True)
                if r.status_code in (400, 404) and "interactions" not in url:
                    continue  # doosra roop try
                if r.status_code == 429 and "day" not in r.text.lower():
                    break  # minute limit: agli key
                if r.status_code in (429, 401, 403):
                    DEAD_MODEL.add((k, model))
                break
        if all((k, model) in DEAD_MODEL for k in KEYS):
            break
        print("  minute limit, 65s ruko", flush=True)
        time.sleep(65)
    raise RuntimeError("TTS fail: " + last)


def trim(a):
    idx = np.flatnonzero(np.abs(a) > .006)
    return a[max(0, idx[0] - 600):idx[-1] + 1400] if idx.size else a


def split_by_silence(a, n, weights=None):
    """Ek lambi awaaz ko n hisson mein kaato, sabse lambe thehraav par (Bakra News wala tareeka)."""
    if n == 1:
        return [a]
    hop = SR // 100
    e = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a) - hop, hop)])
    quiet = e < max(.01, e.max() * .04)
    gaps, s0 = [], None
    for k, q in enumerate(quiet):
        if q and s0 is None:
            s0 = k
        if not q and s0 is not None:
            if k - s0 >= 12:
                gaps.append((k - s0, (s0 + k) // 2))
            s0 = None
    if len(gaps) < n - 1:
        raise ValueError(f"{n - 1} thehraav chahiye, mile {len(gaps)}")
    if weights:  # har line ki lambai ke hisaab se andaaze wali jagah ke paas ka lamba thehraav
        tot = len(e)
        exp = np.cumsum(weights)[:-1] / sum(weights) * tot
        cuts, last = [], -1
        for b in exp:
            cand = [(g - .12 * abs(c - b), c) for g, c in gaps if c > last]
            if not cand:
                raise ValueError("thehraav kam pade")
            last = max(cand)[1]
            cuts.append(last)
    else:
        cuts = sorted(c for _, c in sorted(gaps, reverse=True)[:n - 1])
    pts = [0] + [c * hop for c in cuts] + [len(a)]
    return [a[pts[k]:pts[k + 1]] for k in range(n)]


def save(i, a):
    with wave.open(str(out / f"voice{i}.wav"), "wb") as w:
        w.setparams((1, 2, SR, 0, "NONE", "x")); w.writeframes((np.clip(a, -1, 1) * 32767).astype("<i2").tobytes())


old = json.loads((cache / "lines.json").read_text()) if cache and (cache / "lines.json").exists() else []
done = [None] * len(cfg["lines"])  # lines.json: sirf bani hui line
todo = {}
for i, (who, mood, text) in enumerate(cfg["lines"]):
    hit = next((j for j, r in enumerate(old) if r == [who, mood, text] and (cache / f"voice{j}.wav").exists()), None)
    if hit is not None:
        (out / f"voice{i}.wav").write_bytes((cache / f"voice{hit}.wav").read_bytes()); print("reuse", i)
        done[i] = [who, mood, text]
    else:
        todo.setdefault(who, []).append(i)
(out / "lines.json").write_text(json.dumps(done, ensure_ascii=False, indent=1))

for who, idx in todo.items():
    rows = [cfg["lines"][i] for i in idx]
    style = cfg["styles"][who]
    if len(idx) > 1:
        style += (" Speak these lines in order, with a full one-second pause after each line. Mood per line: "
                  + "; ".join(f"{k + 1}) {cfg.get('moods', {}).get(r[1], 'natural').strip()}" for k, r in enumerate(rows))
                  + ". Say the written words exactly, nothing added or dropped.")
    else:
        style += cfg.get("moods", {}).get(rows[0][1], "")
    a = tts("\n\n".join(r[2] for r in rows) + "\n", cfg["voices"][who], style)
    print(who, len(idx), "lines ek call mein:", round(len(a) / SR, 2), "sec", flush=True)
    try:
        parts = split_by_silence(a, len(idx), [len(r[2]) for r in rows])
        for r, p in zip(rows, parts):
            exp = len(r[2]) * .06
            if not (.3 * exp < len(p) / SR < 3 * exp):
                raise ValueError("hisse ki lambai gadbad")
    except ValueError as e:  # kaatna theek na baithe: poori awaaz bhi rakh lo, tab line-line
        save(100 + idx[0], a)
        print(" ", who, "kaat nahi paaye:", e, "- line-line bana rahe", flush=True)
        parts = [trim(tts(r[2], cfg["voices"][who], cfg["styles"][who] + cfg.get("moods", {}).get(r[1], ""))) for r in rows]
    for i, r, p in zip(idx, rows, parts):
        save(i, trim(p)); done[i] = r
        print("line", i, who, r[1], round(len(trim(p)) / SR, 2), "sec", flush=True)
    (out / "lines.json").write_text(json.dumps(done, ensure_ascii=False, indent=1))
