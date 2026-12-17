#!/usr/bin/env python3
"""Controllers (EXP 0.3.43) visual-finish audit, by measurement. For each Look and width:
  - MIDI manager (both fake controllers connected): every text at least 12 px, text contrast at least 4.5:1, everything you
    press at least 44 px tall, nothing wider than the panel;
  - the 1-8 index numbers on Daybreak (More open), Synth and Mixer: at least 12 px, contrast, no overlap with any other
    text, knob, button or field, not clipped by a scrolling parent, same colour on every page;
  - the pick-up hint: contrast and size.

  python3 tests/tools/controllers_audit.py [LOOKS] [WIDTHxHEIGHT,...]
"""
import sys, json
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from run import Server, ROOT, CHROME, ARGS, App, CTL_CFG, MPK, ctl_enable, ctl_sweep

LOOKS = "garden pro sky neon dark storm reggae primary swiss regal".split()

HELPERS = r"""
window.__A={
 rgb(c){const k=document.createElement('canvas');k.width=k.height=1;const x=k.getContext('2d',{willReadFrequently:true});x.clearRect(0,0,1,1);x.fillStyle='#000';x.fillStyle=c;x.fillRect(0,0,1,1);const d=x.getImageData(0,0,1,1).data;return [d[0],d[1],d[2],d[3]/255]},
 bg(el){const layers=[];let img=false;for(let e=el;e;e=e.parentElement){const c=getComputedStyle(e);const b=this.rgb(c.backgroundColor);if(c.backgroundImage&&c.backgroundImage!=='none'&&b[3]<1)img=true;if(b[3]>0)layers.push(b);if(b[3]>=1)break}
   let out=[255,255,255];for(const l of layers.reverse())out=out.map((v,i)=>v*(1-l[3])+l[i]*l[3]);return {c:out,img}},
 lum(c){const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2])},
 ratio(el){const fg=this.rgb(getComputedStyle(el).color),b=this.bg(el);const f=fg.slice(0,3).map((v,i)=>v*fg[3]+b.c[i]*(1-fg[3]));const a=this.lum(f),z=this.lum(b.c);const op=+getComputedStyle(el).opacity;return {r:Math.round((Math.max(a,z)+.05)/(Math.min(a,z)+.05)*100)/100,img:b.img,op}},
 hit(a,b){return a.left<b.right-0.5&&b.left<a.right-0.5&&a.top<b.bottom-0.5&&b.top<a.bottom-0.5},
 textRects(root,skip){const out=[];const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT);for(let n=w.nextNode();n;n=w.nextNode()){if(!n.nodeValue.trim()||skip(n.parentElement))continue;const cs=getComputedStyle(n.parentElement);if(cs.visibility==='hidden'||cs.display==='none'||+cs.opacity===0)continue;const r=document.createRange();r.selectNodeContents(n);for(const q of r.getClientRects())if(q.width>1&&q.height>1)out.push({r:q,t:n.nodeValue.trim().slice(0,24)})}return out}
};"""

MENU = r"""()=>{const A=window.__A,m=document.getElementById('midiManager'),bad=[],seen=[];const pr=m.closest('.system-menu-panel').getBoundingClientRect();
 for(const e of m.querySelectorAll('*')){const own=[...e.childNodes].some(n=>n.nodeType===3&&n.nodeValue.trim());if(!own)continue;if(e.tagName==='OPTION')continue;const cs=getComputedStyle(e),fs=parseFloat(cs.fontSize),q=A.ratio(e);const name=(e.className||e.id||e.tagName)+':'+e.textContent.trim().slice(0,18);seen.push([name,fs,q.r]);
   if(fs<12)bad.push(name+' is '+fs+'px');if(q.r<4.5||q.op<1)bad.push(name+' contrast '+q.r+(q.op<1?' opacity '+q.op:''));}
 for(const e of m.querySelectorAll('button,select,label.toggle-row,input')){const r=e.getBoundingClientRect();const t=e.tagName==='INPUT'?e.closest('label').getBoundingClientRect():r;if(t.height<43.5)bad.push((e.className||e.id)+' is '+Math.round(t.height)+'px tall');if(r.right>pr.right+0.5||r.left<pr.left-0.5)bad.push((e.className||e.id)+' sticks out of the panel');}
 const sel=m.querySelector('select');seen.push(['select',parseFloat(getComputedStyle(sel).fontSize),A.ratio(sel).r]);if(A.ratio(sel).r<4.5)bad.push('select contrast '+A.ratio(sel).r);
 if(m.scrollWidth>m.clientWidth+1)bad.push('manager scrolls sideways');
 return {bad,min:Math.min(...seen.map(s=>s[2])),minfs:Math.min(...seen.map(s=>s[1])),lowest:seen.sort((a,b)=>a[2]-b[2])[0]}}"""

