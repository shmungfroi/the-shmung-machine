"""Independent look at the new controller UI: screenshots (to be LOOKED at) and measurements (type size, target size, contrast,
overlaps, focus ring, names) in all ten Looks at 1366x900, Garden on a phone (390x844), and five Looks at 1100x800."""
from common import *
import sys, io
from PIL import Image
ONLY = sys.argv[1:]
LOOKS = R.LOOKS
RES = {}
def want(n): return not ONLY or any(n.startswith(o) for o in ONLY)
def app(br, url, vp, cfg=None):
    a = R.App(br, url, cfg={"midi": "controllers", "extraMidi": True, "noAutosave": True, **(cfg or {})}, viewport=vp).open(); a.start_audio(); return a
def setup_devices(a):
    enable(a, 3)
    a.js("""()=>{localStorage.setItem('shmungControllersV1',JSON.stringify({devices:{'Akai MPK49':{on:true,channel:0,full:true,learned:{'c0:12':{t:'id',id:'daybreakMix'},'c0:32':{t:'id',id:'playBtn'}}},'Other Synth':{on:false,channel:10,full:false,learned:{}}}}))}""")
    a.js("document.getElementById('midiOffBtn').click()"); a.page.wait_for_timeout(100); enable(a, 3)
def open_menu(a, o=True): a.js("o=>{document.getElementById('performanceSetupMenu').open=o}", o); a.page.wait_for_timeout(150)
def shot(a, name, clip=None):
    f = SHOTS / name; a.page.screenshot(path=str(f), clip=clip, animations="disabled"); return f
def rect(a, sel): return a.js("s=>{const e=document.querySelector(s);if(!e)return null;const r=e.getBoundingClientRect();return {x:r.left,y:r.top,width:r.width,height:r.height}}", sel)
def pad(r, d, vp):
    x = max(0, r["x"] - d); y = max(0, r["y"] - d); return {"x": x, "y": y, "width": min(vp[0] - x, r["width"] + 2 * d), "height": min(vp[1] - y, r["height"] + 2 * d)}
