#!/usr/bin/env python3
"""Controllers (EXP 0.3.43) screenshots for the visual finish. Serves the repo locally, like tests/run.py, with the fake
Push 2 and MPK49 from tests/instrument.js connected and MIDI enabled.

  python3 tests/tools/controllers_shots.py OUTDIR WIDTH HEIGHT LOOKS SCENES [PREFIX]

LOOKS: comma list of Look ids (garden,pro (Studio),sky,neon,dark,storm,reggae,primary,swiss,regal).
SCENES: comma list of menu, menu-states, daybreak, daybreak-more, synth, mixer, hint, hint-mixer, plain (no MIDI).
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from run import Server, ROOT, CHROME, ARGS, App, CTL_CFG, MPK, PUSH, ctl_enable, ctl_sweep, ctl_send


def clip_of(pg, sel, pad=10):
    r = pg.evaluate("s=>{const r=document.querySelector(s).getBoundingClientRect();return [r.left,r.top,r.width,r.height]}", sel)
    vw = pg.viewport_size
    x = max(0, r[0] - pad); y = max(0, r[1] - pad)
    return {"x": x, "y": y, "width": min(vw["width"] - x, r[2] + 2 * pad), "height": min(vw["height"] - y, r[3] + 2 * pad)}


def run(br, url, out, w, h, look, scenes, prefix=""):
    phone = w < 500
    a = App(br, url, cfg=dict(CTL_CFG), viewport=(w, h))
    a.ctx.add_init_script("try{localStorage.setItem('shmungThemeV2','%s');localStorage.setItem('shmungGardenV1','1');localStorage.setItem('shmungTipDismissed','1');}catch(e){}" % look)
    a.open(); pg = a.page
    a.full_machine()
    hide_toast = "document.getElementById('toast').style.visibility='hidden'"
    name = lambda s: str(Path(out) / f"{prefix}{s}-{look}-{w}.png")
    for scene in scenes:
        if scene == "plain":
            pg.evaluate("document.getElementById('performanceSetupMenu').open=true"); pg.wait_for_timeout(200)
            pg.screenshot(path=name(scene)); pg.evaluate("document.getElementById('performanceSetupMenu').open=false"); continue
        if not pg.evaluate("!document.getElementById('midiManager').hidden"):
            ctl_enable(a, 2)
        pg.evaluate(hide_toast)
        if scene in ("menu", "menu-states"):
            pg.evaluate("document.getElementById('performanceSetupMenu').open=true"); pg.wait_for_timeout(250)
            if scene == "menu-states":
                # Push busy (light on), MPK49 switched off, Learn on, focus on Panic
                pg.evaluate("document.querySelectorAll('.midi-device')[0].querySelector('.midi-device-on').click()")
                pg.evaluate("document.getElementById('midiLearnBtn').click()"); pg.evaluate(hide_toast)
                pg.keyboard.press("Tab")
                pg.evaluate("document.querySelectorAll('.midi-activity').forEach(e=>e.classList.add('is-on'))")
                pg.evaluate("document.getElementById('midiPanicBtn').focus()")
            pg.wait_for_timeout(150)
            if phone: pg.screenshot(path=name(scene))
            else:
                c = clip_of(pg, "#performanceSetupMenu .system-menu-panel", 26); c["y"] = 0; c["height"] = min(h, c["height"] + 80)
                pg.screenshot(path=name(scene), clip=c)
            if scene == "menu-states":
                pg.evaluate("document.getElementById('midiLearnBtn').click()")
                pg.evaluate("document.querySelectorAll('.midi-device')[0].querySelector('.midi-device-on').click()")
            pg.evaluate("document.getElementById('performanceSetupMenu').open=false"); pg.evaluate(hide_toast)
            continue
        if scene in ("daybreak", "daybreak-more"):
            a.tab("daybreak")
            if scene == "daybreak-more":
                pg.evaluate("document.querySelectorAll('#tab-daybreak details').forEach(d=>{if(d.querySelector('.ctl-eight-mark')||d.querySelector('#daybreakHPF'))d.open=true})")
            pg.wait_for_timeout(800)
            pg.screenshot(path=name(scene), full_page=True); continue
        if scene in ("synth", "mixer"):
            a.tab(scene); pg.wait_for_timeout(800)
            pg.screenshot(path=name(scene), full_page=(scene == "synth")); continue
        if scene == "hint":
            a.tab("daybreak"); pg.wait_for_timeout(700)
            ctl_sweep(a, MPK, 23, 0, 14)   # knob 2 (Feedback) wakes below the on-screen value: waiting to pick up
            ctl_sweep(a, MPK, 24, 127, 112)   # knob 3 (Echo level) wakes above
            pg.wait_for_timeout(60)
            pg.screenshot(path=name(scene))
            for i, el in enumerate(("daybreakFeedback", "daybreakMix")):
                ctl_sweep(a, MPK, 23 + i, 0 if i == 0 else 127, 14 if i == 0 else 112)
                pg.screenshot(path=name(f"hint-close{i+1}"), clip=pg.evaluate("id=>{const r=document.getElementById(id).closest('label').getBoundingClientRect();return {x:Math.max(0,r.left-24),y:Math.max(0,r.top-24),width:r.width+48,height:r.height+48}}", el))
            pg.wait_for_timeout(1400); continue
        if scene == "marks":   # close-ups of every marked control: Daybreak (More open), Character, Synth, Mixer heads
            U = "sel=>{let a=[1e9,1e9,-1e9,-1e9];document.querySelectorAll(sel).forEach(e=>{const r=e.getBoundingClientRect();if(!r.width)return;a=[Math.min(a[0],r.left),Math.min(a[1],r.top+scrollY),Math.max(a[2],r.right),Math.max(a[3],r.bottom+scrollY)]});return {x:0,y:Math.max(0,a[1]-22),width:innerWidth,height:a[3]-a[1]+44}}"
            a.tab("daybreak"); pg.evaluate("document.querySelectorAll('#tab-daybreak details').forEach(d=>{if(d.querySelector('.ctl-eight-mark'))d.open=true})"); pg.wait_for_timeout(700)
            pg.screenshot(path=name("marks-daybreak-a"), full_page=True, clip=pg.evaluate(U, "#tab-daybreak .core-control, #tab-daybreak .input-filter-control"))
            pg.screenshot(path=name("marks-daybreak-b"), full_page=True, clip=pg.evaluate(U, "#tab-daybreak .daybreak-return-control"))
            pg.screenshot(path=name("marks-daybreak-c"), full_page=True, clip=pg.evaluate(U, "#tab-daybreak .daybreak-character-control"))
            a.tab("synth"); pg.wait_for_timeout(600)
            pg.screenshot(path=name("marks-synth"), full_page=True, clip=pg.evaluate(U, "#tab-synth .knob-cell"))
            a.tab("mixer"); pg.wait_for_timeout(600)
            pg.screenshot(path=name("marks-mixer"), full_page=True, clip=pg.evaluate(U, "#tab-mixer .mixer-channel-head"))
            continue
        if scene == "hint-synth":
            a.tab("synth"); pg.wait_for_timeout(700)
            ctl_sweep(a, MPK, 26, 0, 14); ctl_sweep(a, MPK, 24, 127, 112)
            pg.wait_for_timeout(60)
            pg.screenshot(path=name(scene), clip=pg.evaluate("()=>{const r=document.getElementById('synthAttack').closest('label').parentElement.getBoundingClientRect();return {x:0,y:Math.max(0,r.top-20),width:innerWidth,height:Math.min(innerHeight-Math.max(0,r.top-20),r.height+40)}}")); pg.wait_for_timeout(1400); continue
        if scene == "hint-mixer":
            a.tab("mixer"); pg.wait_for_timeout(700)
            ctl_sweep(a, MPK, 15, 0, 14); ctl_sweep(a, MPK, 14, 127, 112)
            pg.wait_for_timeout(60)
            pg.screenshot(path=name(scene)); pg.wait_for_timeout(1400); continue
    errs = a.errors[:]
    a.close()
    return errs


if __name__ == "__main__":
    v = sys.argv[1:]
    Path(v[0]).mkdir(parents=True, exist_ok=True)
    srv = Server(ROOT)
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=CHROME, headless=True, args=ARGS)
        for look in v[3].split(","):
            errs = run(br, srv.url, v[0], int(v[1]), int(v[2]), look, v[4].split(","), v[5] if len(v) > 5 else "")
            print(look, errs[:3])
        br.close()
    srv.stop()
