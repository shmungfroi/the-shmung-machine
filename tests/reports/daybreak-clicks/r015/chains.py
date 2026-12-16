"""Interleaved trains (timing residual = std of event times about a straight-line fit: a buffer loop or an\noscillator keeps it at about the detector's +/-0.5-sample quantisation; a voice's pitch period jitters and drifts): for a window, find chains of events spaced by one fixed period (+/-3 samples), so two loops
running at once (e.g. 57.5 and 106.7 ms) can be separated. Reports each chain >= 3 events with its period, the
seam-shape NCC vs the chain's first event and the |d2| spread. Numbers only.
  python3 chains.py FILE.wav START END CH [PERIOD_SAMPLES ...]   (no periods: try every observed gap 2-200 ms)"""
import sys, pathlib, numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import events as E, detect_clicks as d
x, sr = d.load(sys.argv[1]); t0, t1, ch = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
ci = "LR".index(ch)
ev = [(int(t0*sr)+i, v) for i, v in d.detect(x[ci, int(t0*sr):int(t1*sr)], sr, merge_ms=1.0)]
idx = np.array([i for i, _ in ev]); mag = dict(ev)
periods = [int(p) for p in sys.argv[5:]] or sorted({int(b-a) for k, a in enumerate(idx) for b in idx[k+1:k+12] if .002*sr <= b-a <= .2*sr})
def d2w(i, h=int(.0005*sr)):
    y = x[ci, i-h-2:i+h+1]; return y[2:]-2*y[1:-1]+y[:-2]
seen = set(); out = []
for P in periods:
    for s in idx:
        if (s, P) in seen: continue
        chain = [s]
        while True:
            nxt = idx[np.abs(idx-(chain[-1]+P)) <= 3]
            if not len(nxt): break
            chain.append(int(nxt[0]))
        if len(chain) >= 4:
            for c in chain: seen.add((c, P))
            ref = d2w(chain[0]); sh = [max(E.ncc(ref, d2w(c+l)) for l in range(-2, 3)) for c in chain[1:]]
            m = [mag[c] for c in chain]
            k = np.arange(len(chain)); fit = np.polyfit(k, chain, 1); res = float(np.std(np.array(chain)-np.polyval(fit, k)))
            out.append((round(chain[0]/sr, 4), P, round(P/sr*1000, 2), len(chain), round(float(np.median(sh)), 3), round(float(np.std(m)/np.mean(m)), 3), round(float(fit[0]), 2), round(res, 2)))
out.sort(key=lambda r: -r[3])
keep = []
for r in out:
    if not any(abs(r[0]-k[0]) < .002 and (k[1] % r[1] == 0 or r[1] % k[1] == 0) for k in keep): keep.append(r)
print(f"{pathlib.Path(sys.argv[1]).name} {ch} {t0}-{t1} s: {len(idx)} events; chains (start s, period smp, ms, events, seam-shape NCC, |d2| CV, fitted period smp, timing residual smp):")
for r in keep[:10]: print("  ", r)
