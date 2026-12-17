"""Independent probe: with no controller and MIDI never enabled, is the page the same as origin/main? (checks 2 and 9)
Every element's box, the body's markup, and the pixels, on every tab; laptop 1366x900 and phone 390x844; the MIDI menu open (not enabled);
top bar height across widths; Undo/Redo and autosave with a controller in use."""
from common import *
import sys, io, re
from PIL import Image, ImageChops
ONLY = sys.argv[1:]
RES = {}
def rec(name, ok, detail=""):
    RES[name] = {"ok": bool(ok), "detail": str(detail)}; print(("PASS " if ok else "FAIL ") + name + ": " + str(detail)[:3000], flush=True)
def want(n): return not ONLY or any(n.startswith(o) for o in ONLY)
SIG = """()=>[...document.body.querySelectorAll('*')].filter(e=>!e.closest('#midiManager')&&!['SCRIPT','STYLE'].includes(e.tagName)&&!(e.parentElement&&e.parentElement.closest('ul')&&/Enable MIDI/.test(e.parentElement.closest('ul').textContent))).map(e=>{const r=e.getBoundingClientRect();return [e.tagName+(e.id?'#'+e.id:'')+(e.classList.length?'.'+[...e.classList].join('.'):''),Math.round(r.left*2)/2,Math.round(r.top*2)/2,Math.round(r.width*2)/2,Math.round(r.height*2)/2]})"""
HTML = """()=>{const c=document.body.cloneNode(true);c.querySelectorAll('#midiManager,script,style,canvas').forEach(x=>x.remove());c.querySelectorAll('ul').forEach(u=>{if(/Enable MIDI/.test(u.textContent))u.innerHTML=''});c.querySelectorAll('*').forEach(e=>{for(const at of [...e.attributes])if(/^(style)$/.test(at.name)&&/--|transform|width|height|left|top/.test(at.value))e.removeAttribute(at.name)});return c.innerHTML.replace(/<!--[^]*?-->/g,'')}"""
TABS = ["daybreak", "pads", "keyboard", "synth", "sequencer", "mixer", "effects", "guide"]
def norm(h): 
    h = re.sub(r"EXP 0\.3\.4[23] (Returns|Controllers)", "VERSION", h); h = re.sub(r"\s+", " ", h); h = re.sub(r"> <", "><", h); h = re.sub(r"[0-9a-f]{64}", "ID", h); h = re.sub(r"≈[\d.]+ ms", "LATENCY", h)
    return h
def pix(a): return Image.open(io.BytesIO(a.page.screenshot(animations="disabled"))).convert("RGB")
def pixdiff(x, y):
    if x.size != y.size: return -1, None
    d = ImageChops.difference(x, y); bb = d.getbbox()
    if not bb: return 0, None
    n = sum(1 for p_ in d.getdata() if p_ != (0, 0, 0)); return n, bb

