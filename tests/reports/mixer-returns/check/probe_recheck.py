#!/usr/bin/env python3
"""Independent re-check of the fixes (2fd49a2), EXP 0.3.42 Returns.

  python3 probe_recheck.py MAINX NEWX BOTH OUT [live] [clear] [load] [cover] [cost] [looks] [keys]

MAINX / NEWX: probe-only copies of main and this build with one line changed so the page state can be read.
BOTH: a folder holding `main/` and `new/` (untouched files) on one address.
"""
import copy, json, sys, time
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from run import Server, App, CHROME, ARGS, set_range, open_project_file, strip, press
import probe_live as PL
from playwright.sync_api import sync_playwright

RET = ["filter", "autoFilter", "distortion", "chorus", "delay", "reverb", "compression"]
LOOKS = ["garden", "pro", "sky", "neon", "dark", "storm", "reggae", "primary", "swiss", "regal"]
NOTICE = """(()=>{const b=document.getElementById('mixerSoloNotice'),s=document.getElementById('mixerSoloShow'),r=s.getBoundingClientRect(),nav=document.querySelector('nav.tabs').getBoundingClientRect();
  const phone=document.documentElement.classList.contains('phone'),foot=phone?nav.top:innerHeight,m=document.getElementById('mixerReturnsMarker');
  return {shown:!!b&&b.offsetParent!==null,text:s.textContent,onscreen:r.height>0&&r.top>=0&&r.bottom<=foot+1&&r.left>=0&&r.right<=innerWidth+1,marker:m?m.dataset.hidden:null,
    folded:document.getElementById('mixerConsole').classList.contains('returns-folded')}})()"""


def live(br, ms, ns, out, res):
    f = out.parent / "out" / "live.ovslab"; fd = out.parent / "out" / "live-daybreak-solo.ovslab"
    takes = {}
    for name, url, ff, into in (("main", ms.url, f, "sources"), ("new", ns.url, f, "sources"), ("main db", ms.url, fd, "daybreak"), ("new db", ns.url, fd, "daybreak")):
        for _ in range(3):
            info, L, R, gains, errs = PL.live_take(br, url, ff, into=into)
            if info["gaps"] == 0: break
        takes[name] = (info, L, R); res[f"take {name}"] = {"info": info, "errors": errs, "returns": {k: v for k, v in gains.items() if k.endswith("Return")}}
    res["live, as saved: main vs new"] = PL.compare(takes["main"], takes["new"])
    res["live, Daybreak Return soloed in the file: main vs new"] = PL.compare(takes["main db"], takes["new db"])
    for nm in ("main db", "new db"):
        info, L, R = takes[nm]; o = info["F0"] - info["f0"]; seg = slice(o + int(info["sr"] * .6), o + int(info["sr"] * 3))
        res[f"tail rms {nm}"] = float(np.sqrt(np.mean(L[seg] ** 2 + R[seg] ** 2)))
    for k in ("live, as saved: main vs new", "live, Daybreak Return soloed in the file: main vs new", "tail rms main db", "tail rms new db"): print(k, res[k], flush=True)


GAINS = """()=>{const S=window.__S,g=S.graph,m=g.mixer,r=x=>Math.round(x*1000)/1000;const o={dry:r(g.input.gain.value)};
  for(const k of ['drumBus','sampler','synth','live','daybreakReturn','reverbReturn','delayReturn','filterReturn'])o[k]=r(m[k].fader.gain.value);
  o.pad1=r(m.padChannels[0].fader.gain.value);o.pad2=r(m.padChannels[1].fader.gain.value);
  o.flags=[...['drumBus','sampler','synth','live','daybreakReturn',...Object.keys(S.mixer).filter(k=>/Return$/.test(k)&&k!=='daybreakReturn')].filter(k=>S.mixer[k].solo),...S.pads.map((p,i)=>p.solo?'pad-'+i:null).filter(Boolean)];return o;}"""

