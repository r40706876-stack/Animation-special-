"""Kahani ki saari lines ek call mein; har take ki har line asli kirdaar se milao, sabse kareeb wali rakho.
Usage: story_pick.py config.json out_dir ref_dir   (ref_dir/golu_*.wav, bhaiya_*.wav, reel35k_*.wav)"""
import sys, json, glob, os, shutil
from pathlib import Path
exec(Path("postal_voice/tts.py").read_text().split("\nold = json.loads")[0])
import librosa
from resemblyzer import VoiceEncoder, preprocess_wav
enc = VoiceEncoder("cpu", verbose=False); ref = sys.argv[3]
emb = lambda f: enc.embed_utterance(preprocess_wav(f))
def mean(L): m = np.mean(L, axis=0); return m / np.linalg.norm(m)
def f0(f):
    y, sr = librosa.load(f, sr=16000); p, v, _ = librosa.pyin(y, fmin=80, fmax=500, sr=sr); return round(float(np.nanmedian(p))) if np.isfinite(p).any() else 0
res = []
for who, S in cfg["sets"].items():
    R = [emb(f) for f in sorted(glob.glob(f"{ref}/{who}_*.wav"))]; C = mean(R)
    K = mean([emb(f) for f in sorted(glob.glob(f"{ref}/reel35k_*.wav"))]) if who == "golu" else C
    n = len(S["texts"]); best = [None] * n
    style = S["style"] + " Speak these lines in order, with a full one-second pause after each line. Say the written words exactly, nothing added or dropped."
    for k in range(S["takes"]):
        try:
            parts = split_by_silence(tts("\n\n".join(S["texts"]) + "\n", S["voice"], style), n, [len(t) for t in S["texts"]])
        except Exception as e:
            print(who, "take", k, "kata nahi:", e, flush=True); continue
        for i, p in enumerate(parts):
            f = str(out / f"{who}{i}_t{k}.wav"); a = trim(p)
            with wave.open(f, "wb") as w:
                w.setparams((1, 2, SR, 0, "NONE", "x")); w.writeframes((np.clip(a, -1, 1) * 32767).astype("<i2").tobytes())
            e = emb(f); s = [round(float(e @ C), 3), round(float(e @ K), 3)]; row = [who, i, k, *s, f0(f), round(len(a) / SR, 2)]
            res.append(row); print("TAKE", *row, flush=True)
            if best[i] is None or sum(s) > best[i][0]: best[i] = (sum(s), f)
        (out / "scores.json").write_text(json.dumps(res))
        ok = all(b and b[0] >= sum(S["good"]) - (.10 if len(S["texts"][i]) < 32 else 0) for i, b in enumerate(best))
        if ok: break
    for i, b in enumerate(best):
        if b: shutil.copy(b[1], out / f"{who}{i}.wav"); print("CHUNA", who, i, os.path.basename(b[1]), round(b[0] / 2, 3), flush=True)
