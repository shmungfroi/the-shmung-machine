"""Measure what the "Inside the echoes" picture costs (main-thread busy time), phone-like and laptop.
Usage: python3 -I measure_picture.py <repo root> [seconds]"""
import sys, json, time, threading, functools
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
root = sys.argv[1]; SECS = float(sys.argv[2]) if len(sys.argv) > 2 else 10
class H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=root))
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{srv.server_port}/index.html"
ARGS = ["--autoplay-policy=no-user-gesture-required", "--use-fake-ui-for-media-stream", "--use-fake-device-for-media-stream"]
COUNT = """(() => {
  window.__draws = 0; window.__reads = 0;
  for (const m of ['clearRect','fillRect','drawImage','putImageData']) {
    const o = CanvasRenderingContext2D.prototype[m];
    CanvasRenderingContext2D.prototype[m] = function (...a) { if (this.canvas && this.canvas.id === 'expEchoCanvas' && m === 'clearRect') window.__draws++; return o.apply(this, a); };
  }
  for (const m of ['getFloatTimeDomainData','getByteTimeDomainData','getFloatFrequencyData','getByteFrequencyData']) {
    const o = AnalyserNode.prototype[m];
    AnalyserNode.prototype[m] = function (...a) { window.__reads++; return o.apply(this, a); };
  }
})();"""

def metrics(cdp):
    m = {x['name']: x['value'] for x in cdp.send('Performance.getMetrics')['metrics']}
    return m['TaskDuration'], m['ScriptDuration'], m['LayoutDuration'] + m['RecalcStyleDuration']

def window(pg, cdp, secs):
    t0, s0, l0 = metrics(cdp); d0, r0 = pg.evaluate("[window.__draws, window.__reads]"); w0 = time.time()
    pg.wait_for_timeout(int(secs * 1000))
    t1, s1, l1 = metrics(cdp); d1, r1 = pg.evaluate("[window.__draws, window.__reads]"); w = time.time() - w0
    return dict(busy=round((t1 - t0) / w * 100, 1), script=round((s1 - s0) / w * 100, 1), layout=round((l1 - l0) / w * 100, 1),
                draws_per_s=round((d1 - d0) / w, 1), reads_per_s=round((r1 - r0) / w, 1))

def run(label, viewport, mobile, throttle):
    out = {}
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=ARGS)
        c = b.new_context(viewport=viewport, is_mobile=mobile, has_touch=mobile, device_scale_factor=3 if mobile else 1)
        c.add_init_script("try{localStorage.setItem('shmungGardenV1','1');localStorage.setItem('shmungThemeV2','garden')}catch(e){}")
        c.add_init_script(COUNT)
        pg = c.new_page(); pg.goto(URL); pg.wait_for_timeout(1500)
        cdp = c.new_cdp_session(pg); cdp.send('Performance.enable')
        cdp.send('Emulation.setCPUThrottlingRate', {'rate': throttle})
        vis = "(()=>{const r=document.getElementById('expEchoCanvas').getBoundingClientRect();return r.bottom>0&&r.top<innerHeight})()"
        pg.evaluate("scrollTo(0,0)"); pg.wait_for_timeout(500)
        out['1 delay off, picture out of view'] = window(pg, cdp, SECS)
        pg.click('#daybreakMicBtn'); pg.wait_for_timeout(1500)
        pg.click('#daybreakDelayBtn'); pg.wait_for_timeout(1500)
        pg.evaluate("scrollTo(0,0)"); pg.wait_for_timeout(800)
        r = window(pg, cdp, SECS); r['picture_on_screen'] = pg.evaluate(vis); out['2 delay on, picture out of view'] = r
        pg.evaluate("document.getElementById('expEchoCanvas').scrollIntoView({block:'center'})"); pg.wait_for_timeout(800)
        r = window(pg, cdp, SECS); r['picture_on_screen'] = pg.evaluate(vis); out['3 delay on, picture on screen'] = r
        st = pg.evaluate("[document.getElementById('daybreakDelayStatus').textContent, document.getElementById('daybreakInputStatus').textContent]")
        out['status'] = st
        b.close()
    print(label); print(json.dumps(out, indent=1))

run('PHONE-LIKE (390 px, processor slowed 4x)', {'width': 390, 'height': 844}, True, 4)
run('LAPTOP (1440 px, full speed)', {'width': 1440, 'height': 900}, False, 1)