TONE = """async ()=>{const S=window.__S,c=S.ctx;const o=c.createOscillator();o.frequency.value=200;const g=c.createGain();g.gain.value=0.3;
  o.connect(g).connect(S.graph.effectInputs.filter);const o2=c.createOscillator();o2.frequency.value=330;const g2=c.createGain();g2.gain.value=0.2;o2.connect(g2).connect(S.graph.mixer.sampler.input);
  o.start();o2.start();await new Promise(r=>setTimeout(r,1100));
  document.getElementById('mixerSoloClear').click();await new Promise(r=>setTimeout(r,900));
  const st=window.__T.recStop();o.stop();o2.stop();return {sr:c.sampleRate,gaps:st.gaps};}"""


def clear(br, ns, out, res):
    a = App(br, ns.url, cfg={"noAutosave": True, "fixedImpulse": True}).open()
    try:
        a.start_audio(); a.tab("mixer"); set_range(a, "#filterFreq", 18000)
        for ch in ("delayReturn", "pad-0", "synth"): press(a, ch, "solo")
        a.page.wait_for_timeout(450); r = {}
        r["three solos on (Delay Return, pad 1, Synth)"] = a.js(GAINS); r["notice"] = a.js(NOTICE)["text"]
        # Clear under a steady tone (one tone through the Filter return, shut by the Delay solo; one through the Sampler strip, shut by the Synth solo)
        a.js(PL.REC); info = a.js(TONE); L, R = PL.fetch_live(a)
        step = np.abs(np.diff(L)); sr = info["sr"]; env = np.array([np.abs(L[i:i + 441]).max() for i in range(0, len(L) - 441, 441)])
        r["Clear under tone"] = {"recorder_gaps": info["gaps"], "level before": float(env[:50].max()), "level after": float(env[-20:].mean()), "largest jump between samples": float(step.max()), "largest jump once settled (the tones alone)": float(step[-int(sr * .3):].max()),
                                 "largest jump the two tones can make on their own": float(2 * np.pi * (200 * .3 + 330 * .2) / sr * 1.0)}
        r["after Clear"] = a.js(GAINS); r["notice shown after Clear"] = a.js(NOTICE)["shown"]
        r["undo label"] = a.js("document.getElementById('undoBtn').textContent")
        f = a.download_project(out / "after-clear.ovslab"); a.utility(False); d = json.loads(f.read_text())
        r["solos in the saved file after Clear"] = [k for k, v in d["mixer"].items() if isinstance(v, dict) and v.get("solo")] + [i for i, p in enumerate(d["pads"]) if p.get("solo")]
        a.js("document.getElementById('undoBtn').click()"); a.page.wait_for_timeout(500); a.tab("mixer"); a.page.wait_for_timeout(300)
        r["after Undo"] = a.js(GAINS); r["notice after Undo"] = a.js(NOTICE)["text"]; r["undo label after Undo"] = a.js("document.getElementById('undoBtn').textContent")
        a.js("document.getElementById('redoBtn').click()"); a.page.wait_for_timeout(500); a.tab("mixer"); a.page.wait_for_timeout(300)
        r["after Redo"] = a.js(GAINS); r["notice shown after Redo"] = a.js(NOTICE)["shown"]
        # the same solos switched off one by one with the Solo buttons: same end state?
        a.js("document.getElementById('undoBtn').click()"); a.page.wait_for_timeout(400); a.tab("mixer")
        for ch in ("delayReturn", "pad-0", "synth"): press(a, ch, "solo")
        a.page.wait_for_timeout(450); r["same solos switched off with their own buttons"] = a.js(GAINS)
        r["errors"] = list(a.errors); r["dialogs"] = list(a.dialogs)
        res["clear"] = r; print(json.dumps(r, indent=1), flush=True)
    finally:
        a.close()


