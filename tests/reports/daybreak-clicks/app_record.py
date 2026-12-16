"""Daybreak click diagnosis - end-to-end run of the REAL app (read-only; never edits the app).

Serves the repo, opens index.html in headless Chrome whose fake microphone plays a clean 220 Hz sine
(--use-file-for-fake-audio-capture), turns on Daybreak's input, starts the delay, sets Character,
records with the app's own master recorder (the same code that made the owner's WAV) and saves the
downloaded WAV. Then run detect_clicks.py on it.

  python3 tests/reports/daybreak-clicks/app_record.py [--seconds 12] [--characters 0,0.55]

Caveat: this is real-time audio in a headless container with no sound card. Chrome's fake output
device drives the clock; a starved render thread would show up as gaps the real app on a laptop
would not have. Compare against the offline harness before drawing conclusions.
"""
import sys, json, wave, pathlib, argparse, threading, functools
import numpy as np
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]

def make_sine(path, freq=220.0, sr=48000, seconds=10, amp=0.3):
    n = int(sr*seconds)  # 10 s at 220 Hz = 2200 whole cycles, so the file loops without a seam
    x = amp*np.sin(2*np.pi*freq*np.arange(n)/sr)
    pcm = np.round(x*32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm.tobytes())

class Q(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seconds", type=float, default=12)
    ap.add_argument("--characters", default="0,0.55")
    ap.add_argument("--feedback", type=float, default=None, help="Feedback slider 0-1 (default: leave at 38%%)")
    ap.add_argument("--out", default=str(HERE / "renders"))
    a = ap.parse_args()
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    sine = out / "input_sine_220.wav"; make_sine(sine)
    srv = ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{srv.server_port}/index.html"
    args = ["--autoplay-policy=no-user-gesture-required", "--use-fake-ui-for-media-stream",
            "--use-fake-device-for-media-stream", f"--use-file-for-fake-audio-capture={sine}"]
    results = {}
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=args)
        for ch in [float(x) for x in a.characters.split(",")]:
            ctx = b.new_context(viewport={"width": 1400, "height": 900}, accept_downloads=True)
            ctx.add_init_script("window.__TCFG={noAutosave:true};")
            pg = ctx.new_page(); errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.goto(url); pg.wait_for_function("document.querySelector('#proSaves')!==null"); pg.wait_for_timeout(500)
            pg.click("#daybreakMicBtn"); pg.wait_for_timeout(2000)
            pg.click("#daybreakDelayBtn"); pg.wait_for_timeout(500)
            pg.evaluate("""(v)=>{const el=document.getElementById('daybreakCharacter');el.value=String(Math.round(v*100));
                el.dispatchEvent(new Event('input',{bubbles:true}));el.dispatchEvent(new Event('change',{bubbles:true}));}""", ch)
            if a.feedback is not None:
                pg.evaluate("""(v)=>{const el=document.getElementById('daybreakFeedback');el.value=String(Math.round(v*100));
                    el.dispatchEvent(new Event('input',{bubbles:true}));el.dispatchEvent(new Event('change',{bubbles:true}));}""", a.feedback)
            pg.wait_for_timeout(2500)  # let echoes build up
            info = pg.evaluate("""()=>({sr:(window.__shmungCtx||null), status:document.getElementById('daybreakDelayStatus')?.textContent,
                 stage:document.getElementById('daybreakCharacterName')?.textContent, input:document.getElementById('daybreakInputStatus')?.textContent})""")
            pg.evaluate("document.getElementById('proRecBtn').click()")
            pg.wait_for_timeout(int(a.seconds*1000))
            with pg.expect_download(timeout=30000) as dl:
                pg.evaluate("document.getElementById('proRecBtn').click()")
            name = f"apprec_char{int(round(ch*100)):03d}" + (f"_fb{int(round(a.feedback*100))}" if a.feedback is not None else "") + ".wav"
            dl.value.save_as(str(out / name))
            results[name] = {"info": info, "errors": errs}
            print(name, info, errs[:3])
            ctx.close()
        b.close()
    srv.shutdown()
    (out / "apprec_info.json").write_text(json.dumps(results, indent=1))

if __name__ == "__main__":
    main()
