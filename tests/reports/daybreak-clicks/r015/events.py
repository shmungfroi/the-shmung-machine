"""R015 AUDIO-01 event analysis on a real recording. Prints NUMBERS ONLY (no audio, no excerpts saved).

  python3 events.py FILE.wav START_S END_S [--ch L|R|both] [--floor 0.004]

For each detected sharp event (detect_clicks.py rule) in the window it reports, per channel:
  t (s), sample index, gap to previous event (samples and ms), |d2| at the event in L and R (panning check),
  step ratio = largest one-sample jump within +/-0.5 ms of the event / median one-sample jump in the
  surrounding 10 ms (a true discontinuity is >> 1; band-limited pulses such as glottal closures stay low),
  local RMS (dBFS, 5 ms).
Then, for runs of 3+ events with near-equal gaps, a repetition test: the normalised cross-correlation of
one period with the next (best of +/-3 samples lag, seam +/-0.5 ms excluded). A buffer loop replays the same
samples: ~0.99+. A sung/spoken pitch period: typically 0.8-0.97 and the period drifts. Square ring modulation
or crushing: content does not repeat unless the source does.
Also counts, in the window: runs of 3+ identical consecutive samples (crusher staircase / hold), runs of 16+
exact zeros (dropout), and exact repeats of aligned 128-sample blocks (render quantum repeats).
"""
import sys, pathlib, numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import detect_clicks as d

def runs(a, minlen):
    """lengths of runs of identical consecutive values (>= minlen), and how many are exact zeros"""
    if len(a) < 2: return [], 0
    eq = np.concatenate([[False], a[1:] == a[:-1]])
    out, zeros, n = [], 0, 0
    for i in range(len(a)):
        if eq[i]: n += 1
        else:
            if n + 1 >= minlen:
                out.append(n + 1); zeros += a[i-1] == 0
            n = 0
    return out, zeros

def ncc(a, b):
    a = a - a.mean(); b = b - b.mean()
    den = np.sqrt((a*a).sum()*(b*b).sum())
    return float((a*b).sum()/den) if den > 0 else 0.0

def analyse(x, sr, t0, t1, chans, floor=0.004, quiet=False):
    i0, i1 = int(t0*sr), int(t1*sr)
    seg = x[:, i0:i1]
    res = {}
    for c in chans:
        ci = "LR".index(c)
        ev = [(i0+i, v) for i, v in d.detect(seg[ci], sr, floor=floor)]
        rows = []
        prev = None
        for i, v in ev:
            w = int(.0005*sr); W = int(.005*sr)
            d1 = np.abs(np.diff(x[ci, i-W:i+W]))
            core = d1[W-w:W+w]; ring = np.concatenate([d1[:W-w], d1[W+w:]])
            step = core.max()/(np.median(ring)+1e-9)
            d2L = abs(x[0, i]-2*x[0, i-1]+x[0, i-2]); d2R = abs(x[1, i]-2*x[1, i-1]+x[1, i-2])
            rms = 20*np.log10(np.sqrt((x[ci, i-120:i+120]**2).mean())+1e-9)
            rows.append(dict(t=i/sr, i=i, gap=(i-prev) if prev else None, d2=v, d2L=d2L, d2R=d2R, step=step, rms=rms))
            prev = i
        # repetition test over runs of near-equal gaps
        reps = []
        for k in range(1, len(rows)-1):
            g1, g2 = rows[k]["gap"], rows[k+1]["gap"]
            if g1 and g2 and abs(g1-g2) <= max(3, .02*g1) and g1 > int(.002*sr):
                P = g1; a0 = rows[k]["i"]; b0 = rows[k+1]["i"]; m = int(.0005*sr)
                best = max(ncc(x[ci, a0+m:a0+P-m], x[ci, b0+m+l:b0+P-m+l]) for l in range(-3, 4))
                h1 = np.diff(x[ci]); bestHF = max(ncc(h1[a0+m:a0+P-m], h1[b0+m+l:b0+P-m+l]) for l in range(-3, 4))
                reps.append((rows[k]["t"], P, best, bestHF))
        # seam-shape test: the high-passed waveform (d2) in +/-0.5 ms around each event of an equal-gap run,
        # correlated with the run's first event. A loop seam replays the SAME two samples every period, so the
        # local shape (and |d2|) repeats almost exactly even when other layers change the period-to-period NCC.
        shapes = []
        def d2w(i, h=int(.0005*sr)):
            y = x[ci, i-h-2:i+h+1]; return y[2:]-2*y[1:-1]+y[:-2]
        k = 1
        while k < len(rows):
            j = k
            while j+1 < len(rows) and rows[j+1]["gap"] and abs(rows[j+1]["gap"]-rows[k]["gap"]) <= max(3, .02*rows[k]["gap"]): j += 1
            if j-k >= 2:
                ref = d2w(rows[k-1]["i"])
                vals = [max(ncc(ref, d2w(rows[m]["i"]+l)) for l in range(-2, 3)) for m in range(k, j+1)]
                mags = [rows[m]["d2"] for m in range(k-1, j+1)]
                shapes.append((round(rows[k-1]["t"], 4), rows[k]["gap"], j-k+2, round(float(np.median(vals)), 3), round(float(np.std(mags)/np.mean(mags)), 3)))
            k = j+1
        rl, rz = runs(seg[ci], 3)
        zl, zz = runs(seg[ci], 16)
        # aligned 128-sample block repeats (recorder starts on a render-quantum boundary)
        nb = len(seg[ci])//128; B = x[ci, (i0//128)*128:(i0//128)*128+nb*128].reshape(nb, 128)
        brep = int(sum(1 for k in range(1, nb) if np.any(B[k]) and np.array_equal(B[k], B[k-1])))
        res[c] = dict(events=rows, reps=reps, shapes=shapes, runs3=len(rl), runs3_max=max(rl) if rl else 0,
                      zero_runs16=zz, block_repeats=brep)
        if not quiet:
            print(f"== {c}  {t0:.2f}-{t1:.2f} s   events {len(rows)}   identical-sample runs>=3: {len(rl)} (longest {max(rl) if rl else 0})   "
                  f"zero runs>=16: {zz}   repeated 128-blocks: {brep}")
            for r in rows:
                g = f"{r['gap']:6d} smp {r['gap']/sr*1000:7.2f} ms" if r["gap"] else " " * 22
                print(f"  {r['t']:9.4f}  {g}  d2 L {r['d2L']:.4f} R {r['d2R']:.4f}  step x{r['step']:5.1f}  rms {r['rms']:6.1f}")
            if shapes:
                print("  equal-gap trains (start t, gap smp, events, median seam-shape NCC vs first, |d2| spread CV):", shapes)
            if reps:
                print("  period repetition (t, period smp, NCC full-band, NCC first-difference):", [(round(a, 3), p, round(b, 3), round(h, 3)) for a, p, b, h in reps])
    return res

if __name__ == "__main__":
    a = [s for s in sys.argv[1:] if not s.startswith("--")]
    ch = sys.argv[sys.argv.index("--ch")+1] if "--ch" in sys.argv else "both"
    fl = float(sys.argv[sys.argv.index("--floor")+1]) if "--floor" in sys.argv else 0.004
    if ch in a: a.remove(ch)
    if str(fl) in a: a.remove(str(fl))
    x, sr = d.load(a[0])
    analyse(x, sr, float(a[1]), float(a[2]), "LR" if ch == "both" else ch, floor=fl)