def load(br, both, out, res):
    base = json.loads((out.parent / "out" / "base.ovslab").read_text()); rows = {}
    def var(fn):
        v = copy.deepcopy(base); fn(v); return v
    def ret(v, *ks):
        for k in ks: v["mixer"][k + "Return"] = {"levelDb": 0, "balance": 0, "muted": False, "solo": True}
    cases = {"a pad": var(lambda v: v["pads"][0].__setitem__("solo", True)), "Drum Bus": var(lambda v: v["mixer"]["drumBus"].__setitem__("solo", True)),
             "Sampler": var(lambda v: v["mixer"]["sampler"].__setitem__("solo", True)), "Synth": var(lambda v: v["mixer"]["synth"].__setitem__("solo", True)),
             "Live Input": var(lambda v: v["mixer"]["live"].__setitem__("solo", True)), "Daybreak Return": var(lambda v: v["mixer"]["daybreakReturn"].__setitem__("solo", True)),
             "Reverb Return": var(lambda v: ret(v, "reverb")), "Compression + Delay Returns": var(lambda v: ret(v, "compression", "delay")),
             "pad + Reverb Return": var(lambda v: (ret(v, "reverb"), v["pads"][2].__setitem__("solo", True)))}
    for w, h in ((1400, 900), (1000, 800), (390, 844)):
        for folded in (False, True):
            a = App(br, both.url, cfg={"noAutosave": True}, viewport=(w, h))
            if folded: a.ctx.add_init_script("try{localStorage.setItem('shmungMixerReturnsFolded','1')}catch(e){}")
            a.open("new/index.html")
            try:
                a.start_audio(kit=False)
                for name, v in cases.items():
                    f = out / "v.ovslab"; f.write_text(json.dumps(v)); open_project_file(a, f)
                    elsewhere = a.js("(()=>{const b=document.getElementById('mixerSoloNotice');return {tab:document.querySelector('nav.tabs .tab.active')?.dataset.tab,noticeVisible:!!b&&b.offsetParent!==null,anySoloWordOnScreen:[...document.querySelectorAll('body *')].some(e=>e.offsetParent!==null&&e.children.length===0&&/^Solo[: ]/.test(e.textContent.trim())&&e.getBoundingClientRect().top<innerHeight)}})()")
                    a.tab("mixer"); a.page.wait_for_timeout(250); n = a.js(NOTICE)
                    rows[f"{w}px {'folded' if folded else 'open'} | {name}"] = {**n, "before opening the Mixer": elsewhere}
                rows[f"{w}px {'folded' if folded else 'open'} | errors"] = list(a.errors)
            finally:
                a.close()
    res["load"] = rows
    for k, v in rows.items(): print(k, v, flush=True)


COVER = """()=>{const lg=document.querySelector('.mixer-console-legend'),lr=lg.getBoundingClientRect(),vp=document.getElementById('mixerConsoleViewport').getBoundingClientRect(),nav=document.querySelector('nav.tabs').getBoundingClientRect();
  const phone=document.documentElement.classList.contains('phone');const out={scrollY:Math.round(scrollY),maxScroll:Math.round(document.documentElement.scrollHeight-innerHeight),legend:[Math.round(lr.top),Math.round(lr.bottom),Math.round(lr.height)],consoleBottom:Math.round(vp.bottom),
    covers_px:Math.max(0,Math.round(vp.bottom-lr.top)),position:getComputedStyle(lg).position,hidden:[]};
  for(const s of document.querySelectorAll('#mixerConsole .mixer-strip')){if(s.offsetParent===null)continue;const sr=s.getBoundingClientRect();if(sr.right<vp.left+4||sr.left>vp.right-4)continue;
    for(const e of s.querySelectorAll('button,input.mix-level,.mixer-return-note p')){const r=e.getBoundingClientRect();if(r.width<2||r.height<2)continue;const x=Math.min(Math.max(r.left+r.width/2,vp.left+2),vp.right-2),y=r.top+r.height/2;
      if(x<0||x>innerWidth||y<0||y>innerHeight)continue;const t=document.elementFromPoint(x,y);if(t&&(t===lg||lg.contains(t)))out.hidden.push(s.dataset.mixerChannel+':'+(e.className||e.tagName).toString().split(' ').slice(0,2).join('.'));}}
  return out;}"""


