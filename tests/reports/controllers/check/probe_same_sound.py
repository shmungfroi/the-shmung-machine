"""Independent same-sound probe: `origin/main` (EXP 0.3.42 Returns) against this branch, MIDI never enabled, no controller.
Not the builders' r10: a different project, built by hand IN EACH BUILD with the same clicks (so the build path is compared too),
plus a file saved by main opened in both, plus Daybreak running. Each is exported with the app's own Export button, twice per
build, and compared sample by sample. Yardstick: how much main differs from itself."""
from common import *
import numpy as np, tempfile, hashlib

def build(a):
    a.start_audio(); a.set_tempo(97)
    a.tab("keyboard"); a.page.select_option("#samplerPadTransferSelect", index=3); a.js("document.getElementById('samplerCopyPadBtn').click()"); a.page.wait_for_timeout(300)
    a.tab("sequencer")
    for pad, steps in ((0, (0, 6, 10)), (1, (4, 12)), (3, (2, 7, 13)), (5, (0, 2, 4, 6, 8, 10, 12, 14)), (9, (15,)), (12, (3, 11))):
        for st in steps: a.click_step(pad, st)
    pick = """(cells)=>{const rows=[...document.querySelectorAll('#sequencerGrid .seq-row')];for(const [r,s] of cells){const b=rows[r]&&rows[r].querySelectorAll('button')[s];if(b)b.click();}return rows.length}"""
    a.page.select_option("#sequenceTarget", "sampler"); a.page.wait_for_timeout(200)
    ns = a.js(pick, [[2, 1], [5, 5], [7, 9], [3, 14]])
    a.page.select_option("#sequenceTarget", "synth"); a.page.wait_for_timeout(200)
    a.js(pick, [[10, 0], [9, 3], [6, 8], [1, 11], [4, 12]])
    a.page.select_option("#sequenceTarget", "drums"); a.page.wait_for_timeout(200)
    R.set_range(a, "#swingRange", 40)
    for k, v in (("distDrive", 30), ("distMix", 45), ("chorusMix", 60), ("delayMix", 35), ("reverbMix", 50), ("autoFilterMix", 55)):
        R.set_range(a, "#" + k, v)
    R.set_range(a, "#masterGain", -8)
    a.tab("synth")
    for k, v in (("synthAttack", None), ("synthCutoff", None)):
        pass
    a.tab("mixer")
    for ch, v in (("pad-1", 70), ("pad-5", -45), ("sampler", 30), ("synth", -55), ("drumBus", 10)):
        R.set_range(a, R.strip(ch) + " .mix-pan", v)
    R.set_range(a, R.strip("drumBus") + " .mix-level", -3); R.set_range(a, R.strip("sampler") + " .mix-level", -5); R.set_range(a, R.strip("reverbReturn") + " .mix-level", -4)
    for sel, v in (("pad-0-reverb", 40), ("pad-1-delay", 60), ("pad-3-chorus", 55), ("pad-5-filter", 45), ("pad-12-distortion", 50), ("drumBus-compression", 60),
                   ("sampler-reverb", 65), ("sampler-delay", 30), ("synth-chorus", 50), ("synth-autoFilter", 45), ("pad-0-daybreak", 60), ("sampler-daybreak", 40),
                   ("daybreakReturn-reverb", 50)):
        if a.js("s=>!!document.querySelector(s)", f"#mix-send-{sel}"): R.set_range(a, f"#mix-send-{sel}", v)
        else: print("  (no send control", sel, ")")
    return ns

def export(a, n=2):
    return [R.fetch_render(a, R.render(a)) for _ in range(n)]

def diff(x, y):
    if len(x[0]) != len(y[0]): return float("inf")
    return max(float(np.abs(x[c] - y[c]).max()) for c in (0, 1))

def stats(x):
    return dict(samples=len(x[0]), peak=round(max(float(np.abs(x[c]).max()) for c in (0, 1)), 4), rms=round(float(np.sqrt(np.mean(np.concatenate(x) ** 2))), 5))