def sheet(files, name, cols):
    ims = [Image.open(f) for f in files]; w = max(i.width for i in ims); h = max(i.height for i in ims); rows = (len(ims) + cols - 1) // cols
    s = Image.new("RGB", (cols * w + (cols - 1) * 8, rows * h + (rows - 1) * 8), (128, 128, 128))
    for k, im in enumerate(ims): s.paste(im, ((k % cols) * (w + 8), (k // cols) * (h + 8)))
    s.save(SHOTS / name); return SHOTS / name
# measurements --------------------------------------------------------------------------------------------------
MEASURE = """(sel)=>{const out=[];const vis=e=>{const r=e.getBoundingClientRect(),c=getComputedStyle(e);return r.width>0&&r.height>0&&c.visibility!=='hidden'&&c.display!=='none'};
 const root=document.querySelector(sel);if(!root)return out;
 const walk=document.createTreeWalker(root,NodeFilter.SHOW_TEXT);let n;
 while(n=walk.nextNode()){if(!n.textContent.trim())continue;const e=n.parentElement;if(!vis(e))continue;const c=getComputedStyle(e);if(c.clipPath!=='none'&&e.getBoundingClientRect().width<=2)continue;const rg=document.createRange();rg.selectNodeContents(n);const r=rg.getBoundingClientRect();
  out.push({kind:'text',text:n.textContent.trim().slice(0,40),size:parseFloat(c.fontSize),color:c.color,opacity:c.opacity,x:r.left,y:r.top,w:r.width,h:r.height,cls:e.className&&e.className.toString().slice(0,40),tag:e.tagName,disabled:!!e.closest(':disabled')});}
 root.querySelectorAll('button,select,input,summary,label.toggle-row,a[href]').forEach(e=>{if(!vis(e))return;const r=e.getBoundingClientRect();out.push({kind:'target',text:(e.textContent||e.getAttribute('aria-label')||e.className).trim().slice(0,30),tag:e.tagName,cls:e.className.toString().slice(0,40),x:r.left,y:r.top,w:r.width,h:r.height,disabled:e.disabled||false,inLabel:!!e.closest('label')&&e.tagName==='INPUT'});});
 return out}"""
def lum(c):
    f = lambda v: v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4
    return .2126 * f(c[0] / 255) + .7152 * f(c[1] / 255) + .0722 * f(c[2] / 255)
def ratio(c1, c2):
    hi, lo = sorted((lum(c1), lum(c2)), reverse=True); return (hi + .05) / (lo + .05)
def text_contrast(im, t, scale=1):
    """contrast of a piece of text as drawn: the pixel in its box furthest from the box's background (its most common colour) against that background"""
    x0, y0, x1, y1 = [int(v * scale) for v in (t["x"] - 1, t["y"] - 1, t["x"] + t["w"] + 1, t["y"] + t["h"] + 1)]
    x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(im.width, x1), min(im.height, y1)
    if x1 - x0 < 2 or y1 - y0 < 2: return None
    px = list(im.crop((x0, y0, x1, y1)).getdata()); from collections import Counter
    bg = Counter(px).most_common(1)[0][0]; best = max(px, key=lambda q: ratio(q, bg)); return round(ratio(best, bg), 2), bg, best
def audit(a, sel, where, scale=1, min_target=44):
    items = a.js(MEASURE, sel); im = Image.open(io.BytesIO(a.page.screenshot(animations="disabled"))).convert("RGB"); bad = []; worst = 99; small = 99; smallest_t = 999
    vw, vh = a.page.viewport_size["width"], a.page.viewport_size["height"]
    for t in items:
        if t["y"] < 0 or t["y"] + t["h"] > vh or t["x"] < 0 or t["x"] + t["w"] > vw:
            if t["kind"] == "text": bad.append(f"{where}: '{t['text']}' runs outside the window ({t['x']:.0f},{t['y']:.0f} {t['w']:.0f}x{t['h']:.0f})")
            continue
        if t["kind"] == "text":
            small = min(small, t["size"])
            if t["size"] < 11.99: bad.append(f"{where}: '{t['text']}' is {t['size']} px")
            c = text_contrast(im, t, scale)
            if c:
                if not t["disabled"]: worst = min(worst, c[0])
                if c[0] < 4.5: bad.append(f"{where}: '{t['text']}' contrast {c[0]}:1 ({'disabled control' if t['disabled'] else 'live text'}; text {c[2]} on {c[1]})")
        else:
            if t["inLabel"]: continue
            smallest_t = min(smallest_t, t["h"])
            if t["h"] < min_target - .5: bad.append(f"{where}: target '{t['text']}' ({t['tag']}) is {t['w']:.0f}x{t['h']:.0f} px")
    return bad, worst, small, smallest_t
OVERLAP = """()=>{const out=[];const R=e=>e.getBoundingClientRect();const hit=(a,b)=>!(a.right<=b.left+.5||b.right<=a.left+.5||a.bottom<=b.top+.5||b.bottom<=a.top+.5);
 document.querySelectorAll('.ctl-eight-mark').forEach(m=>{const r=R(m);if(!r.width)return;const host=m.parentElement,scope=host.closest('.mixer-strip,.core-control,.knob-cell,label,.daybreak-return-control,.input-filter-control,.daybreak-character-control')||host;
  const w=document.createTreeWalker(scope,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){if(!n.textContent.trim()||m.contains(n))continue;const pe=n.parentElement;const c=getComputedStyle(pe);if(c.visibility==='hidden'||c.display==='none')continue;const g=document.createRange();g.selectNodeContents(n);for(const q of g.getClientRects())if(q.width>1&&hit(r,q))out.push(['number '+m.textContent+' over text',n.textContent.trim().slice(0,30)]);}
  scope.querySelectorAll('button,.pro-knob,.fx-knob,input,select,canvas,svg').forEach(k=>{const q=R(k);if(q.width>1&&hit(r,q))out.push(['number '+m.textContent+' over',k.tagName+'.'+k.className.toString().slice(0,30)])});
  if(r.left<0||r.right>innerWidth)out.push(['number '+m.textContent+' off the window',Math.round(r.left)]);
  const sc=scope.getBoundingClientRect();if(r.left<sc.left-22||r.right>sc.right+2||r.top<sc.top-2||r.bottom>sc.bottom+2)out.push(['number '+m.textContent+' outside its control box',[Math.round(r.left-sc.left),Math.round(r.top-sc.top)]]);
 });return out}"""
HINT = """()=>[...document.querySelectorAll('.ctl-pickup')].map(h=>{const r=h.getBoundingClientRect(),c=getComputedStyle(h);const under=[];const w=document.createTreeWalker(document.querySelector('main')||document.body,NodeFilter.SHOW_TEXT);let n;
  while(n=w.nextNode()){if(!n.textContent.trim())continue;const pe=n.parentElement;if(!pe.getClientRects().length)continue;const cs=getComputedStyle(pe);if(cs.visibility==='hidden')continue;const g=document.createRange();g.selectNodeContents(n);for(const q of g.getClientRects())if(q.width>1&&!(q.right<=r.left||r.right<=q.left||q.bottom<=r.top||r.bottom<=q.top)){under.push(n.textContent.trim().slice(0,24));break;}}
  return {text:h.textContent,short:h.classList.contains('is-short'),x:Math.round(r.left),y:Math.round(r.top),w:Math.round(r.width),h:Math.round(r.height),size:c.fontSize,inView:r.left>=0&&r.right<=innerWidth&&r.top>=0&&r.bottom<=innerHeight,covers:[...new Set(under)]}})"""
def wake_wait(a, cc, frm, to, port=MPK):
    """wake a knob so that it waits to pick up (never reaching the on-screen value)"""
    a.js("""async ([p,cc,f,t])=>{const s=f<=t?1:-1;for(let v=f;s>0?v<=t:v>=t;v+=s){window.__T.send(p,[0xB0,cc,v]);await new Promise(r=>setTimeout(r,6));}}""", [port, cc, frm, to]); a.page.wait_for_timeout(120)
def look_pass(a, look, vp, tag, shots):
    vpn = f"{vp[0]}x{vp[1]}"; bad = []; note = {}
    if look != "phone": R.set_look(a, look)
    # 1 the MIDI menu, three controllers, Learn on
    a.tab("daybreak"); open_menu(a); a.page.wait_for_timeout(200)
    send(a, MPK, [0x90, 60, 100]); a.js("document.querySelector(`.midi-device[data-device='Akai MPK49'] .midi-activity`).classList.add('is-on')")
    pr = rect(a, "#performanceSetupMenu .system-menu-panel"); f = shot(a, f"{tag}-menu-{look}.png", pad(pr, 10, vp)); shots.setdefault("menu", []).append(f)
    b, worst, small, st = audit(a, "#midiManager", f"{look} {vpn} menu"); bad += b; note["menu"] = f"worst live-text contrast {worst}:1, smallest type {small} px, shortest target {st:.0f} px"
    over = a.js("(()=>{const p=document.querySelector('#performanceSetupMenu .system-menu-panel').getBoundingClientRect(),m=document.getElementById('midiManager');return {panel:[Math.round(p.left),Math.round(p.top),Math.round(p.width),Math.round(p.height)],offRight:p.right>innerWidth,offBottom:p.bottom>innerHeight,scrollsInside:m.scrollHeight>m.clientHeight+1,sideways:m.scrollWidth>m.clientWidth+1,pageSideways:document.documentElement.scrollWidth>innerWidth+1}})()")
    note["menu_box"] = over
    if over["offRight"] or over["sideways"] or over["pageSideways"]: bad.append(f"{look} {vpn} menu: runs off or scrolls sideways {over}")
    # focus ring on each kind of control (keyboard)
    rings = []
    for sel in ("#midiLearnBtn", "#midiPanicBtn", ".midi-device-on", ".midi-device-channel", ".midi-device-full", ".midi-device-forget:not(:disabled)", "#midiOffBtn"):
        a.js("document.activeElement&&document.activeElement.blur()"); a.page.keyboard.press("Tab")   # put the page in keyboard mode
        ok_ = a.js("s=>{const e=document.querySelector('#midiManager '+s)||document.querySelector(s);if(!e)return null;e.focus({focusVisible:true});const c=getComputedStyle(e);return {fv:e.matches(':focus-visible'),style:c.outlineStyle,width:parseFloat(c.outlineWidth),color:c.outlineColor,offset:c.outlineOffset}}", sel)
        rings.append((sel, ok_))
        if ok_ and (ok_["style"] == "none" or ok_["width"] < 2): bad.append(f"{look} {vpn}: no visible focus ring on {sel}: {ok_}")
    a.js("document.querySelector('#midiManager .midi-device-on').focus({focusVisible:true})"); f = shot(a, f"{tag}-menu-focus-{look}.png", pad(pr, 10, vp)); shots.setdefault("focus", []).append(f)
    note["rings"] = {s: (r_ and (r_["style"], r_["width"], r_["color"])) for s, r_ in rings[:3]}
    a.js("document.activeElement&&document.activeElement.blur()")
    # Learn on + an Off controller are already in the list; a second state: Learn on
    a.js("document.getElementById('midiLearnBtn').click()"); a.page.wait_for_timeout(250); f = shot(a, f"{tag}-menu-learn-{look}.png", pad(pr, 10, vp)); shots.setdefault("learn", []).append(f)
    b, worst2, _, _ = audit(a, "#midiManager", f"{look} {vpn} menu, Learn on"); bad += b
    a.js("document.getElementById('midiLearnBtn').click()"); open_menu(a, False); a.page.wait_for_timeout(2600)   # let the toast go
    # 2 Daybreak page: the numbers (More open), and the hint under Feedback
    more = a.js("(()=>{const d=[...document.querySelectorAll('#tab-daybreak details')].filter(x=>x.querySelector('#daybreakHPF,#daybreakLPF,#daybreakReturnLevel'));d.forEach(x=>x.open=true);return d.length})()")
    a.page.wait_for_timeout(300)
    marks = a.js("[...document.querySelectorAll('.ctl-eight-mark')].map(m=>{const r=m.getBoundingClientRect(),c=getComputedStyle(m);return [m.textContent,Math.round(r.left),Math.round(r.top),r.width>0,c.fontSize,c.color]})")
    note["daybreak_marks"] = f"{sum(1 for m in marks if m[3])} of {len(marks)} numbers visible (More opened by the probe: {more} panel)"
    ov = a.js(OVERLAP); 
    if ov: bad.append(f"{look} {vpn} Daybreak numbers: {ov}")
    a.page.wait_for_timeout(1300); mouse_set(a, "#daybreakFeedback", 80); mouse_set(a, "#daybreakMix", 10); wake_wait(a, 23, 10, 40); wake_wait(a, 24, 120, 90)
    first = a.js("(()=>{const e=document.querySelector('.ctl-eight-mark');const s=(e.closest('section')||document.body);const m=[...document.querySelectorAll('.ctl-eight-mark')].filter(x=>x.getBoundingClientRect().width>0).map(x=>x.getBoundingClientRect());const t=Math.min(...m.map(r=>r.top)),b=Math.max(...m.map(r=>r.bottom));return [t,b]})()")
    a.js("y=>window.scrollTo(0,Math.max(0,y-140))", first[0] + a.js("window.scrollY")); a.page.wait_for_timeout(150)
    h = a.js(HINT); note["daybreak_hints"] = h
    for x in h:
        if not x["inView"] and vp[0] > 500: bad.append(f"{look} {vpn} Daybreak hint outside the window: {x}")
        if float(x["size"][:-2]) < 12: bad.append(f"{look} {vpn} hint type {x['size']}")
        if x["covers"]: bad.append(f"{look} {vpn} Daybreak hint '{x['text']}' lies over text: {x['covers']}")
    f = shot(a, f"{tag}-daybreak-{look}.png"); shots.setdefault("daybreak", []).append(f)
    b, w3, s3, _ = audit(a, ".ctl-pickup", f"{look} {vpn} hint"); bad += b; note["hint_contrast"] = w3
    im = Image.open(io.BytesIO(a.page.screenshot(animations="disabled"))).convert("RGB"); mc = []
    for t in a.js("[...document.querySelectorAll('.ctl-eight-mark')].map(m=>{const g=document.createRange();g.selectNodeContents(m);const r=g.getBoundingClientRect();return {text:m.textContent,x:r.left,y:r.top,w:r.width,h:r.height}}).filter(t=>t.w>0&&t.y>0&&t.y<innerHeight)"):
        c = text_contrast(im, t); 
        if c: mc.append(c[0]); 
        if c and c[0] < 4.5: bad.append(f"{look} {vpn} number {t['text']} on the Daybreak page: contrast {c[0]}:1")
    note["number_contrast_daybreak"] = min(mc) if mc else None
    a.page.wait_for_timeout(1300); a.js("window.scrollTo(0,0)")
    # 3 Mixer page: numbers and the hint under a strip (MPK fader 2 waiting, MPK knob 3 waiting)
    a.tab("mixer"); a.page.wait_for_timeout(400)
    ov = a.js(OVERLAP)
    if ov: bad.append(f"{look} {vpn} Mixer numbers: {ov}")
    a.js("(()=>{const e=document.querySelector(`.mixer-strip[data-mixer-channel='drumBus'] .mix-level`);e.scrollIntoView({block:'center'})})()"); a.page.wait_for_timeout(200)
    mouse_set(a, ".mixer-strip[data-mixer-channel='drumBus'] .mix-level", -40); mouse_set(a, ".mixer-strip[data-mixer-channel='synth'] .mix-level", 6)
    wake_wait(a, 13, 120, 80); wake_wait(a, 24, 10, 50)
    h = a.js(HINT); note["mixer_hints"] = h
    for x in h:
        if not x["inView"]: bad.append(f"{look} {vpn} Mixer hint outside the window: {x}")
        if x["covers"]: bad.append(f"{look} {vpn} Mixer hint '{x['text']}' lies over text: {x['covers']}")
    f = shot(a, f"{tag}-mixer-{look}.png"); shots.setdefault("mixer", []).append(f)
    im = Image.open(io.BytesIO(a.page.screenshot(animations="disabled"))).convert("RGB"); mc = []
    for t in a.js("[...document.querySelectorAll('.ctl-eight-mark')].map(m=>{const g=document.createRange();g.selectNodeContents(m);const r=g.getBoundingClientRect();return {text:m.textContent,x:r.left,y:r.top,w:r.width,h:r.height}}).filter(t=>t.w>0&&t.y>0&&t.y<innerHeight&&t.x>0&&t.x<innerWidth)"):
        c = text_contrast(im, t)
        if c: mc.append(c[0])
        if c and c[0] < 4.5: bad.append(f"{look} {vpn} number {t['text']} on the Mixer page: contrast {c[0]}:1")
    note["number_contrast_mixer"] = min(mc) if mc else None
    b, w4, _, _ = audit(a, ".ctl-pickup", f"{look} {vpn} mixer hint"); bad += b
    a.page.wait_for_timeout(1300); a.js("window.scrollTo(0,0)")
    # 4 Synth page
    a.tab("synth"); a.page.wait_for_timeout(300); ov = a.js(OVERLAP)
    if ov: bad.append(f"{look} {vpn} Synth numbers: {ov}")
    a.js("(()=>{const e=document.querySelector('.ctl-eight-mark');if(e)e.scrollIntoView({block:'center'})})()"); mouse_set(a, "#synthCutoff", 8000); wake_wait(a, 26, 5, 30); a.page.wait_for_timeout(100)
    h = a.js(HINT); note["synth_hints"] = h
    for x in h:
        if x["covers"]: bad.append(f"{look} {vpn} Synth hint '{x['text']}' lies over text: {x['covers']}")
    f = shot(a, f"{tag}-synth-{look}.png"); shots.setdefault("synth", []).append(f)
    a.page.wait_for_timeout(1300); a.js("window.scrollTo(0,0)")
    return bad, note

with sync_playwright() as p:
    br = browser(p); srv = R.Server(ROOT)
    for tag, vp, looks in (("L", (1366, 900), LOOKS), ("M", (1100, 800), ["pro", "neon", "reggae", "regal", "swiss"]), ("P", (390, 844), ["phone"])):
        if not want(tag): continue
        a = app(br, srv.url, vp); a.full_machine(); setup_devices(a); shots = {}; allbad = []; notes = {}
        for look in looks:
            try: bad, note = look_pass(a, look, vp, tag, shots)
            except Exception as e:
                import traceback; traceback.print_exc(); bad, note = [f"{look}: probe error {e}"], {}
            allbad += bad; notes[look] = note; print(f"--- {tag} {look}: {len(bad)} measured problems; {json.dumps(note)[:900]}", flush=True)
            for x in bad: print("   ", x[:400])
        RES[tag] = {"bad": allbad, "notes": notes, "errors": a.errors}
        print("console errors", a.errors)
        for kind, files in shots.items():
            if tag == "P": continue
            cols = 4 if kind in ("menu", "focus", "learn") else 2
            per = 8 if cols == 4 else 2
            for i in range(0, len(files), per): sheet(files[i:i + per], f"sheet-{tag}-{kind}-{i // per + 1}.png", cols if cols == 4 else 1)
        a.close()
    (HERE / ("look_result" + ("_" + "_".join(ONLY) if ONLY else "") + ".json")).write_text(json.dumps(RES, indent=1, default=str))
    br.close(); srv.stop()
