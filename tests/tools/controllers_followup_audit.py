#!/usr/bin/env python3
"""Controllers follow-up audit, by measurement (after the independent check).

  python3 tests/tools/controllers_followup_audit.py hints [LOOKS] [WIDTHxHEIGHT,...]
      every one of the eight waiting to pick up on Daybreak (More open), Synth and Mixer, each scrolled into view: the hint's box
      must not touch any word, number, knob, button or field of the page (its own value readout and name included), must be
      inside the window and inside every panel that clips, and must be shown.
  python3 tests/tools/controllers_followup_audit.py bar [LOOKS] [WIDTHS]
      the top bar's height and the MIDI & Keys button's box with Learn off and on, Full Machine; contrast of the sign.
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from run import Server, ROOT, CHROME, ARGS, App, CTL_CFG, ctl_enable
from controllers_followup_shots import all_hints, DAYBREAK, SYNTH, MIXER
from controllers_audit import HELPERS

LOOKS = "garden pro sky neon dark storm reggae primary swiss regal".split()

HINTS = r"""i=>{const A=window.__A,page=document.querySelector('.tab-page.active'),h=document.querySelectorAll('.ctl-pickup')[i],el=h.ctlEl,bad=[];
 const hit=(a,b)=>a.left<b.right-.5&&b.left<a.right-.5&&a.top<b.bottom-.5&&b.top<a.bottom-.5;
 el.scrollIntoView({block:'center',inline:'center'});
 return new Promise(res=>setTimeout(()=>{const r=h.getBoundingClientRect(),cs=getComputedStyle(h),host=el.closest('.mixer-strip,label'),nm=(el.id||host.dataset.mixerChannel),a=h.ctlAnchor;
   if(cs.visibility==='hidden'||!r.width){res({nm,bad:['not shown']});return}
   for(const t of A.textRects(page,p=>!!p.closest('.ctl-pickup')))if(hit(r,t.r))bad.push('on the words "'+t.t+'"');
   for(const e of page.querySelectorAll('button,select,input,.pro-knob,.mixer-rotary'))if(e!==a&&e!==el&&!e.contains(a)&&e.getClientRects().length&&getComputedStyle(e).visibility!=='hidden'&&hit(r,e.getBoundingClientRect()))bad.push('on '+(e.id||e.className||e.tagName));
   if(r.left<0||r.right>document.documentElement.clientWidth||r.top<0||r.bottom>innerHeight)bad.push('outside the window');
   for(let e=host.parentElement;e&&e!==document.body;e=e.parentElement){const c=getComputedStyle(e),q=e.getBoundingClientRect();if((c.overflowX!=='visible'&&(r.left<q.left-1||r.right>q.right+1))||(c.overflowY!=='visible'&&(r.top<q.top-1||r.bottom>q.bottom+1))){bad.push('cut off by '+(e.id||e.className));break}}
   const hb=host.getBoundingClientRect(),dist=Math.max(0,Math.max(hb.left-r.right,r.left-hb.right),Math.max(hb.top-r.bottom,r.top-hb.bottom));if(dist>8)bad.push('away from its control by '+Math.round(dist)+'px');
   if(parseFloat(cs.fontSize)<12)bad.push('text '+cs.fontSize);
   const f=A.rgb(cs.color),b=A.rgb(cs.backgroundColor),x=A.lum(f),z=A.lum(b),ratio=Math.round((Math.max(x,z)+.05)/(Math.min(x,z)+.05)*10)/10;if(ratio<4.5)bad.push('arrow contrast '+ratio);
   res({nm,bad,ratio,form:h.classList.contains('is-mark')?'arrow':h.classList.contains('is-short')?'short':'tag',dir:h.dataset.dir})},420))}"""

BAR = """()=>{const t=document.querySelector('header.topbar').getBoundingClientRect(),s=document.querySelector('#performanceSetupMenu>summary'),r=s.getBoundingClientRect(),g=s.querySelector('.ctl-learn-sign');let fit=null,ratio=null;
 if(g){const x=document.createRange();x.selectNodeContents(g);const q=x.getBoundingClientRect();fit=[+(q.left-r.left).toFixed(1),+(r.right-q.right).toFixed(1)];const A=window.__A,f=A.rgb(getComputedStyle(g).color),b=A.rgb(getComputedStyle(s).backgroundColor),a=A.lum(f),z=A.lum(b);ratio=Math.round((Math.max(a,z)+.05)/(Math.min(a,z)+.05)*10)/10}
 return {bar:+t.height.toFixed(2),btn:[+r.left.toFixed(1),+r.top.toFixed(1),+r.width.toFixed(2),+r.height.toFixed(2)],wide:document.documentElement.scrollWidth,fit,ratio,font:g?getComputedStyle(g).fontSize:null}}"""


def app(br, url, look, w, h):
    a = App(br, url, cfg=dict(CTL_CFG), viewport=(w, h))
    a.ctx.add_init_script("try{localStorage.setItem('shmungThemeV2','%s');localStorage.setItem('shmungGardenV1','1');localStorage.setItem('shmungTipDismissed','1');}catch(e){}" % look)
    a.open(); a.full_machine(); ctl_enable(a, 2); a.page.evaluate(HELPERS)
    return a


def settled(pg, js):
    pg.mouse.move(4, 500); last = None
    for _ in range(20):
        pg.wait_for_timeout(200); m = pg.evaluate(js)
        if m == last: return m
        last = m
    return last


def hints(br, url, look, w, h):
    a = app(br, url, look, w, h); pg = a.page; bad = []; forms = {}
    for page, ccs, sels in (("daybreak", range(22, 30), DAYBREAK), ("synth", range(22, 30), SYNTH), ("mixer", range(13, 20), MIXER)):
        a.tab(page)
        if page == "daybreak": pg.evaluate("document.querySelectorAll('#tab-daybreak details').forEach(d=>{if(d.querySelector('.ctl-eight-mark')||d.querySelector('#daybreakHPF'))d.open=true})")
        pg.wait_for_timeout(700); all_hints(a, ccs, sels)
        n = pg.evaluate("document.querySelectorAll('.ctl-pickup').length")
        res = [pg.evaluate(HINTS, i) for i in range(n)]   # one control at a time, scrolled to the middle of the window as a player would have it
        forms[page] = " ".join(f"{r['nm']}:{r.get('form','-')}" for r in res)
        bad += [f"{page} {r['nm']}: {b}" for r in res for b in r["bad"]]
        if n < 6: bad.append(f"{page}: only {n} hints to measure")
    errs = a.errors[:]; a.close()
    return bad, forms, errs


def bar(br, url, look, w):
    a = app(br, url, look, w, 844 if w < 500 else 900); pg = a.page
    off = settled(pg, BAR); pg.evaluate("document.getElementById('midiLearnBtn').click()"); on = settled(pg, BAR)
    a.close()
    same = off["bar"] == on["bar"] and off["btn"] == on["btn"] and off["wide"] == on["wide"]
    fits = on["fit"] and min(on["fit"]) >= 1
    return off, on, same and fits and on["ratio"] >= 4.5 and float(on["font"][:-2]) >= 12


if __name__ == "__main__":
    v = sys.argv[1:]; mode = v[0]
    looks = v[1].split(",") if len(v) > 1 and v[1] != "all" else LOOKS
    srv = Server(ROOT); fails = 0
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=CHROME, headless=True, args=ARGS)
        if mode == "hints":
            sizes = [tuple(int(x) for x in s.split("x")) for s in (v[2] if len(v) > 2 else "1366x900,1100x800").split(",")]
            for w, h in sizes:
                for look in looks:
                    bad, forms, errs = hints(br, srv.url, look, w, h); fails += bool(bad or errs)
                    print(f"{'PASS' if not bad and not errs else 'FAIL'} {look} {w}x{h}: {forms}" + ("" if not bad else "\n   " + "\n   ".join(bad)) + (f"\n   console: {errs[:2]}" if errs else ""), flush=True)
        else:
            widths = [int(x) for x in (v[2] if len(v) > 2 else "761,790,820,900,965,1100").split(",")]
            for look in looks:
                for w in widths:
                    off, on, ok = bar(br, srv.url, look, w); fails += not ok
                    print(f"{'PASS' if ok else 'FAIL'} {look} {w}: top bar {off['bar']} px off, {on['bar']} px on; button {off['btn'][2]} x {off['btn'][3]} at {off['btn'][0]},{off['btn'][1]} off, {on['btn'][2]} x {on['btn'][3]} at {on['btn'][0]},{on['btn'][1]} on; sign words inset {on['fit']}, {on['font']}, contrast {on['ratio']}", flush=True)
        br.close()
    srv.stop()
    print("FAILS", fails)
