import sys, json, threading, functools, collections
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
root = sys.argv[1]
class H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=root))
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{srv.server_port}/index.html"
ARGS = ["--autoplay-policy=no-user-gesture-required", "--use-fake-ui-for-media-stream", "--use-fake-device-for-media-stream"]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=ARGS)
    c = b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, device_scale_factor=3)
    c.add_init_script("try{localStorage.setItem('shmungGardenV1','1');localStorage.setItem('shmungThemeV2','garden')}catch(e){}")
    pg = c.new_page(); pg.goto(URL); pg.wait_for_timeout(1500)
    cdp = c.new_cdp_session(pg); cdp.send('Emulation.setCPUThrottlingRate', {'rate': 4})
    pg.click('#daybreakMicBtn'); pg.wait_for_timeout(1500); pg.click('#daybreakDelayBtn'); pg.wait_for_timeout(1500)
    for label, js in (('picture out of view', "scrollTo(0,0)"), ('picture on screen', "document.getElementById('expEchoCanvas').scrollIntoView({block:'center'})")):
        pg.evaluate(js); pg.wait_for_timeout(800)
        cdp.send('Profiler.enable'); cdp.send('Profiler.setSamplingInterval', {'interval': 500}); cdp.send('Profiler.start')
        pg.wait_for_timeout(8000)
        prof = cdp.send('Profiler.stop')['profile']
        nodes = {n['id']: n for n in prof['nodes']}
        dt = collections.Counter(); total = 0
        for sid, d in zip(prof['samples'], prof['timeDeltas']):
            n = nodes[sid]; cf = n['callFrame']; name = cf['functionName'] or '(anonymous)'
            key = f"{name} @{cf['lineNumber']+1}" if cf['url'] else name
            dt[key] += d; total += d
        print('==', label, f'(8 s sampled)')
        for k, v in dt.most_common(16): print(f'{v/total*100:5.1f}%  {k}')
    # what is animating / updating
    print(pg.evaluate("""(()=>{const out=[];for(const a of document.getAnimations()){const t=a.effect&&a.effect.target;out.push((t&&(t.id||t.className)||'?')+' '+(a.animationName||a.constructor.name));}return out.slice(0,20)})()"""))
    b.close()
