"""Click detector for Daybreak renders and recordings (read-only analysis).

  python3 tests/reports/daybreak-clicks/detect_clicks.py FILE.wav|FILE.npy [EVENTS.json] [--json OUT]

Per channel: second difference d2[n] = x[n] - 2x[n-1] + x[n-2]. For smooth musical content d2 is
tiny (a 220 Hz sine at 0.3 gives 0.0002; 880 Hz at 0.5 gives 0.007); a step discontinuity of size s
gives |d2| ~ s. A click is |d2| above BOTH 8x the local median |d2| (41 ms window) AND an absolute floor
(default 0.004, i.e. a step of about -48 dBFS). Hits closer than 3 ms are one click.
Prints the click count, the most common intervals between consecutive clicks, and, when the harness's
events JSON is given, which fragment edge each click sits on (from 1.5 ms before to 4.5 ms after it;
the crush stage's oversampling delays its output by 2.67 ms in Chrome).
Works on the owner's WAV too: python3 detect_clicks.py shmung_recording_20261216-2231.wav
"""
import sys, json, wave, pathlib, collections
import numpy as np
from scipy.ndimage import median_filter

def load(path):
    p = pathlib.Path(path)
    if p.suffix == ".npy":
        return np.load(p).astype(np.float64), 48000
    with wave.open(str(p)) as w:
        sr, ch, n, sw = w.getframerate(), w.getnchannels(), w.getnframes(), w.getsampwidth()
        raw = w.readframes(n)
    assert sw == 2, "16-bit WAV expected"
    x = np.frombuffer(raw, dtype="<i2").astype(np.float64).reshape(-1, ch).T / 32768.0
    return x, sr

def detect(x, sr, floor=0.004, k=8.0, merge_ms=3.0):
    d2 = np.zeros_like(x); d2[2:] = x[2:] - 2*x[1:-1] + x[:-2]
    a = np.abs(d2)
    win = int(sr*0.041) | 1
    # median over a decimated copy for speed, then expanded back
    dec = 16
    med = median_filter(a[::dec], size=max(3, win//dec), mode="nearest")
    med = np.repeat(med, dec)[:len(a)]
    hit = np.where((a > k*med) & (a > floor))[0]
    clicks = []
    for i in hit:
        if clicks and i - clicks[-1][0] < merge_ms*sr/1000:
            if a[i] > clicks[-1][1]: clicks[-1] = (clicks[-1][0], a[i])
            continue
        clicks.append((int(i), float(a[i])))
    return clicks

def edges(events):
    out = []
    for e in events:
        w, rate, bd = e["when"], e["rate"] or 1, e["bufDur"] or 0
        if w is None: continue
        out.append((w, "fragment start"))
        stop = e["stop"] if e["stop"] is not None else w + bd/rate
        if e["loop"]:
            period = e["loopEnd"]/rate; t = w + period
            while t < stop - 1e-4:
                out.append((t, f"stutter loop seam ({period*1000:.1f} ms period)")); t += period
            out.append((stop, "stutter stop"))
        else:
            out.append((w + bd/rate, "buffer end (release not finished)"))
    out.sort()
    return out

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    jout = sys.argv[sys.argv.index("--json")+1] if "--json" in sys.argv else None
    if jout in args: args.remove(jout)
    x, sr = load(args[0])
    events = json.loads(pathlib.Path(args[1]).read_text())["events"] if len(args) > 1 else None
    E = edges(events) if events else []
    Et = np.array([e[0] for e in E]) if E else np.array([])
    report = {"file": args[0], "sr": sr, "channels": []}
    for c, name in enumerate(["L", "R"][:x.shape[0]]):
        cl = detect(x[c], sr)
        times = np.array([i/sr for i, _ in cl])
        iv = np.diff(times)*1000
        hist = collections.Counter(np.round(iv, 1)).most_common(8)
        attr = collections.Counter()
        for t in times:
            if len(Et):
                # a click may sit up to 4.5 ms after its edge: the crush WaveShaper's oversampling adds
                # 128 samples (2.67 ms) of latency in Chrome (measured), plus the filter's group delay
                dt = t - Et; ok = np.where((dt > -0.0015) & (dt < 0.0045))[0]
                attr[E[ok[np.argmin(np.abs(dt[ok]))]][1].split(" (")[0] if len(ok) else "no fragment edge (-1.5..+4.5 ms)"] += 1
        print(f"{pathlib.Path(args[0]).name} [{name}] clicks: {len(cl)}  per second: {len(cl)/(x.shape[1]/sr):.2f}")
        if len(cl): print(f"   largest |d2|: {max(v for _, v in cl):.4f}   median |d2| of clicks: {np.median([v for _, v in cl]):.4f}")
        if hist: print("   commonest intervals (ms, count):", hist)
        if attr: print("   attribution:", dict(attr))
        report["channels"].append({"name": name, "clicks": [[round(i/sr, 5), round(v, 5)] for i, v in cl],
                                   "intervals_ms": [round(v, 2) for v in iv.tolist()], "attribution": dict(attr)})
    if jout: pathlib.Path(jout).write_text(json.dumps(report, indent=1))
    return report

if __name__ == "__main__":
    main()
