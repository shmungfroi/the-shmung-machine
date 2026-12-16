"""Limiter / overload signature on a real recording (numbers only).
For each channel: sample-peak dBFS; count of samples above -6/-4/-3/-2.8 dBFS; distribution of 10 ms block
peaks near the top (a brick-wall-ish limiter piles block peaks up just under its ceiling; an unlimited signal
thins out smoothly); and the 'crest-ceiling' ratio = (block peaks within 0.5 dB of the max) / (within 0.5-3 dB).
  python3 peaks.py FILE.wav"""
import sys, pathlib, numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1])); import detect_clicks as d
x, sr = d.load(sys.argv[1]); B = int(.01*sr)
for c in (0, 1):
    a = np.abs(x[c]); pk = 20*np.log10(a.max())
    cnt = {th: int((a > 10**(th/20)).sum()) for th in (-6, -4, -3, -2.8)}
    nb = len(a)//B; bp = 20*np.log10(a[:nb*B].reshape(nb, B).max(1)+1e-9)
    top = bp.max(); n1 = int((bp > top-.5).sum()); n2 = int(((bp <= top-.5) & (bp > top-3)).sum())
    hist = [int(((bp > top-k-1) & (bp <= top-k)).sum()) for k in range(0, 8)]
    print(f"{pathlib.Path(sys.argv[1]).name} {'LR'[c]} peak {pk:.2f} dBFS  samples above -6/-4/-3/-2.8: {cnt}  10 ms block peaks per 1 dB band below max: {hist}  top-0.5dB / 0.5-3dB = {n1}/{n2}")
