#!/usr/bin/env python3
"""Main-thread cost of the Mixer page with a pattern playing (EXP 0.3.42 Returns: seven more meters).

  python3 tests/tools/measure_mixer.py ROOT [seconds] [runs] [--fold]

Loads the kit, puts a one-bar pattern on pads 1 to 4, plays it, opens the Mixer and measures busy time
(Chrome's own task, script and layout clocks) and meter reads a second. Laptop (1440 px, full speed) and
slow laptop (processor slowed 4x). --fold also measures with the Returns group folded (builds that have the fold).
"""
import sys, json, time, statistics
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from run import Server, App, CHROME, ARGS

argv = [x for x in sys.argv[1:] if not x.startswith("--")]
root = Path(argv[0]); SECS = float(argv[1]) if len(argv) > 1 else 8; RUNS = int(argv[2]) if len(argv) > 2 else 3
FOLD = "--fold" in sys.argv
COUNT = """(() => { window.__reads = 0; window.__writes = 0;
  const o = AnalyserNode.prototype.getFloatTimeDomainData;
  AnalyserNode.prototype.getFloatTimeDomainData = function (...a) { window.__reads++; return o.apply(this, a); };
  let frames = 0; const f = () => { frames++; requestAnimationFrame(f); }; requestAnimationFrame(f); window.__frames = () => frames; })();"""


def metrics(cdp):
    m = {x['name']: x['value'] for x in cdp.send('Performance.getMetrics')['metrics']}
    return m['TaskDuration'], m['ScriptDuration'], m['LayoutDuration'] + m['RecalcStyleDuration']


def window(a, cdp):
    t0, s0, l0 = metrics(cdp); r0, f0 = a.js("[window.__reads, window.__frames()]"); w0 = time.time()
    a.page.wait_for_timeout(int(SECS * 1000))
    t1, s1, l1 = metrics(cdp); r1, f1 = a.js("[window.__reads, window.__frames()]"); w = time.time() - w0
    return dict(busy=(t1 - t0) / w * 100, script=(s1 - s0) / w * 100, layout=(l1 - l0) / w * 100, reads=(r1 - r0) / w, fps=(f1 - f0) / w)


def one(br, srv, throttle, fold):
    a = App(br, srv.url, viewport=(1440, 900)); a.ctx.add_init_script(COUNT); a.open()
    try:
        a.start_audio(); a.tab("sequencer")
        for pad, steps in ((0, (0, 4, 8, 12)), (1, (4, 12)), (2, (2, 6, 10, 14)), (3, (0, 3, 7, 10))):
            for s in steps: a.click_step(pad, s)
        a.play(); a.tab("mixer"); a.page.wait_for_timeout(600)
        if fold:
            a.page.click("#mixerReturnsMarker"); a.page.wait_for_timeout(300)
        cdp = a.ctx.new_cdp_session(a.page); cdp.send('Performance.enable')
        cdp.send('Emulation.setCPUThrottlingRate', {'rate': throttle})
        a.page.wait_for_timeout(1000)
        r = window(a, cdp); r['strips'] = a.js("document.querySelectorAll('.mixer-strip').length")
        r['strips_shown'] = a.js("[...document.querySelectorAll('.mixer-strip')].filter(s=>s.offsetParent!==null).length")
        return r
    finally:
        a.close()


def main():
    srv = Server(root); out = {}
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=CHROME, headless=True, args=ARGS)
        for label, thr in (("laptop", 1), ("slow laptop (4x)", 4)):
            for fold in ([False, True] if FOLD else [False]):
                rs = [one(br, srv, thr, fold) for _ in range(RUNS)]
                key = label + (", Returns folded" if fold else "")
                out[key] = {k: round(statistics.median(x[k] for x in rs), 1) for k in rs[0]}
                out[key]["busy_runs"] = [round(x["busy"], 1) for x in rs]
        br.close()
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
