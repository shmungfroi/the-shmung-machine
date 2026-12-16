#!/usr/bin/env python3
"""Independent check, EXP 0.3.42 Returns: same-sound probe (export).

A project is made by driving `main` (origin/main, unpacked outside the repo) and saved as a project file there.
Variants of that file (only keys `main` itself writes) are then opened in `main` and in this build, exported
through each app's own Export button, and compared sample by sample.

  python3 probe_same_sound.py MAIN_DIR NEW_DIR OUT_JSON
"""
import copy, json, sys, tempfile
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from run import Server, App, CHROME, ARGS, set_range, render, fetch_render, open_project_file, strip
from playwright.sync_api import sync_playwright

CFG = {"keepRenders": True, "fixedImpulse": True, "noAutosave": True}
RET = ["filter", "autoFilter", "distortion", "chorus", "delay", "reverb", "compression"]


def build_on_main(br, url, tmp):
    a = App(br, url, cfg=CFG).open()
    a.start_audio(); a.tab("sequencer")
    for pad, steps in ((0, (0, 8)), (2, (4, 12)), (4, (2, 6, 10, 14)), (6, (3, 11))):
        for st in steps: a.click_step(pad, st)
    # a synth line as well (the synth is the one source that needs no sample)
    a.page.select_option("#sequenceTarget", "synth"); a.page.wait_for_timeout(200)
    cells = a.js("[...document.querySelectorAll('#sequencerGrid .seq-row button')].length")
    a.js("""()=>{const rows=[...document.querySelectorAll('#sequencerGrid .seq-row')];
        const pick=(r,s)=>rows[r]&&rows[r].querySelectorAll('button')[s]&&rows[r].querySelectorAll('button')[s].click();
        pick(11,0);pick(8,4);pick(4,8);pick(6,12);}""")
    a.page.select_option("#sequenceTarget", "drums"); a.page.wait_for_timeout(200)
    for k, v in (("distDrive", 55), ("distMix", 35), ("chorusMix", 80), ("delayMix", 25), ("reverbMix", 60), ("autoFilterMix", 70)):
        set_range(a, "#" + k, v)
    set_range(a, "#masterGain", -9)
    a.tab("mixer")
    for ch, v in (("pad-0", -60), ("pad-2", 80), ("pad-6", -100), ("drumBus", -30), ("synth", 45)):
        set_range(a, strip(ch) + " .mix-pan", v)
    set_range(a, strip("drumBus") + " .mix-level", -4); set_range(a, strip("pad-4") + " .mix-level", -7.5)
    for sel, v in (("pad-0-reverb", 60), ("pad-0-filter", 35), ("pad-2-delay", 50), ("pad-2-compression", 45), ("pad-4-chorus", 70),
                   ("pad-4-distortion", 40), ("pad-6-autoFilter", 65), ("pad-6-reverb", 30), ("drumBus-filter", 30), ("drumBus-autoFilter", 40),
                   ("drumBus-compression", 50), ("drumBus-delay", 20), ("synth-reverb", 55), ("synth-chorus", 45), ("synth-distortion", 25),
                   ("pad-0-daybreak", 70), ("pad-4-daybreak", 50), ("daybreakReturn-reverb", 60), ("daybreakReturn-delay", 35), ("daybreakReturn-distortion", 30)):
        set_range(a, f"#mix-send-{sel}", v)
    f = a.download_project(tmp / "base.ovslab")
    info = {"synth_cells": cells, "errors": list(a.errors), "app": json.loads(f.read_text()).get("app")}
    a.close()
    return f, info


