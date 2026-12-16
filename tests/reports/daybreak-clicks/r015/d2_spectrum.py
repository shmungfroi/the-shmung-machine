"""Periodicity of sharp events: spectrum of the |second difference| envelope (numbers only).
A square ring modulator flips gain at twice its frequency (edges every half period); a stutter loop ticks once
per loop period; a crusher's steps follow the signal's own zero/level crossings (no fixed line).
  python3 d2_spectrum.py FILE.wav|.npy START END   -> top peaks (Hz and period ms) per channel"""
import sys, pathlib, numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1])); import detect_clicks as d
x, sr = d.load(sys.argv[1]); a, b = int(float(sys.argv[2])*sr), int(float(sys.argv[3])*sr)
for c in (0, 1):
    y = x[c, a:b]; e = np.abs(y[2:]-2*y[1:-1]+y[:-2]); e = e - e.mean()
    S = np.abs(np.fft.rfft(e*np.hanning(len(e)))); f = np.fft.rfftfreq(len(e), 1/sr)
    m = (f > 15) & (f < 2000); S, f = S[m], f[m]
    pk = [i for i in range(1, len(S)-1) if S[i] > S[i-1] and S[i] >= S[i+1]]
    pk = sorted(pk, key=lambda i: -S[i])[:6]
    base = np.median(S)
    print(f"{pathlib.Path(sys.argv[1]).name} {'LR'[c]} {sys.argv[2]}-{sys.argv[3]} s  peaks:", [(round(f[i], 1), round(1000/f[i], 2), round(S[i]/base, 1)) for i in pk])