with sync_playwright() as p:
    br = browser(p); srv = R.Server(ROOT); msrv = R.Server(MAIN_DIR)
    if want("U1"):
        for vp, label in (((1366, 900), "laptop 1366x900"), ((390, 844), "phone 390x844"), ((1100, 800), "1100x800")):
            apps = []
            for url in (msrv.url, srv.url):
                a = R.App(br, url, cfg={"noAutosave": True}, viewport=vp).open(); apps.append(a)
            m, b = apps; rows = []; bad = False
            def compare(where):
                global bad
                for x in (m, b): x.js("window.scrollTo(0,0)"); x.page.mouse.move(3, 3)
                m.page.wait_for_timeout(350)
                sm, sb = m.js(SIG), b.js(SIG); hm, hb = norm(m.js(HTML)), norm(b.js(HTML))
                nd = [(x[0], x[1:], y[1:]) for x, y in zip(sm, sb) if x != y] if len(sm) == len(sb) else None
                n, bb = pixdiff(pix(m), pix(b))
                names = sorted({x[0][:60] for x in nd}) if nd is not None else ["ELEMENT COUNT DIFFERS %d vs %d" % (len(sm), len(sb))]
                okk = hm == hb and nd is not None and all(("eyebrow" in x[0] or "footer" in x[0].lower() or x[0].startswith("SPAN")) for x in nd)
                if hm != hb:
                    i = next((k for k in range(min(len(hm), len(hb))) if hm[k] != hb[k]), min(len(hm), len(hb))); rows.append(f"   first markup difference at {i}: main '...{hm[max(0,i-80):i+120]}' HERE '...{hb[max(0,i-80):i+120]}'")
                rows.append(f"{where}: markup same {hm == hb}; boxes that differ {len(nd) if nd is not None else '?'} {names[:6]}{' e.g. ' + str(nd[0]) if nd else ''}; pixels that differ {n}{' in box ' + str(bb) if bb else ''}")
                if not (hm == hb and nd is not None): bad = True
                return nd, n, bb
            bad = False
            compare("as loaded (Daybreak Focus)")
            for x in (m, b): x.full_machine()
            for t in TABS:
                for x in (m, b): x.tab(t)
                compare(f"Full Machine, {t}")
            for x in (m, b): x.tab("effects"); x.js("window.scrollTo(0,0)"); x.page.mouse.move(3, 3)
            m.page.wait_for_timeout(400); p1 = pix(m); m.page.wait_for_timeout(700); p2 = pix(m); rows.append(f"(control: main's Effects page against itself 0.7 s later: pixels that differ {pixdiff(p1, p2)})")
            # the MIDI & Keys menu open, MIDI not enabled; and Project & tools
            for x in (m, b): x.tab("daybreak"); x.js("document.getElementById('performanceSetupMenu').open=true")
            nd, n, bb = compare("MIDI & Keys menu open, MIDI not enabled")
            for x in (m, b): x.page.screenshot(path=str(SHOTS / f"U1-menu-not-enabled-{label.split()[0]}-{'main' if x is m else 'branch'}.png"))
            for x in (m, b): x.js("document.getElementById('performanceSetupMenu').open=false;document.getElementById('utilityMenu').open=true")
            compare("Project & tools menu open")
            for x in (m, b): x.js("document.getElementById('utilityMenu').open=false")
            ls = [x.js("JSON.stringify(Object.keys(localStorage).sort().map(k=>[k,localStorage.getItem(k)]))") for x in (m, b)]
            rows.append(f"localStorage identical: {ls[0] == ls[1]} ({[k for k, _ in json.loads(ls[1])]})")
            errs = (m.errors, b.errors)
            rec(f"U1 {label}: no controller, MIDI never enabled, against main", not bad and ls[0] == ls[1], " | ".join(rows) + f" | console errors main/branch {errs}")
            m.close(); b.close()
    if want("U2"):
        # a few other Looks at laptop size, two pages each
        rows = []; bad = False
        apps = [R.App(br, url, cfg={"noAutosave": True}, viewport=(1366, 900)).open() for url in (msrv.url, srv.url)]; m, b = apps
        for x in apps: x.full_machine()
        for look in ("pro", "sky", "neon", "dark", "storm", "reggae", "primary", "swiss", "regal"):
            for x in apps: R.set_look(x, look)
            for t in ("daybreak", "mixer", "synth"):
                for x in apps: x.tab(t); x.js("window.scrollTo(0,0)"); x.page.mouse.move(3, 3)
                m.page.wait_for_timeout(300); sm, sb = m.js(SIG), b.js(SIG)
                nd = [(x[0], x[1:], y[1:]) for x, y in zip(sm, sb) if x != y] if len(sm) == len(sb) else None
                n, bb = pixdiff(pix(m), pix(b))
                if nd is None or [x for x in nd if "eyebrow" not in x[0]] or (n and bb and bb[1] > 60 and bb[3] < 880): bad = True
                rows.append(f"{look}/{t}: boxes differ {len(nd) if nd is not None else '?'} {sorted({x[0][:40] for x in (nd or [])})[:4]}, pixels {n} {bb or ''}")
        rec("U2 nine other Looks, Daybreak / Mixer / Synth pages at 1366x900 against main", not bad, " | ".join(rows)); [x.close() for x in apps]
    if want("U3"):
        # top bar height across widths, main vs branch, Full Machine and Daybreak Focus
        BAR = "()=>{const t=document.querySelector('.topbar');return t?Math.round(t.getBoundingClientRect().height*10)/10:null}"
        out = []
        for look in ("garden", "sky", "swiss", "regal", "pro"):
            apps = [R.App(br, url, cfg={"noAutosave": True}, viewport=(1366, 900)).open() for url in (msrv.url, srv.url)]; m, b = apps
            for x in apps: R.set_look(x, look)
            for mode in ("focus", "full"):
                if mode == "full":
                    for x in apps: x.full_machine()
                diffs = []
                for w in list(range(700, 1001, 3)) + [1024, 1100, 1280, 1366, 1440, 1920]:
                    hs = []
                    for x in apps: x.page.set_viewport_size({"width": w, "height": 900}); x.page.wait_for_timeout(60); hs.append(x.js(BAR))
                    if hs[0] != hs[1]: diffs.append((w, hs[0], hs[1]))
                if diffs:
                    runs = []; s = diffs[0][0]; prev = s
                    for w, _, _ in diffs[1:]:
                        if w - prev > 3: runs.append((s, prev)); s = w
                        prev = w
                    runs.append((s, prev))
                    out.append(f"{look} {mode}: differs at {len(diffs)} widths, ranges {runs}, e.g. {diffs[0]} and {diffs[-1]} (width, main px, here px)")
                else: out.append(f"{look} {mode}: same at every width tested")
            [x.close() for x in apps]
        rec("U3 top bar height against main, 700-1000 px every 3 px plus six wider (five Looks)", all("same at" in o for o in out), " | ".join(out))
    if want("U4"):
        # Undo / Redo and autosave with a controller in use
        out = []; ok = True
        a = R.App(br, srv.url, cfg={"midi": "controllers", "fastAutosave": 1500}, viewport=(1366, 900)).open(); a.start_audio(); enable(a); a.tab("daybreak"); a.page.wait_for_timeout(1300)
        H = "()=>({undo:document.getElementById('undoBtn').disabled?null:document.getElementById('undoBtn').title,redo:document.getElementById('redoBtn').disabled?null:document.getElementById('redoBtn').title})"
        mouse_set(a, "#daybreakFeedback", 30); h0 = a.js(H)
        a.js("""async()=>{for(let v=20;v<=90;v++){window.__T.send('Akai MPK49 Port 1',[0xB0,23,v]);await new Promise(r=>setTimeout(r,8));}}"""); v1 = val(a, "#daybreakFeedback"); a.page.wait_for_timeout(1500); h1 = a.js(H)
        a.js("document.getElementById('undoBtn').click()"); a.page.wait_for_timeout(200); v2 = val(a, "#daybreakFeedback"); h2 = a.js(H); a.js("document.getElementById('redoBtn').click()"); a.page.wait_for_timeout(200); v3 = val(a, "#daybreakFeedback")
        good = v1 == 71 and v2 == 30 and v3 == 71; ok &= good; out.append(f"MPK knob takes Feedback 30 -> {v1}; history then {h1}; Undo -> {v2}; Redo -> {v3} {'ok' if good else 'BAD'}")
        for _ in range(10): send(a, PUSH, [0xB0, 73, 1])
        a.page.wait_for_timeout(1500); m1 = val(a, "#daybreakMix"); h3 = a.js(H); a.js("document.getElementById('undoBtn').click()"); a.page.wait_for_timeout(200); m2 = val(a, "#daybreakMix")
        good = m1 == 62 and m2 == 52; ok &= good; out.append(f"Push encoder 3 x10 takes Echo level 52 -> {m1}; history {h3}; one Undo -> {m2} {'ok' if good else 'BAD (not one undo step)'}")
        # undo while the knob is still awake (not yet committed)
        a.page.wait_for_timeout(1400); mouse_set(a, "#daybreakFeedback", 30)
        a.js("""async()=>{for(let v=20;v<=90;v++){window.__T.send('Akai MPK49 Port 1',[0xB0,23,v]);await new Promise(r=>setTimeout(r,8));}}"""); a.js("document.getElementById('undoBtn').click()"); a.page.wait_for_timeout(100); vu = val(a, "#daybreakFeedback"); a.page.wait_for_timeout(1500); vv = val(a, "#daybreakFeedback"); hh = a.js(H)
        out.append(f"Undo pressed straight after a knob move (knob still awake): Feedback 71 -> {vu}, 1.5 s later {vv}, history {hh}")
        # tempo encoder and undo
        t0 = a.js("document.getElementById('tempoInput').value")
        for _ in range(7): send(a, PUSH, [0xB0, 14, 1])
        a.page.wait_for_timeout(600); t1 = a.js("document.getElementById('tempoInput').value"); a.js("document.getElementById('undoBtn').click()"); a.page.wait_for_timeout(200); t2 = a.js("document.getElementById('tempoInput').value"); out.append(f"tempo encoder {t0} -> {t1}; Undo -> {t2}; history title {a.js(H)}")
        # autosave: a knob move is stored and comes back
        a.js("window.__T.puts.length=0"); a.page.wait_for_timeout(1400); mouse_set(a, "#daybreakFeedback", 30)
        a.js("""async()=>{for(let v=20;v<=90;v++){window.__T.send('Akai MPK49 Port 1',[0xB0,23,v]);await new Promise(r=>setTimeout(r,8));}}"""); a.page.wait_for_timeout(5000)
        puts = [p_[0] for p_ in a.js("window.__T.puts")]; a.page.close(); a.open(); a.page.wait_for_timeout(800); a.tab("daybreak") if not a.js("document.body.classList.contains('daybreak-focus-mode')") else None; vb = val(a, "#daybreakFeedback")
        good = vb == 71; ok &= good; out.append(f"after a knob move, stored within 5 s: writes {sorted(set(puts))[:4]}; page reopened: Feedback {vb} {'ok' if good else 'BAD'}")
        rec("U4 Undo/Redo and autosave with controller moves", ok, " | ".join(out) + f" | errors {a.errors}"); a.close()
        # history without MIDI: same as main for a mouse change
        res = []
        for url in (msrv.url, srv.url):
            x = R.App(br, url, cfg={"noAutosave": True}, viewport=(1366, 900)).open(); x.full_machine(); x.tab("daybreak")
            x.page.locator("#daybreakFeedback").focus(); x.page.keyboard.press("ArrowRight"); x.page.keyboard.press("ArrowRight"); x.page.keyboard.press("Tab"); x.page.wait_for_timeout(200); t1 = x.js(H); v1 = val(x, "#daybreakFeedback")
            x.js("document.getElementById('undoBtn').click()"); x.page.wait_for_timeout(150); v2 = val(x, "#daybreakFeedback"); t2 = x.js(H)
            x.js("document.getElementById('performanceSetupMenu').open=true"); x.page.wait_for_timeout(100)
            res.append((v1, t1, v2, t2)); x.close()
        rec("U4b Undo/Redo by keyboard with MIDI never enabled: same as main", res[0] == res[1], f"main {res[0]} | here {res[1]}")
    (HERE / ("untouched_result" + ("_" + "_".join(ONLY) if ONLY else "") + ".json")).write_text(json.dumps(RES, indent=1))
    br.close(); srv.stop(); msrv.stop()
