"""Golu ki awaaz: har line ke kai take, asli Golu se pehchaan (resemblyzer) milakar sabse kareeb wala chuno.
Usage: golu_pick.py config.json out_dir ref_dir old_dir"""
import sys, json, glob, os
from pathlib import Path
src = Path("postal_voice/tts.py").read_text().split("\nold = json.loads")[0]
exec(src)
import librosa
from resemblyzer import VoiceEncoder, preprocess_wav
ref_dir, old_dir = sys.argv[3], sys.argv[4]
enc = VoiceEncoder("cpu", verbose=False)
def emb(f): return enc.embed_utterance(preprocess_wav(f))
def f0(f):
    y, sr = librosa.load(f, sr=16000); p, v, _ = librosa.pyin(y, fmin=90, fmax=500, sr=sr); return float(np.nanmedian(p))
R = {f: emb(f) for f in sorted(glob.glob(ref_dir + "/*.wav"))}
clean = [e for f, e in R.items() if "reel35k" not in f]; reel = [e for f, e in R.items() if "reel35k" in f]
mean = lambda L: (lambda m: m / np.linalg.norm(m))(np.mean(L, axis=0))
C, K = mean(clean), mean(reel)
def score(f):
    e = emb(f); return round(float(e @ C), 3), round(float(e @ K), 3), round(f0(f))
for f, e in R.items(): print("REF", os.path.basename(f), round(float(e @ C), 3), round(float(e @ K), 3), round(f0(f)), flush=True)
for f in sorted(glob.glob(old_dir + "/*.wav")): print("PURANA", os.path.basename(f), *score(f), flush=True)
res = []
for li, L in enumerate(cfg["lines"]):
    n = 0
    for k in range(L["max"]):
        text = L["texts"][k % len(L["texts"])]
        a = trim(tts(text, cfg["voice"], cfg["style"])); f = out / f"l{li}_t{k}.wav"
        with wave.open(str(f), "wb") as w:
            w.setparams((1, 2, SR, 0, "NONE", "x")); w.writeframes((np.clip(a, -1, 1) * 32767).astype("<i2").tobytes())
        s = score(str(f)); res.append([li, k, text, *s, round(len(a) / SR, 2)]); print("TAKE", *res[-1], flush=True)
        (out / "scores.json").write_text(json.dumps(res, ensure_ascii=False))
        n += s[0] >= .865 and s[1] >= .77 and 205 <= s[2] <= 300
        if n >= L.get("good", 1): break