def cover(br, both, out, res):
    rows = {}
    for w, h in ((1400, 900), (1400, 700), (1000, 800), (390, 844), (390, 667)):
        a = App(br, both.url, cfg={"noAutosave": True}, viewport=(w, h)).open("new/index.html")
        try:
            a.full_machine(); a.tab("mixer"); a.page.wait_for_timeout(300)
            geo = "(()=>{const q=s=>document.querySelector(s).getBoundingClientRect(),c=q('#mixerConsoleViewport'),l=q('.mixer-console-legend'),s=q(\".mixer-strip[data-mixer-channel='drumBus']\"),p=q('.mixer-console-panel');return {console:[Math.round(c.top+scrollY),Math.round(c.height)],legend:[Math.round(l.top+scrollY),Math.round(l.height)],strip:[Math.round(s.left),Math.round(s.top+scrollY),Math.round(s.height)],panelH:Math.round(p.height),docH:document.documentElement.scrollHeight,scrollY:Math.round(scrollY),vscroll:document.getElementById('mixerConsoleViewport').scrollLeft}})()"
            a.js("window.scrollTo(0,0)"); before = a.js(geo)
            press(a, "reverbReturn", "solo"); a.page.wait_for_timeout(300); after = a.js(geo)
            r = {"layout before solo": before, "layout after solo": after, "moved": {k: (before[k], after[k]) for k in before if before[k] != after[k]}}
            top = a.js(COVER); r["page at top"] = top
            a.page.screenshot(path=str(out / f"cover-{w}x{h}-top.png"))
            a.js("window.scrollTo(0,99999)"); a.page.wait_for_timeout(250); r["page at foot"] = a.js(COVER)
            a.page.screenshot(path=str(out / f"cover-{w}x{h}-foot.png"))
            # every strip, sideways: is any control still under the notice when the page is at its foot?
            still = []
            for x in range(0, 4200, 300):
                a.js("x=>{const v=document.getElementById('mixerConsoleViewport');v.style.scrollBehavior='auto';v.scrollLeft=x}", x); a.page.wait_for_timeout(60); still += a.js(COVER)["hidden"]
            r["controls still covered with the page at its foot (all strips)"] = sorted(set(still))
            a.js("window.scrollTo(0,0)"); press(a, "reverbReturn", "solo")
            rows[f"{w}x{h}"] = r; r["errors"] = list(a.errors)
            print(w, h, json.dumps({k: v for k, v in r.items()})[:1500], flush=True)
        finally:
            a.close()
    res["cover"] = rows


COUNT = """(()=>{const C=window.__C={raf:0,timers:0,timeouts:0};const raf=window.requestAnimationFrame;window.requestAnimationFrame=function(f){C.raf++;return raf.call(window,f);};
  const si=window.setInterval;window.setInterval=function(...a){C.timers++;return si.apply(window,a);};const st=window.setTimeout;window.setTimeout=function(...a){C.timeouts++;return st.apply(window,a);};})()"""