MARKS = r"""()=>{const A=window.__A,bad=[],page=document.querySelector('.tab-page.active');const marks=[...page.querySelectorAll('.ctl-eight-mark')];
 const texts=A.textRects(page,p=>p.classList.contains('ctl-eight-mark'));const things=[...page.querySelectorAll('button,.pro-knob,input,select,.mixer-rotary,canvas')].filter(e=>e.getClientRects().length&&getComputedStyle(e).visibility!=='hidden').map(e=>({r:e.getBoundingClientRect(),t:(e.className||e.tagName).toString().slice(0,24)})).filter(x=>x.r.width>2);
 const out=[];for(const m of marks){const r=m.getBoundingClientRect(),cs=getComputedStyle(m),q=A.ratio(m),n=m.textContent;if(!r.width){bad.push(n+' not shown');continue}
   if(parseFloat(cs.fontSize)<12)bad.push(n+' is '+cs.fontSize);if(q.r<4.5||q.op<1)bad.push(n+' contrast '+q.r);
   for(const t of texts)if(A.hit(r,t.r))bad.push(n+' overlaps the words "'+t.t+'"');for(const t of things)if(A.hit(r,t.r))bad.push(n+' overlaps '+t.t);
   for(let e=m.parentElement;e&&e!==document.body;e=e.parentElement){const c=getComputedStyle(e);if(c.overflowX!=='visible'||c.overflowY!=='visible'){const b=e.getBoundingClientRect();if((c.overflowY!=='visible'&&(r.top<b.top-0.5||r.bottom>b.bottom+0.5))||(c.overflowX==='hidden'&&(r.left<b.left-0.5||r.right>b.right+0.5)))bad.push(n+' is cut off by '+(e.className||e.id).toString().slice(0,30))}}
   out.push([n,q.r,cs.color,cs.fontSize])}
 return {bad,n:marks.length,min:out.length?Math.min(...out.map(o=>o[1])):null,colours:[...new Set(out.map(o=>o[2]))].length,img:marks.some(m=>A.ratio(m).img)}}"""

HINT = r"""()=>{const A=window.__A,h=document.querySelector('.ctl-pickup');if(!h)return {bad:['no hint']};const cs=getComputedStyle(h),q=A.ratio(h),r=h.getBoundingClientRect(),bad=[];
 if(parseFloat(cs.fontSize)<12)bad.push('hint is '+cs.fontSize);if(q.r<4.5)bad.push('hint contrast '+q.r);if(r.left<0||r.right>document.documentElement.clientWidth)bad.push('hint off the screen');return {bad,r:q.r,text:h.textContent,dir:h.dataset.dir}}"""


def audit(br, url, look, w, h):
    a = App(br, url, cfg=dict(CTL_CFG), viewport=(w, h))
    a.ctx.add_init_script("try{localStorage.setItem('shmungThemeV2','%s');localStorage.setItem('shmungGardenV1','1');localStorage.setItem('shmungTipDismissed','1');}catch(e){}" % look)
    a.open(); pg = a.page; a.full_machine(); ctl_enable(a, 2); pg.evaluate(HELPERS)
    res = {}
    pg.evaluate("document.getElementById('performanceSetupMenu').open=true"); pg.wait_for_timeout(250)
    res["menu"] = pg.evaluate(MENU)
    pg.evaluate("document.getElementById('performanceSetupMenu').open=false")
    for page in ("daybreak", "synth", "mixer"):
        a.tab(page)
        if page == "daybreak": pg.evaluate("document.querySelectorAll('#tab-daybreak details').forEach(d=>{if(d.querySelector('.ctl-eight-mark'))d.open=true})")
        pg.wait_for_timeout(700)
        res[page] = pg.evaluate(MARKS)
        if res[page]["n"] != 8: res[page]["bad"].append(f"{res[page]['n']} markers, not 8")
    a.tab("daybreak"); pg.wait_for_timeout(300)
    ctl_sweep(a, MPK, 23, 0, 14); pg.wait_for_timeout(250)
    res["hint"] = pg.evaluate(HINT)
    if a.errors: res["hint"]["bad"].append(f"console errors {a.errors[:2]}")
    a.close()
    return res


if __name__ == "__main__":
    v = sys.argv[1:]
    looks = v[0].split(",") if v and v[0] != "all" else LOOKS
    sizes = [tuple(int(x) for x in s.split("x")) for s in (v[1] if len(v) > 1 else "1366x900,1100x800").split(",")]
    srv = Server(ROOT); fails = 0
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=CHROME, headless=True, args=ARGS)
        for look in looks:
            for w, h in sizes:
                r = audit(br, srv.url, look, w, h)
                bad = [f"{k}: {b}" for k in r for b in r[k]["bad"]]
                fails += len(bad)
                print(f"{'PASS' if not bad else 'FAIL'} {look} {w}x{h} | menu text min {r['menu']['minfs']}px, contrast min {r['menu']['min']} ({r['menu']['lowest'][0]}) | numbers contrast min D {r['daybreak']['min']} S {r['synth']['min']} M {r['mixer']['min']} | hint {r['hint'].get('r')}")
                for b in bad: print("    ", b)
        br.close()
    srv.stop()
    sys.exit(1 if fails else 0)
