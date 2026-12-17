"""Independent check of EXP 0.3.43 Controllers: shared helpers. Reuses the harness in tests/run.py (browser, server, App) but none of
the builders' c-test logic. MAIN = origin/main unpacked with `git archive origin/main | tar -x -C /tmp/mainsrc`."""
import sys, os, json, subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "tests"))
os.environ.setdefault("REPORT_BATCH", "controllers-check")
import run as R
from playwright.sync_api import sync_playwright
MAIN_DIR = Path(os.environ.get("MAIN_DIR", "/tmp/mainsrc"))
HERE = Path(__file__).resolve().parent
SHOTS = HERE / "shots"; SHOTS.mkdir(exist_ok=True)
PUSH, PUSH_U, MPK = "Ableton Push 2 Live Port", "Ableton Push 2 User Port", "Akai MPK49 Port 1"

def browser(p):
    return p.chromium.launch(executable_path=R.CHROME, headless=True, args=R.ARGS)

def send(a, port, b):
    return a.js("([p,b])=>window.__T.send(p,b)", [port, b])

def enable(a, n=2):
    a.js("document.getElementById('midiBtn').click()")
    a.page.wait_for_function(f"document.querySelectorAll('#midiDeviceList .midi-device').length>={n}")
    a.page.wait_for_timeout(150)

# send [value, wait-ms] pairs on one controller number; record [ms, sent, on-screen value] after each
TRACE = """async ([p,cc,steps,sel,ch])=>{const out=[],t0=performance.now(),q=()=>{const e=document.querySelector(sel);return e.tagName==='SELECT'?e.selectedIndex:+e.value};
for(const [v,w] of steps){if(v!=null)window.__T.send(p,[0xB0|(ch||0),cc,v]);out.push([Math.round(performance.now()-t0),v,q()]);await new Promise(r=>setTimeout(r,w));}
out.push([Math.round(performance.now()-t0),null,q()]);return out}"""
def trace(a, port, cc, steps, sel, ch=0):
    return a.js(TRACE, [port, cc, steps, sel, ch])

def val(a, sel):
    return a.js("s=>{const e=document.querySelector(s);return e.tagName==='SELECT'?e.selectedIndex:+e.value}", sel)

def mouse_set(a, sel, v):
    a.js("([s,v])=>{const e=document.querySelector(s);e.value=String(v);e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));}", [sel, v])
