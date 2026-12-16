"""Is an echo present? Normalised autocorrelation of the (mono-summed) signal over lags 60 ms-4 s, in windows.
Prints per window: RMS (dBFS), best lag (ms) and its normalised correlation, and the 2nd-best lag.
A running Daybreak echo shows a stable peak at the echo time (plus ~6.7 ms loop latency); a dry voice alone does not.
  python3 echo_lag.py FILE.wav START END STEP WIN   (seconds)"""
import sys, pathlib, numpy as np
from scipy.signal import fftconvolve
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1])); import detect_clicks as d
x, sr = d.load(sys.argv[1]); m = x.mean(0)
a, b, step, win = map(float, sys.argv[2:6])
ds = 4; y = m[::1]  # full rate correlation via FFT on a decimated copy for speed
t = a
while t + win <= b + 1e-9:
    s = m[int(t*sr):int((t+win)*sr)]; s = s - s.mean()
    s4 = s[::ds]
    ac = fftconvolve(s4, s4[::-1], mode="full")[len(s4)-1:]
    ac /= ac[0] + 1e-12
    lags = np.arange(len(ac))*ds/sr
    ok = (lags > .06) & (lags < min(4, win*.6))
    idx = np.where(ok)[0]; best = idx[np.argmax(ac[idx])]
    mask = idx[np.abs(lags[idx]-lags[best]) > .03]; sec = mask[np.argmax(ac[mask])] if len(mask) else best
    rms = 20*np.log10(np.sqrt((s**2).mean())+1e-9)
    print(f"{pathlib.Path(sys.argv[1]).name} {t:6.1f}-{t+win:5.1f} s  rms {rms:6.1f}  best lag {lags[best]*1000:7.1f} ms r={ac[best]:.2f}   2nd {lags[sec]*1000:7.1f} ms r={ac[sec]:.2f}")
    t += step
