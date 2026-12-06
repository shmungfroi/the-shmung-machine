import json, sys, random
sys.path.insert(0, "/home/claude/the-shmungmachine/tests")
import run as R
from playwright.sync_api import sync_playwright
srv = R.Server(R.ROOT)
with sync_playwright() as p:
    br = p.chromium.launch(executable_path=R.CHROME, headless=True, args=R.ARGS)
    a = R.App(br, srv.url, cfg={"noAutosave": True}).open()
    a.start_audio(); a.tab("sequencer")
    for st in range(16): a.click_step(2, st)
    a.set_tempo(160)
    random.seed(7); cases = []; total = 0; trials = 0
    # also watch the gain each source is connected to: record gain automation? simplest: instrument GainNode ramps is overkill; report timing only
    for n in range(60):
        wait = random.randint(700, 1500)
        n2 = len(a.js("window.__T.starts")); s2 = len(a.js("window.__T.stops"))
        a.play(); a.page.wait_for_timeout(wait)
        stop_at = a.js("()=>{const t=window.__T.ctx.currentTime;document.getElementById('stopBtn').click();return t;}")
        a.page.wait_for_timeout(350)
        st_ = a.js("window.__T.starts")[n2:]; sp_ = a.js("window.__T.stops")[s2:]
        stopped = {}
        for sid, sw, when, now in sp_: stopped.setdefault(sid, []).append(max(when, now))
        q = [s for s in st_ if s[0] > s[1] + 0.001 and s[0] > stop_at + 0.005]
        total += len(q); trials += 1
        for s in q:
            t = stopped.get(s[4], [])
            if not any(x <= s[0] + 1e-4 for x in t):
                cases.append({"trial": n, "hit_after_stop_ms": round((s[0] - stop_at) * 1000, 1), "silenced_after_hit_start_ms": round((min(t) - s[0]) * 1000, 1) if t else None, "n_stops": len(t)})
    print(json.dumps({"trials": trials, "hits_queued_at_stop": total, "flagged": cases}, indent=1))
    a.close(); br.close()
srv.stop()
