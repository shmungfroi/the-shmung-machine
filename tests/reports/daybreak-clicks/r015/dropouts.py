"""Dropout scan on a real recording (numbers only): runs of >=16 exact-zero samples and exact repeats of
consecutive aligned 128-sample render blocks (non-silent), with the RMS just before and after each. Zero runs where both sides are below -50 dBFS (silence) are only counted.
  python3 dropouts.py FILE.wav"""
import sys, pathlib, numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1])); import detect_clicks as d
x, sr = d.load(sys.argv[1]); q = np.round(x*32768).astype(np.int32)
for c in (0, 1):
    quiet = 0
    a = q[c]; z = (a == 0).astype(np.int8); dz = np.diff(np.concatenate([[0], z, [0]]))
    st, en = np.where(dz == 1)[0], np.where(dz == -1)[0]
    for s, e in zip(st, en):
        if e-s >= 16 and s > 480:
            pre = 20*np.log10(np.sqrt((x[c, max(0, s-480):s]**2).mean())+1e-9); post = 20*np.log10(np.sqrt((x[c, e:e+480]**2).mean())+1e-9)
            if max(pre, post) < -50: quiet += 1; continue
            print(f"{pathlib.Path(sys.argv[1]).name} {'LR'[c]} zero run {e-s} smp at {s/sr:.4f} s  rms before {pre:.1f} after {post:.1f} dBFS")
    print(f"{pathlib.Path(sys.argv[1]).name} {'LR'[c]} zero runs >=16 in near-silence (both sides below -50 dBFS, ignored): {quiet}")
    nb = len(a)//128; B = a[:nb*128].reshape(nb, 128)
    rep = [k for k in range(1, nb) if np.abs(B[k]).max() > 8 and np.array_equal(B[k], B[k-1])]
    print(f"{pathlib.Path(sys.argv[1]).name} {'LR'[c]} repeated non-silent 128-blocks: {len(rep)}")
