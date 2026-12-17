"""Numbers 1-8: how many can be seen as the page first opens (Daybreak Focus, Full Machine with More closed), and their contrast as drawn, all ten Looks."""
from common import *
import io
from PIL import Image
from probe_look_helpers import text_contrast
VIS = """()=>[...document.querySelectorAll('.ctl-eight-mark')].map(m=>{const g=document.createRange();g.selectNodeContents(m);const r=g.getBoundingClientRect();const host=m.parentElement;return {text:m.textContent,x:r.left,y:r.top,w:r.width,h:r.height,label:(host.textContent||'').replace(/\\s+/g,' ').trim().slice(0,22)}})"""
with sync_playwright() as p:
    br = browser(p); srv = R.Server(ROOT); out = {}
    a = R.App(br, srv.url, cfg={"midi": "controllers", "noAutosave": True}, viewport=(1366, 900)).open()
    a.page.wait_for_timeout(300); a.js("document.getElementById('midiBtn').click()"); a.page.wait_for_timeout(900)
    focus = a.js("document.body.classList.contains('daybreak-focus-mode')"); m = a.js(VIS)
    print("as the app opens (Daybreak Focus:", focus, "): numbers with a box on screen:", [(x["text"], x["label"]) for x in m if x["w"] > 0], "hidden:", [x["text"] for x in m if x["w"] == 0])
    a.page.screenshot(path=str(SHOTS / "marks-focus-default-garden.png"))
    a.start_audio(kit=False); a.tab("daybreak"); a.page.wait_for_timeout(900); m = a.js(VIS)
    print("Full Machine, Daybreak page, as it opens: visible", [(x["text"], x["label"]) for x in m if x["w"] > 0], "hidden:", [x["text"] for x in m if x["w"] == 0])
    a.tab("pads"); a.page.wait_for_timeout(900); m = a.js(VIS); print("Pads page: numbers visible", [x["text"] for x in m if x["w"] > 0], "of", len(m))
    a.tab("sequencer"); a.page.wait_for_timeout(900); m = a.js(VIS); print("Sequencer page: numbers visible", [x["text"] for x in m if x["w"] > 0], "of", len(m))
    for look in R.LOOKS:
        R.set_look(a, look); res = {}
        for page in ("daybreak", "mixer", "synth"):
            a.tab(page); a.page.wait_for_timeout(700)
            if page == "daybreak": a.js("[...document.querySelectorAll('#tab-daybreak details')].forEach(x=>{if(x.querySelector('#daybreakHPF,#daybreakLPF,#daybreakReturnLevel,#daybreakCharacter'))x.open=true})"); a.page.wait_for_timeout(300)
            cs = []
            for i in range(8):
                ok = a.js("i=>{const m=document.querySelectorAll('.ctl-eight-mark')[i];if(!m||!m.getBoundingClientRect().width)return false;m.scrollIntoView({block:'center',inline:'center'});return true}", i)
                if not ok: cs.append(None); continue
                a.page.wait_for_timeout(120); t = a.js(VIS)[i]; im = Image.open(io.BytesIO(a.page.screenshot(animations="disabled"))).convert("RGB"); c = text_contrast(im, t); cs.append(c[0] if c else None)
            res[page] = cs; a.js("window.scrollTo(0,0)")
        out[look] = res; print(look, res, "lowest", min(x for v in res.values() for x in v if x), flush=True)
    (HERE / "marks_result.json").write_text(json.dumps(out, indent=1)); a.close(); br.close(); srv.stop()