def run_build(br, url, tmp, tag, files):
    out = {}
    a = R.App(br, url, cfg=R.R_CFG).open()
    try:
        build(a)
        out["built"] = export(a)
        f = a.download_project(tmp / f"{tag}.ovslab"); out["file"] = f
        a.utility(False)
        a.js("document.getElementById('daybreakDelayBtn').click()"); a.page.wait_for_timeout(500)
        out["daybreak_status"] = a.js("document.getElementById('daybreakDelayStatus').textContent")
        out["built_daybreak"] = export(a)
        out["errors"] = list(a.errors)
    finally: a.close()
    return out

def run_file(br, url, f, daybreak=False):
    a = R.App(br, url, cfg=R.R_CFG).open()
    try:
        a.start_audio(kit=False); R.open_project_file(a, f)
        if daybreak: a.js("document.getElementById('daybreakDelayBtn').click()"); a.page.wait_for_timeout(500)
        return export(a), list(a.errors)
    finally: a.close()

with sync_playwright() as p:
    br = browser(p); tmp = Path(tempfile.mkdtemp())
    ms, bs = R.Server(MAIN_DIR), R.Server(ROOT)
    M = run_build(br, ms.url, tmp, "main", None); B = run_build(br, bs.url, tmp, "branch", None)
    rows = []
    def row(name, m, b):
        own = diff(m[0], m[1]); ownb = diff(b[0], b[1]); d = max(diff(m[0], b[0]), diff(m[1], b[1]))
        st = stats(m[0]); st["first_export_main_vs_branch"] = diff(m[0], b[0]); st["second_export_main_vs_branch"] = diff(m[1], b[1])
        rows.append((name, d, own, ownb, st)); print(f"{name}: main-vs-branch {d:.3g} | main twice {own:.3g} | branch twice {ownb:.3g} | {st}", flush=True)
    row("A built by the same clicks in each build", M["built"], B["built"])
    row("B same, Daybreak delay running", M["built_daybreak"], B["built_daybreak"])
    print("daybreak status", M["daybreak_status"], "/", B["daybreak_status"], "errors", M["errors"], B["errors"])
    for nm, f in (("C file saved by main", M["file"]), ("D file saved by this branch", B["file"])):
        mm, me = run_file(br, ms.url, f); bb, be = run_file(br, bs.url, f); row(nm + ", opened in both", mm, bb)
        if me or be: print("  errors", me, be)
    mm, me = run_file(br, ms.url, M["file"], True); bb, be = run_file(br, bs.url, M["file"], True); row("E file saved by main, Daybreak running", mm, bb)
    # the two saved files, apart from the version label and time stamps
    jm, jb = json.loads(M["file"].read_text()), json.loads(B["file"].read_text())
    def walk(x, y, path, out):
        if type(x) != type(y): out.append((path, "type")); return
        if isinstance(x, dict):
            for k in sorted(set(x) | set(y)):
                if k not in x or k not in y: out.append((path + "." + k, "only in " + ("branch" if k in y else "main")))
                else: walk(x[k], y[k], path + "." + k, out)
        elif isinstance(x, list):
            if len(x) != len(y): out.append((path, f"len {len(x)} vs {len(y)}")); return
            for i, (p_, q_) in enumerate(zip(x, y)): walk(p_, q_, f"{path}[{i}]", out)
        elif x != y:
            out.append((path, (str(x)[:60], str(y)[:60])))
    d = []; walk(jm, jb, "", d)
    seq = jm.get("sequence", {})
    def count(o):
        if isinstance(o, dict): return sum(count(v) for v in o.values())
        if isinstance(o, list): return sum(count(v) for v in o)
        return 1 if (isinstance(o, (int, float)) and not isinstance(o, bool) and o) else 0
    print("sequence keys in the saved file and how many non-zero entries each holds:", {k: count(v) for k, v in seq.items()})
    print("sampler in file:", {k: (str(v)[:40]) for k, v in (jm.get("sampler") or {}).items() if k in ("name", "hasBuffer", "sourceName", "source")}, "top keys", sorted(jm.keys()))
    print("project file differences main vs branch (same clicks):", len(d)); [print("  ", x) for x in d[:30]]
    print("file sizes", M["file"].stat().st_size, B["file"].stat().st_size)
    (HERE / "same_sound_result.json").write_text(json.dumps({"rows": [(n, d_, o, ob, s) for n, d_, o, ob, s in rows], "file_diffs": [list(map(str, x)) for x in d]}, indent=1))
    br.close(); ms.stop(); bs.stop()