def cost(br, both, out, res):
    a = App(br, both.url, cfg={"noAutosave": True}); a.ctx.add_init_script(COUNT); a.open("new/index.html")
    try:
        a.start_audio(); a.tab("mixer"); a.page.wait_for_timeout(1500)
        cdp = a.ctx.new_cdp_session(a.page); cdp.send("Performance.enable")
        def metrics(): return {m["name"]: m["value"] for m in cdp.send("Performance.getMetrics")["metrics"]}
        def run(secs=8):
            c0 = a.js("({...window.__C})"); m0 = metrics(); t0 = time.time(); a.page.wait_for_timeout(int(secs * 1000)); m1 = metrics(); c1 = a.js("({...window.__C})"); dt = time.time() - t0
            return {"main thread busy %": round(100 * (m1["TaskDuration"] - m0["TaskDuration"]) / dt, 1), "script %": round(100 * (m1["ScriptDuration"] - m0["ScriptDuration"]) / dt, 2),
                    "layout %": round(100 * (m1["LayoutDuration"] - m0["LayoutDuration"]) / dt, 2), "style %": round(100 * (m1["RecalcStyleDuration"] - m0["RecalcStyleDuration"]) / dt, 2),
                    "layouts": int(m1["LayoutCount"] - m0["LayoutCount"]), "style recalcs": int(m1["RecalcStyleCount"] - m0["RecalcStyleCount"]),
                    "refresh callbacks /s": round((c1["raf"] - c0["raf"]) / dt), "new repeating timers": c1["timers"] - c0["timers"], "timeouts /s": round((c1["timeouts"] - c0["timeouts"]) / dt, 1)}
        rows = {}
        for rnd in range(3):
            rows[f"round {rnd + 1}: no solo"] = run()
            press(a, "reverbReturn", "solo"); a.page.wait_for_timeout(600)
            rows[f"round {rnd + 1}: Reverb Return on solo (notice pulsing)"] = run()
            a.page.click("#mixerReturnsMarker"); a.page.wait_for_timeout(400)
            rows[f"round {rnd + 1}: solo on and Returns folded (notice and marker pulsing)"] = run()
            a.page.click("#mixerReturnsMarker"); press(a, "reverbReturn", "solo"); a.page.wait_for_timeout(600)
        rows["animations running with a solo on"] = None
        press(a, "reverbReturn", "solo"); a.page.wait_for_timeout(300)
        rows["animations running with a solo on"] = a.js("document.getAnimations().map(x=>[x.animationName||'',x.effect&&x.effect.getKeyframes().map(k=>Object.keys(k).filter(p=>!['offset','easing','composite','computedOffset'].includes(p)).join(',')).join('|'),x.effect&&x.effect.target?(x.effect.target.id||x.effect.target.className):'',x.effect&&x.effect.pseudoElement||''])")
        a.page.emulate_media(reduced_motion="reduce"); a.page.wait_for_timeout(200)
        rows["animations with reduced motion asked for"] = a.js("document.getAnimations().filter(x=>x.animationName==='mixerSoloPulse').length")
        res["cost"] = rows; rows["errors"] = list(a.errors)
        for k, v in rows.items(): print(k, v, flush=True)
    finally:
        a.close()


LOOKJS = """()=>{const lum=c=>{const m=c.match(/[\\d.]+/g).map(Number);const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};return [.2126*f(m[0])+.7152*f(m[1])+.0722*f(m[2]),m];};
  const ratio=(a,b)=>{const x=Math.max(a,b),y=Math.min(a,b);return (x+.05)/(y+.05)};const mix=(a,b,t)=>'rgb('+a.map((v,i)=>Math.round(v*t+b[i]*(1-t))).join(',')+')';
  const s=document.getElementById('mixerSoloShow'),cs=getComputedStyle(s),c=document.getElementById('mixerSoloClear'),cc=getComputedStyle(c),lg=document.querySelector('.mixer-console-legend');
  const bgEl=getComputedStyle(lg,'::before').backgroundColor;const [lt,t]=lum(cs.color),[lb,b]=lum(cs.backgroundColor),[,page]=lum(bgEl);
  const dimT=mix(t,page,.58),dimB=mix(b,page,.58);
  const pick=e=>{let n=e;while(n){const g=getComputedStyle(n).backgroundColor;if(g&&!/rgba\\(0, 0, 0, 0\\)|transparent/.test(g))return g;n=n.parentElement}return 'rgb(255,255,255)'};
  return {theme:document.documentElement.dataset.theme,text:cs.color,fill:cs.backgroundColor,behind:bgEl,contrast_full:+ratio(lt,lb).toFixed(2),contrast_at_dimmest:+ratio(lum(dimT)[0],lum(dimB)[0]).toFixed(2),
    fill_against_page:+ratio(lb,lum(bgEl)[0]).toFixed(2),clear:+ratio(lum(cc.color)[0],lum(pick(c))[0]).toFixed(2),font:cs.fontSize,h:Math.round(s.getBoundingClientRect().height),w:Math.round(s.getBoundingClientRect().width)};}"""


