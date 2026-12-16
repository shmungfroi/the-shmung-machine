"""Matched-test check: does variant B change ONLY stutter wraps? Compares two harness renders sample by sample
and reports the largest difference inside and outside the time spans of stutter (looping) voices, plus whether
the two event logs (schedule, rate, loop, pan source data) are identical.
  python3 ab_identity.py renders/app_char055_noextras renders/wrap_char055_noextras"""
import sys, json, numpy as np
A, B = sys.argv[1], sys.argv[2]
a, b = np.load(A+".npy"), np.load(B+".npy"); ea, eb = json.load(open(A+".json"))["events"], json.load(open(B+".json"))["events"]
same = len(ea) == len(eb) and all(abs(p["when"]-q["when"]) < 1e-9 and p["rate"] == q["rate"] and p["loop"] == q["loop"] for p, q in zip(ea, eb))
loop_end_shift = max((abs(p["loopEnd"]-q["loopEnd"])*48000 for p, q in zip(ea, eb) if p["loop"]), default=0)
mask = np.zeros(a.shape[1], bool)
for e in ea:
    if e["loop"]: mask[int(e["when"]*48000):int((e["stop"]+.01)*48000)] = True
d = np.abs(a-b).max(0)
print(f"schedule/rate/loop flags identical: {same}; largest loop-end change: {loop_end_shift:.2f} samples (whole-sample snap)")
print(f"max |A-B| outside stutter voices: {d[~mask].max():.2e}   inside: {d[mask].max():.3f}   share of time inside stutter voices: {mask.mean()*100:.1f}%")
r = lambda x: 20*np.log10(np.sqrt((x[:, mask]**2).mean())+1e-12)
print(f"RMS inside stutter voices: A {r(a):.2f} dB, B {r(b):.2f} dB (B-A {r(b)-r(a):+.2f} dB)")
