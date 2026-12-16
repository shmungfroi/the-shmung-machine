#!/usr/bin/env python3
"""Independent check, EXP 0.3.42 Returns: saved data across versions, undo, leaks, and the look.

  python3 probe_data_ui.py BOTH_DIR OUT_DIR [data] [leaks] [ui]

BOTH_DIR holds `main/` (origin/main) and `new/` (this build) so both run on one web address and share storage,
as the live site does when a device still has the older copy.
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from run import Server, App, CHROME, ARGS, set_range, open_project_file, strip, press, ret_fader, ret_balance, return_state, render
from playwright.sync_api import sync_playwright

RET = ["filter", "autoFilter", "distortion", "chorus", "delay", "reverb", "compression"]


def switch(a, path):
    try: a.page.close()
    except Exception: pass
    a.open(path); a.full_machine()


def open_save(a, name):
    a.utility(True); key = next(v for v, t in a.save_list() if name in t)
    a.page.select_option("#proSaveList", key); a.page.click("#proSaveOpen")
    a.page.wait_for_function("!!document.querySelector('.pro-ask')||document.getElementById('toast').textContent.startsWith('Save opened')")
    if a.ask_visible():
        for lab in ("Open it", "Open", "Discard"):
            if a.js("l=>[...document.querySelectorAll('.pro-ask button')].some(b=>b.textContent.includes(l))", lab): a.ask_click(lab); break
    a.page.wait_for_function("document.getElementById('toast').textContent.startsWith('Save opened')"); a.utility(False); a.page.wait_for_timeout(300)


def data(br, srv, out):
    res = {}
    a = App(br, srv.url, cfg={"noAutosave": True, "keepRenders": True}).open("new/index.html")
    a.start_audio(); a.tab("sequencer")
    for st in (0, 8): a.click_step(0, st)
    for st in (4, 12): a.click_step(2, st)
    a.tab("mixer"); set_range(a, "#mix-send-pad-0-reverb", 60)
    ret_fader(a, "reverb", -6); ret_balance(a, "chorus", -50); press(a, "delayReturn", "mute"); press(a, "compressionReturn", "solo")
    want = return_state(a)
    a.save_as("QA", "returns"); f = a.download_project(out / "saved-by-new.ovslab"); a.utility(False)
    res["new file mixer keys"] = sorted(json.loads(f.read_text())["mixer"].keys())
    # ---- downgrade: the older version opens what the new one saved
    switch(a, "main/index.html")
    res["main version label"] = a.js("document.querySelector('.eyebrow').textContent")
    a.start_audio(kit=False); open_save(a, "QA · returns"); a.tab("sequencer")
    res["main opens new named save: pad 1 row"] = a.row(0); res["main opens new named save: pad 3 row"] = a.row(2)
    res["main opens new named save: pads loaded"] = a.js("document.querySelectorAll('#padGrid .pad.loaded').length")
    a.tab("mixer"); res["main: pad 1 reverb send"] = a.js("document.getElementById('mix-send-pad-0-reverb').value")
    n = render(a); res["main exports it"] = a.js("i=>window.__T.renders[i][0].length", n) > 0
    open_project_file(a, f); a.tab("sequencer"); res["main opens new project file: pad 1 row"] = a.row(0)
    g = a.download_project(out / "resaved-by-main.ovslab"); a.utility(False)
    res["main re-saved file mixer keys"] = sorted(json.loads(g.read_text())["mixer"].keys())
    a.save_as("QA", "from main")
    res["errors on main"] = list(a.errors); res["dialogs on main"] = list(a.dialogs); a.errors.clear()
    # ---- and back up again
    switch(a, "new/index.html"); a.start_audio(kit=False)
    open_save(a, "QA · returns"); a.tab("mixer"); res["new reopens its own save after main touched storage: returns kept"] = return_state(a) == want
    open_save(a, "QA · from main"); a.tab("mixer"); got = return_state(a)
    res["new opens the save main wrote: returns"] = "all at 0 dB, centre, unmuted, unsoloed" if all((v["readout"], v["pan"], v["mute"], v["solo"]) == ("0.0 dB", "0", False, False) for v in got.values()) else got
    a.tab("sequencer"); res["new opens the save main wrote: pad 1 row"] = a.row(0)
    # ---- undo and redo across return changes (keyboard on the fader, a real click on Solo, the fold)
    a.tab("mixer"); labels = []
    def undo_label(): return a.js("document.getElementById('undoBtn').textContent")
    a.page.focus(strip("reverbReturn") + " .mix-level")
    for _ in range(6): a.page.keyboard.press("ArrowDown")
    a.page.focus(strip("delayReturn") + " .mix-level"); a.page.wait_for_timeout(150)
    labels.append(("after moving Reverb Return's fader with the keyboard", undo_label(), return_state(a)["reverb"]["readout"]))
    a.js("document.getElementById('undoBtn').click()"); a.page.wait_for_timeout(250); a.tab("mixer")
    labels.append(("after Undo", undo_label(), return_state(a)["reverb"]["readout"]))
    a.js("document.getElementById('redoBtn').click()"); a.page.wait_for_timeout(250); a.tab("mixer")
    labels.append(("after Redo", undo_label(), return_state(a)["reverb"]["readout"]))
    a.page.click(strip("chorusReturn") + " .solo"); a.page.wait_for_timeout(200)
    labels.append(("after a click on Chorus Return's Solo", undo_label(), return_state(a)["chorus"]["solo"]))
    a.js("document.getElementById('undoBtn').click()"); a.page.wait_for_timeout(250); a.tab("mixer")
    labels.append(("after Undo", undo_label(), return_state(a)["chorus"]["solo"]))
    # balance by dragging the knob
    kb = a.page.locator(strip("delayReturn") + " .mix-pan-knob").bounding_box()
    a.page.mouse.move(kb["x"] + kb["width"] / 2, kb["y"] + kb["height"] / 2); a.page.mouse.down(); a.page.mouse.move(kb["x"] + kb["width"] / 2, kb["y"] - 40, steps=5); a.page.mouse.up(); a.page.wait_for_timeout(200)
    labels.append(("after dragging Delay Return's balance knob", undo_label(), return_state(a)["delay"]["pan"]))
    a.js("document.getElementById('undoBtn').click()"); a.page.wait_for_timeout(250); a.tab("mixer")
    labels.append(("after Undo", undo_label(), return_state(a)["delay"]["pan"]))
    before = undo_label(); a.page.click("#mixerReturnsMarker"); a.page.wait_for_timeout(200)
    labels.append(("after folding Returns (should not be an edit)", undo_label(), before == undo_label()))
    a.page.click("#mixerReturnsMarker")
    res["undo"] = labels
    res["errors on new"] = list(a.errors); res["dialogs on new"] = list(a.dialogs)
    a.close()
    return res


COUNT = """(()=>{const C=window.__C={nodes:0,doc:0,win:0,el:0,raf:0,timers:0};
  for(const P of [window.BaseAudioContext&&BaseAudioContext.prototype].filter(Boolean))for(const k of Object.getOwnPropertyNames(P)){if(!k.startsWith('create'))continue;const f=P[k];if(typeof f!=='function')continue;P[k]=function(...a){C.nodes++;return f.apply(this,a);};}
  const ael=EventTarget.prototype.addEventListener;EventTarget.prototype.addEventListener=function(...a){if(this===document)C.doc++;else if(this===window)C.win++;else C.el++;return ael.apply(this,a);};
  const raf=window.requestAnimationFrame;window.requestAnimationFrame=function(f){C.raf++;return raf.call(window,f);};
  const si=window.setInterval;window.setInterval=function(...a){C.timers++;return si.apply(window,a);};})()"""


def leaks(br, srv):
    a = App(br, srv.url, cfg={"noAutosave": True}); a.ctx.add_init_script(COUNT); a.open("new/index.html")
    res = {}
    try:
        a.start_audio(); a.tab("mixer"); a.page.wait_for_timeout(600)
        def snap():
            c0 = a.js("({...window.__C})"); a.page.wait_for_timeout(1000); c1 = a.js("({...window.__C})")
            return {"audio nodes made so far": c1["nodes"], "listeners on the document": c1["doc"], "listeners on the window": c1["win"], "repeating timers started": c1["timers"],
                    "screen-refresh callbacks asked for in one second": c1["raf"] - c0["raf"], "page elements": a.js("document.getElementsByTagName('*').length"),
                    "mixer strips": a.js("document.querySelectorAll('#mixerConsole .mixer-strip').length")}
        res["before"] = snap()
        for _ in range(20):
            a.page.click("#mixerReturnsMarker"); a.page.wait_for_timeout(40); a.page.click("#mixerReturnsMarker"); a.page.wait_for_timeout(40)
        res["after folding and unfolding Returns 20 times"] = snap()
        for _ in range(20):
            a.page.click(strip("reverbReturn") + " .solo"); a.page.wait_for_timeout(40)
        res["after 20 Solo clicks on a return (each redraws the whole mixer)"] = snap()
        for _ in range(10):
            a.tab("effects"); a.tab("mixer")
        for _ in range(5): a.page.click("[data-mixer-jump='returns']"); a.page.wait_for_timeout(60)
        res["after leaving and reopening the Mixer 10 times and 5 Returns jumps"] = snap()
        a.page.click("#resetMixerBtn"); a.page.wait_for_timeout(300)
        res["after Reset mixer"] = snap()
        res["errors"] = list(a.errors)
        return res
    finally:
        a.close()


METRICS = """()=>{const q=s=>document.querySelector(s),vp=q('#mixerConsoleViewport').getBoundingClientRect(),out={theme:document.documentElement.dataset.theme||'(none set)',phone:document.documentElement.classList.contains('phone'),
   spill:document.documentElement.scrollWidth-window.innerWidth,strips:[],map:[]};
  const m=q('#mixerReturnsMarker'),mr=m.getBoundingClientRect();out.marker={w:Math.round(mr.width),h:Math.round(mr.height),role:m.getAttribute('role'),tabindex:m.tabIndex,expanded:m.getAttribute('aria-expanded'),label:m.getAttribute('aria-label'),title:m.title,text:m.textContent.trim(),
    textTransform:getComputedStyle(m.querySelector('span')).textTransform,font:getComputedStyle(m.querySelector('span')).fontSize};
  for(const s of document.querySelectorAll('#mixerConsole .mixer-strip.return')){const r=s.getBoundingClientRect(),b=s.querySelector('.mixer-channel-head b'),sm=s.querySelector('.mixer-channel-head small'),p=s.querySelector('.mixer-return-note p'),
     mu=s.querySelector('.mute').getBoundingClientRect(),so=s.querySelector('.solo').getBoundingClientRect(),kn=s.querySelector('.mix-pan-knob').getBoundingClientRect(),fd=s.querySelector('.mix-level').getBoundingClientRect();
    const pr=p?p.getBoundingClientRect():null,cs=p?getComputedStyle(p):null;
    out.strips.push({id:s.dataset.mixerChannel,w:Math.round(r.width),h:Math.round(r.height),name:b.textContent,nameClipped:b.scrollWidth>b.clientWidth+1,subClipped:sm.scrollWidth>sm.clientWidth+1,
      note:p?p.textContent:null,noteFont:cs?cs.fontSize:null,noteColour:cs?cs.color:null,noteInside:pr?(pr.bottom<=r.bottom+0.5&&pr.right<=r.right+0.5&&pr.left>=r.left-0.5):null,noteLines:pr?Math.round(pr.height/parseFloat(cs.lineHeight)):null,
      mute:[Math.round(mu.width),Math.round(mu.height)],solo:[Math.round(so.width),Math.round(so.height)],knob:[Math.round(kn.width),Math.round(kn.height)],fader:[Math.round(fd.width),Math.round(fd.height)],
      panLabel:s.querySelector('.mixer-pan-control>span').textContent,knobAria:s.querySelector('.mix-pan-knob').getAttribute('aria-label'),stripBg:getComputedStyle(s).backgroundColor,overflowY:s.scrollHeight>s.clientHeight+1});}
  for(const b of document.querySelectorAll('.mixer-console-map>*')){const r=b.getBoundingClientRect();out.map.push({text:b.textContent.trim().slice(0,60),w:Math.round(r.width),h:Math.round(r.height),clipped:[...b.querySelectorAll('strong,span')].some(e=>e.scrollWidth>e.clientWidth+1)});}
  return out;}"""


def ui(br, srv, out):
    res = {}
    for look in (None, "garden", "neon", "swiss"):
        for w, h in ((1400, 900), (1000, 800), (390, 844)):
            ctx = br.new_context(viewport={"width": w, "height": h}, device_scale_factor=2 if w < 500 else 1, is_mobile=w < 500, has_touch=w < 500)
            ctx.add_init_script("try{%slocalStorage.setItem('shmungTipDismissed','1');}catch(e){}" % (f"localStorage.setItem('shmungThemeV2','{look}');localStorage.setItem('shmungGardenV1','1');" if look else ""))
            errs = []
            pg = ctx.new_page(); pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None); pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.goto(srv.url + "new/index.html"); pg.wait_for_function("document.querySelector('#proSaves')!==null"); pg.wait_for_timeout(500)
            if pg.evaluate("document.body.classList.contains('daybreak-focus-mode')"):
                pg.evaluate("document.getElementById('workspaceFullBtn').click()"); pg.wait_for_timeout(200)
            pg.evaluate("document.querySelector('.tab[data-tab=\"mixer\"]').click()"); pg.wait_for_timeout(400)
            m = pg.evaluate(METRICS); m["errors"] = errs
            name = f"{look or 'default'}-{w}"
            def shot(tag, sel, pad=60, left=None):
                pg.evaluate("document.activeElement&&document.activeElement.blur()")
                y = pg.evaluate("([s,p])=>{const b=document.querySelector(s).getBoundingClientRect();return Math.max(0,b.top+scrollY-p)}", [sel, pad]); pg.evaluate("y=>window.scrollTo(0,y)", y)
                if left is not None:
                    pg.evaluate("""w=>{const v=document.getElementById('mixerConsoleViewport');v.style.scrollBehavior='auto';if(w==='start'){v.scrollLeft=0;return}
                      const m=document.getElementById(w);v.scrollLeft+=m.getBoundingClientRect().left-v.getBoundingClientRect().left-6;}""", left)
                pg.wait_for_timeout(250); pg.screenshot(path=str(out / f"ui-{name}-{tag}.png"))
            shot("overview", ".mixer-console-map", 200)
            shot("main", "#mixerConsoleViewport", 60, "start")
            shot("returns", "#mixerConsoleViewport", 60, "mixerReturnsMarker")
            # keyboard: Tab to the marker, Space folds, focus stays, ring shows
            pg.focus("#mixerReturnsMarker"); pg.keyboard.press("Space"); pg.wait_for_timeout(200)
            m["keyboard"] = pg.evaluate("""()=>{const mk=document.getElementById('mixerReturnsMarker'),cs=getComputedStyle(mk);return {foldedBySpace:document.getElementById('mixerConsole').classList.contains('returns-folded'),
               focusStays:document.activeElement===mk,expanded:mk.getAttribute('aria-expanded'),label:mk.getAttribute('aria-label'),outline:cs.outlineStyle+' '+cs.outlineWidth,focusVisible:mk.matches(':focus-visible')}}""")
            shot("folded", "#mixerConsoleViewport", 60, "start")
            pg.keyboard.press("Enter"); pg.wait_for_timeout(150)
            # keyboard on a strip: does focus survive a Solo press (the mixer redraws)?
            pg.focus(".mixer-strip[data-mixer-channel='reverbReturn'] .solo"); pg.keyboard.press("Enter"); pg.wait_for_timeout(200)
            m["focusAfterSoloByKeyboard"] = pg.evaluate("document.activeElement?document.activeElement.tagName+'.'+document.activeElement.className:''")
            pg.evaluate("document.querySelector(\".mixer-strip[data-mixer-channel='delayReturn'] .mute\").click()"); pg.wait_for_timeout(150)
            shot("states", "#mixerConsoleViewport", 60, "mixerReturnsMarker")
            res[name] = m; ctx.close()
            print(name, "theme", m["theme"], "phone", m["phone"], "spill", m["spill"], "marker", m["marker"]["w"], "x", m["marker"]["h"], "errors", errs, flush=True)
    return res


def main():
    both, out = Path(sys.argv[1]), Path(sys.argv[2]); which = sys.argv[3:] or ["data", "leaks", "ui"]
    srv = Server(both); res = {}
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=CHROME, headless=True, args=ARGS)
        if "data" in which: res["data"] = data(br, srv, out); print(json.dumps(res["data"], indent=1), flush=True)
        if "leaks" in which: res["leaks"] = leaks(br, srv); print(json.dumps(res["leaks"], indent=1), flush=True)
        if "ui" in which: res["ui"] = ui(br, srv, out)
        br.close()
    srv.stop()
    (out / f"data-ui-{'-'.join(which)}.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
