"""Whole-file survey of sharp events in a real recording (numbers only).

  python3 survey.py FILE.wav [--floor 0.004]

Splits the file into 2 s windows and runs events.analyse() on each channel. Reports: events, events per
second, how many events sit in equal-gap trains (3+ events, gap 2-200 ms, gaps within 2% or 3 samples),
how many of those trains have a repeating seam (median seam-shape NCC >= 0.95 and |d2| spread CV <= 0.3:
the signature of a buffer loop replaying the same samples), and the commonest train periods.
"""
import sys, pathlib, collections, numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import events as E, detect_clicks as d

def survey(path, floor=0.004):
    x, sr = d.load(path); T = x.shape[1]/sr
    out = {}
    for c in "LR":
        n = 0; trains = []; t = 0.05
        while t < T-0.05:
            r = E.analyse(x, sr, t, min(T-0.01, t+2.0), c, floor=floor, quiet=True)[c]
            n += len(r["events"])
            for (t0, gap, cnt, shape, cv) in r["shapes"]:
                if int(.002*sr) <= gap <= int(.2*sr): trains.append((t0, gap, cnt, shape, cv))
            t += 2.0
        loopish = [tr for tr in trains if tr[3] >= .95 and tr[4] <= .3]
        out[c] = dict(events=n, per_s=n/T, trains=len(trains), train_events=sum(tr[2] for tr in trains),
                      loop_trains=len(loopish), loop_events=sum(tr[2] for tr in loopish),
                      periods=collections.Counter(tr[1] for tr in loopish).most_common(8),
                      first=[(round(a, 2), g, k) for a, g, k, _, _ in loopish[:6]])
        o = out[c]
        print(f"{pathlib.Path(path).name} [{c}] {T:.1f} s  events {n} ({o['per_s']:.2f}/s)  in equal-gap trains {o['train_events']} ({len(trains)} trains)  "
              f"loop-seam-like {o['loop_events']} ({o['loop_trains']} trains)  commonest loop periods (smp,count) {o['periods']}  first {o['first']}")
    return out

if __name__ == "__main__":
    fl = float(sys.argv[sys.argv.index("--floor")+1]) if "--floor" in sys.argv else 0.004
    survey(sys.argv[1], fl)
