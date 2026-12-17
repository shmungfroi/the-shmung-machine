#!/usr/bin/env python3
"""Controllers follow-up pictures (after the independent check): the pick-up hint on every one of the eight, and the Learn sign.

  python3 tests/tools/controllers_followup_shots.py OUTDIR WIDTH HEIGHT LOOKS SCENES [PREFIX]

SCENES: hint-daybreak, hint-synth, hint-mixer (every one of the eight waiting to pick up), learn (top bar with Learn on),
learn-pages (whole window on each page with Learn on), learn-target (Learn on and a pad chosen).
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from run import Server, ROOT, CHROME, ARGS, App, CTL_CFG, MPK, ctl_enable, ctl_sweep

HIDE = "document.getElementById('toast').style.visibility='hidden'"


DAYBREAK = ["#daybreakSubdivision", "#daybreakFeedback", "#daybreakMix", "#daybreakCharacter", "#daybreakHPF", "#daybreakLPF", "#daybreakSpread", "#daybreakReturnLevel"]
SYNTH = ["#synthAttack", "#synthDecay", "#synthSustain", "#synthRelease", "#synthCutoff", "#synthRes", "#synthEnvAmount", "#synthLevel"]
MIXER = [".mixer-strip[data-mixer-channel='%s'] .mix-level" % c for c in ("drumBus", "sampler", "synth", "live", "daybreakReturn", "filterReturn", "master")]


def all_hints(a, ccs, sels):
    """every control waiting to pick up: from below where the on-screen value is high enough, otherwise from above;
    every second one from above where there is room, so both arrows are in the picture"""
    for i, (cc, sel) in enumerate(zip(ccs, sels)):
        pos = a.js("s=>{const e=document.querySelector(s);if(!e)return .5;if(e.tagName==='SELECT')return e.selectedIndex/Math.max(1,e.options.length-1);return (e.value-e.min)/(e.max-e.min)}", sel)
        if pos > 0.3 and not (i % 2 and pos < 0.7): ctl_sweep(a, MPK, cc, 0, 14, gap=4)
        else: ctl_sweep(a, MPK, cc, 127, 112, gap=4)
    a.page.wait_for_timeout(80)


def run(br, url, out, w, h, look, scenes, prefix=""):
    a = App(br, url, cfg=dict(CTL_CFG), viewport=(w, h))
    a.ctx.add_init_script("try{localStorage.setItem('shmungThemeV2','%s');localStorage.setItem('shmungGardenV1','1');localStorage.setItem('shmungTipDismissed','1');}catch(e){}" % look)
    a.open(); pg = a.page
    a.full_machine(); ctl_enable(a, 2); pg.evaluate(HIDE)
    name = lambda s: str(Path(out) / f"{prefix}{s}-{look}-{w}.png")
    union = "sel=>{let a=[1e9,1e9,-1e9,-1e9];document.querySelectorAll(sel).forEach(e=>{const r=e.getBoundingClientRect();if(!r.width)return;a=[Math.min(a[0],r.left),Math.min(a[1],r.top+scrollY),Math.max(a[2],r.right),Math.max(a[3],r.bottom+scrollY)]});return {x:0,y:Math.max(0,a[1]-26),width:innerWidth,height:a[3]-a[1]+52}}"
    for scene in scenes:
        if scene == "hint-daybreak":
            a.tab("daybreak")
            pg.evaluate("document.querySelectorAll('#tab-daybreak details').forEach(d=>{if(d.querySelector('.ctl-eight-mark')||d.querySelector('#daybreakHPF'))d.open=true})"); pg.wait_for_timeout(800)
            all_hints(a, range(22, 30), DAYBREAK)
            if w < 500:   # phone: one window at a time, each scrolled to as a player would
                for n, sel in enumerate(("#daybreakFeedback", "#daybreakLPF", "#daybreakReturnLevel", "#daybreakCharacter")):
                    pg.evaluate("s=>document.querySelector(s).closest('label').scrollIntoView({block:'center'})", sel); pg.wait_for_timeout(350)
                    pg.screenshot(path=name(f"{scene}-{n+1}"))
                pg.evaluate("scrollTo(0,0)")
            else: pg.screenshot(path=name(scene), full_page=True)
        elif scene == "hint-synth":
            a.tab("synth"); pg.wait_for_timeout(700); all_hints(a, range(22, 30), SYNTH)
            pg.screenshot(path=name(scene), full_page=True, clip=pg.evaluate(union, "#tab-synth .knob-cell"))
        elif scene == "hint-mixer":
            a.tab("mixer"); pg.wait_for_timeout(700); all_hints(a, range(13, 20), MIXER)
            if w < 500: pg.screenshot(path=name(scene))
            else: pg.screenshot(path=name(scene), clip={"x": 0, "y": 0, "width": w, "height": min(h, 720)})
        elif scene in ("learn", "learn-pages", "learn-target"):
            pg.evaluate("document.getElementById('midiLearnBtn').click()"); pg.evaluate(HIDE); pg.mouse.move(5, h - 5); pg.wait_for_timeout(200)
            if scene == "learn":
                a.tab("pads"); pg.wait_for_timeout(300)
                pg.screenshot(path=name(scene), clip={"x": 0, "y": 0, "width": w, "height": 70 if w >= 500 else 80})
            elif scene == "learn-target":
                a.tab("pads"); pg.wait_for_timeout(300)
                pg.evaluate("document.getElementById('toast').style.visibility=''")
                pg.locator("#padGrid .pad[data-pad='5']").click(); pg.wait_for_timeout(350)
                pg.screenshot(path=name(scene)); pg.evaluate(HIDE)
            else:
                for t in ("daybreak", "pads", "sample", "synth", "sequencer", "mixer", "effects", "guide"):
                    try: a.tab(t)
                    except Exception as e: print("tab", t, e); continue
                    pg.wait_for_timeout(300); pg.screenshot(path=name(f"learn-{t}"), clip={"x": 0, "y": 0, "width": w, "height": min(h, 260)})
            pg.keyboard.press("Escape"); pg.wait_for_timeout(100)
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
