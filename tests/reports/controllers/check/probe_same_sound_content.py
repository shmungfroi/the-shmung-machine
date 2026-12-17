"""Was every kind of source really in the same-sound render? Mute each of Drum Bus, Sampler and Synth in turn (on this branch) and see the export change."""
from common import *
import numpy as np, importlib.util, types
src = open(HERE / "probe_same_sound.py").read().split("def export(a")[0]
ns = {}; exec(src, ns)
with sync_playwright() as p:
    br = browser(p); srv = R.Server(ROOT)
    a = R.App(br, srv.url, cfg=R.R_CFG).open(); ns["build"](a)
    base = R.fetch_render(a, R.render(a))
    for ch in ("drumBus", "sampler", "synth"):
        a.js("c=>document.querySelector(`.mixer-strip[data-mixer-channel='${c}'] .mute`).click()", ch); a.page.wait_for_timeout(150)
        r = R.fetch_render(a, R.render(a)); d = max(float(np.abs(base[c] - r[c]).max()) for c in (0, 1))
        print(f"muting {ch} changes the export by up to {d:.3f} (so it {'was' if d > 1e-3 else 'WAS NOT'} sounding)")
        a.js("c=>document.querySelector(`.mixer-strip[data-mixer-channel='${c}'] .mute`).click()", ch); a.page.wait_for_timeout(150)
    a.close(); br.close(); srv.stop()
