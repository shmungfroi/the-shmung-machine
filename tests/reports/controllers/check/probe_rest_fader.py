"""K10 on a fader: MPK49 fader 2 (Drum Bus level) in agreement with the screen, a 2 s rest, then a plain fade down; then what it takes to get it back."""
from common import *
S = ".mixer-strip[data-mixer-channel='drumBus'] .mix-level"
SW = """async ([cc,vals,gap])=>{const q=()=>+document.querySelector(".mixer-strip[data-mixer-channel='drumBus'] .mix-level").value;const out=[];for(const v of vals){window.__T.send('Akai MPK49 Port 1',[0xB0,cc,v]);await new Promise(r=>setTimeout(r,gap));}return [q(),[...document.querySelectorAll('.ctl-pickup')].map(h=>h.textContent)]}"""
with sync_playwright() as p:
    br = browser(p); srv = R.Server(ROOT)
    a = R.App(br, srv.url, cfg={"midi": "controllers", "noAutosave": True}, viewport=(1366, 900)).open(); a.start_audio(kit=False); enable(a); a.tab("mixer"); a.page.wait_for_timeout(1400)
    r1 = a.js(SW, [13, list(range(127, 99, -1)), 10]); print("fader 2 pulled from the top to 100: Drum Bus level", r1)
    a.page.wait_for_timeout(2000)
    r2 = a.js(SW, [13, list(range(99, -1, -1)), 10]); print("2 s rest, then a plain fade from 100 down to 0 (1 s): Drum Bus level", r2, "<- expected the bottom (-60)")
    a.page.wait_for_timeout(2000)
    r3 = a.js(SW, [13, list(range(0, 106)) + list(range(105, -1, -1)), 10]); print("to get it back: pushed up past 100 and straight down again without stopping:", r3)
    a.page.wait_for_timeout(2000)
    r4 = a.js(SW, [13, list(range(0, 61)), 10]); a.page.wait_for_timeout(2000); r5 = a.js(SW, [13, list(range(61, 128)), 10]); print("up to 60, 2 s rest, up to 127:", r4, r5)
    print(a.errors); a.close(); br.close(); srv.stop()