def looks(br, both, out, res):
    rows = {}
    for look in LOOKS:
        ctx = br.new_context(viewport={"width": 1400, "height": 900}); errs = []
        ctx.add_init_script("try{localStorage.setItem('shmungThemeV2','%s');localStorage.setItem('shmungGardenV1','1');localStorage.setItem('shmungTipDismissed','1');}catch(e){}" % look)
        pg = ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e))); pg.goto(both.url + "new/index.html"); pg.wait_for_function("document.querySelector('#proSaves')!==null"); pg.wait_for_timeout(400)
        if pg.evaluate("document.body.classList.contains('daybreak-focus-mode')"): pg.evaluate("document.getElementById('workspaceFullBtn').click()")
        pg.evaluate("document.querySelector('.tab[data-tab=\"mixer\"]').click()"); pg.wait_for_timeout(300)
        pg.evaluate("document.querySelector(\".mixer-strip[data-mixer-channel='reverbReturn'] .solo\").click()"); pg.wait_for_timeout(250)
        m = pg.evaluate(LOOKJS)
        pg.evaluate("document.getElementById('mixerReturnsMarker').click()"); pg.wait_for_timeout(200)
        m["folded tag"] = pg.evaluate("(()=>{const c=getComputedStyle(document.getElementById('mixerReturnsMarker'),'::after');return [c.content,c.color,c.backgroundColor,c.fontSize]})()")
        pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(150); pg.screenshot(path=str(out / f"look-{look}-top.png"))
        m["errors"] = errs; rows[look] = m; print(look, m, flush=True); ctx.close()
    res["looks"] = rows