def variants(base):
    out = {}
    v = copy.deepcopy(base); out["1 as saved (post sends, pans, Mix values off default)"] = (v, [])
    v = copy.deepcopy(base)
    v["pads"][0]["fxSendModes"]["reverb"] = "pre"; v["pads"][4]["fxSendModes"]["chorus"] = "pre"; v["pads"][6]["fxSendModes"]["autoFilter"] = "pre"
    v["mixer"]["drumBus"]["fxSendModes"]["compression"] = "pre"; v["mixer"]["drumBus"]["fxSendModes"]["filter"] = "pre"
    v["mixer"]["synth"]["fxSendModes"]["reverb"] = "pre"; v["pads"][0]["gainDb"] = -60; v["mixer"]["synth"]["levelDb"] = -18
    out["2 pre-fader sends, their sources pulled down"] = (v, [])
    v = copy.deepcopy(base); v["effects"]["bypass"] = True
    out["3 Effects switched off (bypass saved in the file)"] = (v, [])
    v = copy.deepcopy(base); v["pads"][0]["solo"] = True
    out["4 pad 1 soloed in the file"] = (v, [])
    v = copy.deepcopy(base); v["mixer"]["drumBus"]["solo"] = True
    out["5 Drum Bus soloed in the file"] = (v, [])
    v = copy.deepcopy(base); v["mixer"]["synth"]["solo"] = True
    out["6 Synth soloed in the file"] = (v, [])
    v = copy.deepcopy(base); v["mixer"]["drumBus"]["muted"] = True
    out["7 Drum Bus muted in the file"] = (v, [])
    v = copy.deepcopy(base)
    out["8 Daybreak delay running (pads sent to Daybreak; Daybreak Return sent to Reverb, Delay, Distortion)"] = (v, ["daybreak"])
    v = copy.deepcopy(base); v["mixer"]["daybreakReturn"]["solo"] = True
    out["9 as 8, with Daybreak Return soloed in the file"] = (v, ["daybreak"])
    v = copy.deepcopy(base); v["mixer"]["daybreakReturn"]["muted"] = True
    out["10 as 8, with Daybreak Return muted in the file"] = (v, ["daybreak"])
    v = copy.deepcopy(base); v["mixer"]["sampler"]["solo"] = True
    out["11 as 8, with Sampler soloed (an empty source) in the file"] = (v, ["daybreak"])
    v = copy.deepcopy(base); v["effects"].update({"distMix": 0, "chorusMix": 1, "delayMix": 1, "reverbMix": 1, "autoFilterMix": 0})
    out["12 Mix values at their ends (0 and 100%)"] = (v, [])
    return out


def one(br, url, f, extra):
    a = App(br, url, cfg=CFG).open()
    try:
        a.start_audio(kit=False); open_project_file(a, f)
        if "daybreak" in extra:
            a.js("document.getElementById('daybreakDelayBtn').click()"); a.page.wait_for_timeout(400)
            assert a.js("document.getElementById('daybreakDelayStatus').textContent") == "Delay running"
        r = fetch_render(a, render(a))
        r2 = fetch_render(a, render(a))
        return r, r2, list(a.errors)
    finally:
        a.close()


def main():
    mdir, ndir, outp = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    tmp = Path(tempfile.mkdtemp(prefix="shm-probe-"))
    ms, ns = Server(mdir), Server(ndir)
    res = {}
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=CHROME, headless=True, args=ARGS)
        f, info = build_on_main(br, ms.url, tmp)
        base = json.loads(f.read_text())
        res["_made_by"] = info
        res["_mixer_keys_in_file"] = sorted(base["mixer"].keys())
        # kept for the live probe: the same project, and one with the two sweeping effects (Chorus, Auto Filter) and Daybreak left unfed
        (outp.parent / "base.ovslab").write_text(json.dumps(base))
        lv = copy.deepcopy(base)
        for d in lv["pads"] + [lv["mixer"][k] for k in ("drumBus", "sampler", "synth", "live", "daybreakReturn")]:
            for k in ("chorus", "autoFilter"):
                if d.get("fxSends"): d["fxSends"][k] = 0
            if "daybreakSend" in d: d["daybreakSend"] = 0
        (outp.parent / "live.ovslab").write_text(json.dumps(lv))
        ds = copy.deepcopy(lv); ds["mixer"]["daybreakReturn"]["solo"] = True
        (outp.parent / "live-daybreak-solo.ovslab").write_text(json.dumps(ds))
        for name, (v, extra) in variants(base).items():
            vf = tmp / "v.ovslab"; vf.write_text(json.dumps(v))
            M, M2, me = one(br, ms.url, vf, extra)
            N, N2, ne = one(br, ns.url, vf, extra)
            n = min(len(M[0]), len(N[0]))
            d = max(float(np.abs(M[c][:n] - N[c][:n]).max()) for c in (0, 1))
            self_m = max(float(np.abs(M[c] - M2[c]).max()) for c in (0, 1))
            rms = float(np.sqrt((np.mean(M[0] ** 2) + np.mean(M[1] ** 2)) / 2)); peak = max(float(np.abs(M[c]).max()) for c in (0, 1))
            rmsn = float(np.sqrt((np.mean(N[0] ** 2) + np.mean(N[1] ** 2)) / 2))
            side = float(np.sqrt(np.mean((M[0] - M[1]) ** 2)))
            res[name] = {"len_main": len(M[0]), "len_new": len(N[0]), "max_diff": d, "main_vs_main_again": self_m, "main_rms": rms, "new_rms": rmsn,
                         "main_peak": peak, "left_minus_right_rms": side, "errors_main": me, "errors_new": ne}
            print(f"{name}: max diff {d:.3g} (main twice: {self_m:.3g}); main rms {rms:.4f} new rms {rmsn:.4f} peak {peak:.3f}; L-R rms {side:.4f}; lens {len(M[0])}/{len(N[0])}; errors {me + ne}", flush=True)
        br.close()
    ms.stop(); ns.stop()
    outp.write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