def keys(br, both, out, res):
    r = {}
    a = App(br, both.url, cfg={"noAutosave": True}).open("new/index.html")
    try:
        a.start_audio(); a.tab("mixer")
        st = lambda: {"playing": a.running(), "folded": a.js("document.getElementById('mixerConsole').classList.contains('returns-folded')"), "solos": a.js("[...document.querySelectorAll('.mixer-mini.solo.active')].length"),
                      "focus": a.js("document.activeElement.id||document.activeElement.tagName")}
        mk = a.js("(()=>{const m=document.getElementById('mixerReturnsMarker');return [m.tagName,m.type,m.getAttribute('role'),m.tabIndex,m.getAttribute('aria-expanded'),m.getAttribute('aria-label')]})()"); r["marker"] = mk
        a.page.focus("#mixerReturnsMarker"); a.page.keyboard.press("Space"); a.page.wait_for_timeout(300); r["Space on marker"] = st()
        a.page.keyboard.press("Enter"); a.page.wait_for_timeout(300); r["Enter on marker"] = st()
        press(a, "reverbReturn", "solo"); a.page.wait_for_timeout(200)
        a.page.focus("#mixerSoloShow"); a.page.keyboard.press("Space"); a.page.wait_for_timeout(500); r["Space on the notice name"] = st()
        a.page.focus("#mixerSoloClear"); a.page.keyboard.press("Space"); a.page.wait_for_timeout(400); r["Space on Clear"] = st()
        r["focus after Clear by keyboard"] = a.js("document.activeElement.id||document.activeElement.tagName")
        a.page.focus(strip("drumBus") + " .mute"); a.page.keyboard.press("Space"); a.page.wait_for_timeout(300); r["Space on a Mute button"] = {**st(), "muted": a.js("document.querySelector(\"%s .mute\").classList.contains('active')" % strip("drumBus"))}
        a.page.keyboard.press("Space"); a.page.wait_for_timeout(200)
        a.page.focus("#resetMixerBtn"); a.js("document.activeElement.blur()"); a.page.keyboard.press("Space"); a.page.wait_for_timeout(400); r["Space with nothing focused"] = st()
        a.page.keyboard.press("Space"); a.page.wait_for_timeout(400); r["Space again"] = st()
        # play, then Space on the marker and on Clear while playing: playback must carry on
        a.tab("sequencer"); a.click_step(0, 0); a.tab("mixer"); a.play(); press(a, "delayReturn", "solo"); a.page.wait_for_timeout(200)
        a.page.focus("#mixerReturnsMarker"); a.page.keyboard.press("Space"); a.page.wait_for_timeout(300); r["playing: Space on marker"] = st()
        a.page.keyboard.press("Space"); a.page.focus("#mixerSoloClear"); a.page.keyboard.press("Enter"); a.page.wait_for_timeout(300); r["playing: Enter on Clear"] = st(); a.stop()
        # tab order across the group boundary
        a.page.focus("#mix-send-live-daybreak"); seq = []
        for _ in range(6):
            a.page.keyboard.press("Tab"); seq.append(a.js("(()=>{const e=document.activeElement;return e.id||(((e.closest('.mixer-strip')||{}).dataset||{}).mixerChannel||'?')+':'+(e.className||e.tagName).toString().split(' ').slice(0,2).join('.')})()"))
        r["Tab order after Live Input's last send"] = seq
        # the fold is on this device only
        a.page.click("#mixerReturnsMarker"); a.page.wait_for_timeout(200)
        f = a.download_project(out / "folded.ovslab"); a.utility(False); txt = f.read_text()
        r["fold: in browser storage"] = a.js("localStorage.getItem('shmungMixerReturnsFolded')"); r["fold: the word 'fold' anywhere in the project file"] = ("old" in txt and "fold" in txt.lower() and "olded" in txt)
        r["undo label after folding"] = a.js("document.getElementById('undoBtn').textContent")
        # screen reader: the notice
        r["notice a11y"] = a.js("(()=>{const b=document.getElementById('mixerSoloNotice');return {role:b.getAttribute('role'),live:b.getAttribute('aria-live'),atomic:b.getAttribute('aria-atomic'),hiddenAttr:b.hidden,label:b.getAttribute('aria-label'),show:[document.getElementById('mixerSoloShow').textContent,document.getElementById('mixerSoloShow').title,document.getElementById('mixerSoloShow').getAttribute('aria-label')],clear:[document.getElementById('mixerSoloClear').textContent,document.getElementById('mixerSoloClear').getAttribute('aria-label'),document.getElementById('mixerSoloClear').title]}})()")
        # does the text node change when nothing changes (re-announcement on every redraw)?
        a.page.click("#mixerReturnsMarker"); press(a, "reverbReturn", "solo"); a.page.wait_for_timeout(200)
        a.js("window.__mut=0;new MutationObserver(l=>window.__mut+=l.length).observe(document.getElementById('mixerSoloNotice'),{subtree:true,childList:true,characterData:true,attributes:true})")
        press(a, "drumBus", "mute"); press(a, "drumBus", "mute"); a.tab("effects"); a.tab("mixer"); a.page.wait_for_timeout(200); r["notice changes while the same solo stays on (mute x2, leave and return)"] = a.js("window.__mut")
        press(a, "delayReturn", "solo"); a.page.wait_for_timeout(200); r["notice changes when a second solo is added"] = a.js("window.__mut")
        r["errors"] = list(a.errors); r["dialogs"] = list(a.dialogs)
        res["keys"] = r
        for k, v in r.items(): print(k, v, flush=True)
    finally:
        a.close()


def main():
    mx, nx, both, out = (Path(x) for x in sys.argv[1:5]); which = sys.argv[5:] or ["live", "clear", "load", "cover", "cost", "looks", "keys"]
    ms, ns, bs = Server(mx), Server(nx), Server(both); res = {}
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=CHROME, headless=True, args=ARGS)
        for w in which:
            {"live": lambda: live(br, ms, ns, out, res), "clear": lambda: clear(br, ns, out, res), "load": lambda: load(br, bs, out, res), "cover": lambda: cover(br, bs, out, res),
             "cost": lambda: cost(br, bs, out, res), "looks": lambda: looks(br, bs, out, res), "keys": lambda: keys(br, bs, out, res)}[w]()
        br.close()
    for s in (ms, ns, bs): s.stop()
    (out / f"recheck-{'-'.join(which)}.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
