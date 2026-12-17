"""Independent adversarial probe of SPEC S2 (deliberate move + pick-up) through the fake MPK49. My own inputs, not the builders'.
Screen values are reported on the controller's 0-127 scale ("cv")."""
from common import *
import random, sys
ONLY = sys.argv[1:]
FB, CH, MIXC = "#daybreakFeedback", "#daybreakCharacter", "#daybreakMix"
# steps: [cc, value|None, wait]; records after each: ms, cc, value, {sel: cv}, hint texts
TR = """async ([p,steps,sels])=>{const out=[],t0=performance.now(),cv=s=>{const e=document.querySelector(s);if(!e)return null;if(e.tagName==='SELECT')return e.options.length>1?e.selectedIndex/(e.options.length-1)*127:0;const mn=+e.min||0,mx=+e.max||100;return Math.round((+e.value-mn)/(mx-mn)*1270)/10};
const snap=()=>[sels.map(cv),[...document.querySelectorAll('.ctl-pickup')].map(h=>h.textContent+(h.classList.contains('is-short')?'*':''))];
for(const [cc,v,w] of steps){if(v!=null)window.__T.send(p,[0xB0,cc,v]);out.push([Math.round(performance.now()-t0),cc,v,...snap()]);if(w>0)await new Promise(r=>setTimeout(r,w));}
out.push([Math.round(performance.now()-t0),null,null,...snap()]);return out}"""
def tr(a, steps, sels, port=MPK): return a.js(TR, [port, steps, sels])
def wobble(seed, lo, hi, seconds, cc=25, gmin=30, gmax=80, start=None):
    r = random.Random(seed); v = start if start is not None else (lo + hi) // 2; out = []; t = 0
    while t < seconds * 1000:
        v = max(lo, min(hi, v + (r.choice([-1, 0, 1]) if r.random() > .15 else r.choice([-3, -2, 2, 3])))); g = r.randint(gmin, gmax); out.append([cc, v, g]); t += g
    return out
def sleep(a, ms=1500): a.page.wait_for_timeout(ms)
def app(br, url, page="daybreak", cfg=None):
    a = R.App(br, url, cfg={"midi": "controllers", **(cfg or {})}, viewport=(1366, 900)).open()
    a.start_audio(kit=False); enable(a); a.tab(page); a.page.wait_for_timeout(150); return a
def changed(t, i=0):
    """list of (ms, cv) each time selector i's value changed during a trace"""
    out = []; prev = t[0][3][i]
    for row in t[1:]:
        if row[3][i] != prev: out.append((row[0], row[3][i])); prev = row[3][i]
    return out
RES = {}
def rec(name, ok, detail):
    RES[name] = {"ok": ok, "detail": detail}; print(("PASS " if ok else "FAIL ") + name + ": " + str(detail)[:1500], flush=True)
def want(n): return not ONLY or any(n.startswith(o) for o in ONLY)

with sync_playwright() as p:
    br = browser(p); srv = R.Server(ROOT)
    # ---- K1 wobble only, in every state
    if want("K1"):
        a = app(br, srv.url)
        eight_d = ["#daybreakSubdivision", FB, MIXC, CH, "#daybreakHPF", "#daybreakLPF", "#daybreakSpread", "#daybreakReturnLevel"]
        t = tr(a, wobble(11, 76, 83, 12), eight_d); rec("K1a wobble 76-83 for 12 s, Daybreak page, asleep", not changed(t, 3) and not any(r[4] for r in t), f"changes {changed(t,3)}")
        mouse_set(a, CH, 63)   # on-screen value inside the wobble (80 of 127)
        t = tr(a, wobble(12, 76, 83, 8), eight_d); rec("K1b wobble with the on-screen value inside the wobble range", not changed(t, 3) and not any(r[4] for r in t), f"changes {changed(t,3)} hints {[r[4] for r in t if r[4]][:2]}")
        t = tr(a, wobble(13, 76, 83, 8, gmin=4, gmax=12), eight_d); rec("K1c fast wobble (4-12 ms a value)", not changed(t, 3), f"changes {changed(t,3)}")
        a.tab("mixer"); a.page.wait_for_timeout(200)
        live = ".mixer-strip[data-mixer-channel='live'] .mix-level"
        t = tr(a, wobble(14, 76, 83, 8), [live]); rec("K1d wobble on the Mixer page (knob 4 = Live Input level)", not changed(t), f"changes {changed(t)}")
        a.tab("synth"); a.page.wait_for_timeout(200)
        t = tr(a, wobble(15, 76, 83, 8), ["#synthRelease"]); rec("K1e wobble on the Synth page (knob 4 = Release)", not changed(t), f"changes {changed(t)}")
        a.tab("daybreak")
        t = tr(a, wobble(16, 76, 84, 20), eight_d); c = changed(t, 3); rec("K1f MARGIN: wobble one value wider than recorded (76-84), 20 s", not c, f"{len(c)} changes, first {c[:6]}, hints seen {sorted({h for r in t for h in r[4]})}")
        sleep(a); mouse_set(a, CH, 20)
        t = tr(a, wobble(17, 74, 85, 20), eight_d); c = changed(t, 3); rec("K1g MARGIN: wobble 74-85 (12 wide), 20 s", not c, f"{len(c)} changes, first {c[:6]}, hints seen {sorted({h for r in t for h in r[4]})}")
        check_err = list(a.errors); rec("K1 console errors", not check_err, check_err); a.close()
    # ---- K2 sweep then wobble, at hand speeds, many seeds
    if want("K2"):
        a = app(br, srv.url); rows = []; worst_end = 0; worst_after = 0; late = 0; n = 0; shorts = []
        for gi, gap in enumerate((6, 12, 25, 45, 70)):
            for seed in range(6):
                up = seed % 2 == 0; sleep(a, 1450)
                mouse_set(a, FB, 39 if up else 75)   # 49.5 / 95 cv: the sweep crosses it
                rr = random.Random(100 * gi + seed)
                vals = list(range(30, 81)) if up else list(range(110, 79, -1))
                sweep = [[23, v, max(1, int(gap * rr.uniform(.6, 1.5)))] for v in vals]
                # a hand slowing to a stop: the last five values arrive 1.5x, 2x, 3x, 4x, 5x slower
                if seed >= 3:
                    for j, f in enumerate((1.5, 2, 3, 4, 5)): sweep[-5 + j][2] = int(gap * f)
                wob = wobble(1000 + 10 * gi + seed, 76, 83, 3, cc=23, start=80) if up else wobble(1000 + 10 * gi + seed, 77, 84, 3, cc=23, start=80)
                t = tr(a, sweep + wob, [FB]); i_end = len(sweep) - 1; t_end = t[i_end][0]; end_cv = t[i_end][3][0]
                after = [(ms - t_end, cv) for ms, cv in changed(t[i_end:], 0)]
                # screen steps of Feedback are 1.27 cv, so "at 80" is 80.0 (63%) 
                end_err = abs(end_cv - 80.0); final = t[-1][3][0]
                worst_end = max(worst_end, end_err); worst_after = max(worst_after, abs(final - end_cv)); n += 1
                if after and after[-1][0] > 300: late += 1
                if end_err > 1 or len(after) > 1 or (after and after[-1][0] > 300):
                    rows.append(f"gap {gap} seed {seed} {'up' if up else 'down'}{' slowing' if seed>=3 else ''}: at sweep end screen {end_cv} (knob 80), later changes {after}, final {final}")
                if end_err > 1: shorts.append(end_err)
        rec("K2 sweep then 3 s wobble (30 runs: 5 speeds x 6, half slowing to a stop)", not rows, f"{len(rows)} of {n} runs break 'ends on the knob value, at most one later change inside 300 ms'; worst screen-vs-knob at the end of the sweep {worst_end:.1f} cv; worst drift after the sweep {worst_after:.1f} cv; runs with a change later than 300 ms: {late} || " + " | ".join(rows))
        a.close()
    # ---- K3 slow turns from asleep
    if want("K3"):
        a = app(br, srv.url); out = []
        for gap in (15, 30, 45, 60, 100, 200):
            sleep(a, 1450); mouse_set(a, FB, 39)
            t = tr(a, [[23, v, gap] for v in range(40, 90)], [FB]); c = changed(t)
            out.append(f"{gap} ms a value ({1000//gap} values/s, full range in {127*gap/1000:.1f} s): {'followed from knob value ' + str(next(r[2] for r in t if r[0] >= c[0][0])) + ', final screen ' + str(t[-1][3][0]) if c else 'NEVER followed (screen stayed at ' + str(t[-1][3][0]) + ', knob went 40 to 89)'}")
        rec("K3 one steady slow turn from asleep, 40 to 89, crossing the on-screen value", all("NEVER" not in o for o in out), " | ".join(out)); a.close()
    # ---- K4 fast flicks and short moves near the ends
    if want("K4"):
        a = app(br, srv.url); out = []; ok = True
        def case(name, pre, steps, expect, sel=FB, cc=23, tol=1.3):
            global ok
            sleep(a, 1450); mouse_set(a, sel, pre); t = tr(a, [[cc, v, g] for v, g in steps] + [[cc, None, 400]], [sel]); got = t[-1][3][0]
            good = abs(got - expect) <= tol; ok = ok and good; out.append(f"{name}: screen ends {got} cv, knob ends {steps[-1][0]} -> {'ok' if good else 'NOT FOLLOWED'}")
        case("flick 0,64,127 (5 ms)", 50, [(0, 5), (64, 5), (127, 5)], 127)
        case("flick 127,60,0 (5 ms)", 50, [(127, 5), (60, 5), (0, 5)], 0)
        case("one-message jump: rests at 0 (sent 3 s ago), then a single 127", 50, [(0, 3000), (127, 5)], 127)
        case("flick up and straight back: 20,70,120,70,20 (8 ms)", 50, [(20, 8), (70, 8), (120, 8), (70, 8), (20, 8)], 20)
        case("fader near the bottom pulled shut: 6,5,4,3,2,1,0 (15 ms), screen at 5%", 5, [(6, 1500), (5, 15), (4, 15), (3, 15), (2, 15), (1, 15), (0, 15)], 0)
        case("knob near the top turned to full: 121..127 (15 ms), screen at 95%", 95, [(121, 1500)] + [(v, 15) for v in range(122, 128)], 127)
        case("rests at 60, moved 8 to 68 quickly: 62,64,66,68 (10 ms), screen at 50%", 50, [(60, 1500), (62, 10), (64, 10), (66, 10), (68, 10)], 68)
        case("fast pull to zero slowing at the end: 60..3 at 6 ms, then 2 (30 ms), 1 (60 ms), 0", 30, [(v, 6) for v in range(60, 2, -1)] + [(2, 30), (1, 60), (0, 10)], 0)
        case("fast push to full slowing at the end: 60..124 at 6 ms, then 125 (30), 126 (60), 127", 60, [(v, 6) for v in range(60, 125)] + [(125, 30), (126, 60), (127, 10)], 127)
        rec("K4 flicks, single jumps, short moves near the ends", ok, " | ".join(out)); a.close()
    # ---- K5 pick-up from above and below, with the hint
    if want("K5"):
        a = app(br, srv.url); out = []; ok = True
        sleep(a); mouse_set(a, FB, 80)   # 101.6 cv
        t = tr(a, [[23, v, 15] for v in range(20, 60)], [FB]); c = changed(t); hints = sorted({h for r in t for h in r[4]})
        good = not c and hints == ["Turn up to pick up"]; ok &= good; out.append(f"from below, not reaching (20-59, screen 101.6): changes {c}, hint {hints} {'ok' if good else 'BAD'}")
        t = tr(a, [[23, v, 15] for v in range(60, 120)], [FB]); c = changed(t); first = c[0] if c else None
        firstv = next((r[2] for r in t if c and r[0] >= c[0][0]), None)
        good = bool(c) and firstv is not None and 98 <= firstv <= 103 and abs(t[-1][3][0] - 119) <= 1.3 and not t[-1][4]; ok &= good
        out.append(f"carrying on up through it: first followed at knob {firstv}, first screen value {first}, final {t[-1][3][0]}, hint left {t[-1][4]} {'ok' if good else 'BAD'}")
        steps_ = [abs(c[i][1] - c[i - 1][1]) for i in range(1, len(c))]; out.append(f"largest screen step while following {max(steps_) if steps_ else 0:.1f} cv")
        sleep(a); mouse_set(a, FB, 20)   # 25.4 cv
        t = tr(a, [[23, v, 15] for v in range(119, 60, -1)], [FB]); c = changed(t); hints = sorted({h for r in t for h in r[4]})
        good = not c and hints == ["Turn down to pick up"]; ok &= good; out.append(f"from above, not reaching: changes {c}, hint {hints} {'ok' if good else 'BAD'}")
        t = tr(a, [[23, v, 15] for v in range(60, 5, -1)], [FB]); c = changed(t); firstv = next((r[2] for r in t if c and r[0] >= c[0][0]), None)
        good = bool(c) and firstv is not None and 22 <= firstv <= 29 and abs(t[-1][3][0] - 6) <= 1.3; ok &= good; out.append(f"carrying on down through it: first followed at knob {firstv}, final {t[-1][3][0]} {'ok' if good else 'BAD'}")
        # crossing in one big jump (never lands within 3)
        sleep(a); mouse_set(a, FB, 50)
        t = tr(a, [[23, 10, 10], [23, 40, 10], [23, 100, 10], [23, 120, 300]], [FB]); good = abs(t[-1][3][0] - 120) <= 1.3; ok &= good; out.append(f"crossing in one jump 40->100 over 63.5: final {t[-1][3][0]} {'ok' if good else 'BAD'}")
        # hint goes when the knob falls asleep without picking up
        sleep(a); mouse_set(a, FB, 90)
        t = tr(a, [[23, v, 15] for v in range(10, 40)] + [[23, None, 200]] * 9, [FB]); gone = next((r[0] - t[29][0] for r in t[30:] if not r[4]), None)
        good = gone is not None and gone <= 1400; ok &= good; out.append(f"hint goes {gone} ms after the knob stops short {'ok' if good else 'BAD'}")
        rec("K5 pick-up from below and above, hint", ok, " | ".join(out)); a.close()
    # ---- K6 on-screen change by mouse while following
    if want("K6"):
        a = app(br, srv.url); out = []; ok = True
        sleep(a); mouse_set(a, FB, 30)
        t1 = tr(a, [[23, v, 15] for v in range(20, 70)], [FB]); f1 = t1[-1][3][0]
        mouse_set(a, FB, 10)    # the mouse pulls it down to 12.7 cv while the knob is awake at 69
        t2 = tr(a, [[23, v, 15] for v in range(70, 100)], [FB]); c = changed(t2); hints = sorted({h for r in t2 for h in r[4]})
        good = abs(f1 - 69) <= 1.3 and not c and hints == ["Turn down to pick up"]; ok &= good
        out.append(f"following to {f1}; mouse sets 12.7; knob carries on up 70-99: screen changes {c}, hint {hints} {'ok' if good else 'BAD (jumped)'}")
        t3 = tr(a, [[23, v, 15] for v in range(99, 5, -1)], [FB]); c = changed(t3); firstv = next((r[2] for r in t3 if c and r[0] >= c[0][0]), None)
        good = firstv is not None and 9 <= firstv <= 16; ok &= good; out.append(f"turned back down: picks up at knob {firstv} {'ok' if good else 'BAD'}")
        # a real pointer drag on the mixer fader while the MPK fader is following it
        a.tab("mixer"); a.page.wait_for_timeout(200); drum = ".mixer-strip[data-mixer-channel='drumBus'] .mix-level"
        rng = a.js("s=>{const e=document.querySelector(s);return [+e.min,+e.max,+e.step||1,+e.value]}", drum)
        sleep(a); t = tr(a, [[13, v, 12] for v in range(0, 128)], [drum]); top = t[-1][3][0]
        sleep(a, 300); mouse_set(a, drum, rng[0] + (rng[1] - rng[0]) * .25)
        t = tr(a, [[13, 127, 30], [13, 126, 30], [13, 120, 30], [13, 110, 30]], [drum]); c = changed(t)
        good = abs(top - 127) < 1.5 and not c; ok &= good; out.append(f"MPK fader 2 to the top ({top}); mouse sets a quarter; fader moves 127-110: changes {c} {'ok' if good else 'BAD (jumped)'} (range {rng})")
        rec("K6 mouse change while following asks for pick-up again", ok, " | ".join(out)); a.close()
    # ---- K7 page change mid-move
    if want("K7"):
        a = app(br, srv.url); out = []; ok = True
        sleep(a); mouse_set(a, FB, 30)
        tr(a, [[23, v, 15] for v in range(20, 60)], [FB]); fb = val(a, FB)
        a.tab("synth"); a.page.wait_for_timeout(60)
        dec0 = val(a, "#synthDecay")
        t = tr(a, [[23, v, 15] for v in range(60, 90)], [FB, "#synthDecay"]); marks = a.js("[...document.querySelectorAll('.ctl-eight-mark')].map(m=>m.parentElement.textContent.replace(/\\s+/g,' ').trim().slice(0,24))")
        fb_c, de_c = changed(t, 0), changed(t, 1); hints = sorted({h for r in t for h in r[4]})
        good = not fb_c and (not de_c or abs(de_c[0][1] - t[0][3][1]) <= 4); ok &= good
        out.append(f"knob 2 following Feedback ({fb}); Synth page opened mid-move; knob carries on 60-89: Feedback changes {fb_c}; Decay (was {t[0][3][1]} cv) changes {de_c[:3]}, hints {hints}; markers now on {marks} {'ok' if good else 'BAD'}")
        a.tab("daybreak"); a.page.wait_for_timeout(60)
        t = tr(a, [[23, v, 15] for v in range(90, 110)], [FB, "#synthDecay"]); good = not changed(t, 1); ok &= good; out.append(f"back on Daybreak, knob carries on: Decay changes {changed(t,1)}, Feedback changes {changed(t,0)[:2]} hints {sorted({h for r in t for h in r[4]})}")
        # Daybreak Focus <-> Full machine, and a hint left behind by a page change?
        sleep(a); mouse_set(a, FB, 90); tr(a, [[23, v, 15] for v in range(10, 40)], [FB]); h1 = a.js("document.querySelectorAll('.ctl-pickup').length")
        a.tab("mixer"); a.page.wait_for_timeout(100); h2 = a.js("[...document.querySelectorAll('.ctl-pickup')].map(h=>{const r=h.getBoundingClientRect();return [h.textContent,Math.round(r.left),Math.round(r.top)]})")
        good = h1 == 1 and not h2; ok &= good; out.append(f"hint showing under Feedback, then Mixer page opened: hints still on screen {h2} {'ok' if good else 'BAD: the tag is left floating over a page its control is not on'}")
        if h2: a.page.screenshot(path=str(SHOTS / "K7-hint-left-after-page-change.png"))
        rec("K7 page change mid-move", ok, " | ".join(out)); a.close()
    # ---- K8 two controllers on the same control
    if want("K8"):
        a = app(br, srv.url); out = []; ok = True
        sleep(a); mouse_set(a, FB, 30); tr(a, [[23, v, 15] for v in range(20, 70)], [FB]); f1 = val(a, FB)
        for _ in range(20): send(a, PUSH, [0xB0, 72, 127])      # Push encoder 2, 20 clicks left
        f2 = val(a, FB); t = tr(a, [[23, v, 15] for v in range(70, 100)], [FB]); c = changed(t)
        good = f2 < f1 and not c; ok &= good; out.append(f"MPK knob 2 following ({f1}); Push encoder 2 turns it down to {f2}; MPK knob carries on up: changes {c} hints {sorted({h for r in t for h in r[4]})} {'ok' if good else 'BAD (fight/jump)'}")
        # both at once, interleaved
        sleep(a); mouse_set(a, FB, 50); steps = []
        t0 = val(a, FB)
        res = a.js("""async ()=>{const q=()=>+document.querySelector('#daybreakFeedback').value,out=[];for(let v=40;v<100;v++){window.__T.send('Akai MPK49 Port 1',[0xB0,23,v]);out.push(q());window.__T.send('Ableton Push 2 Live Port',[0xB0,72,127]);out.push(q());await new Promise(r=>setTimeout(r,15));}return out}""")
        jumps = [abs(res[i] - res[i - 1]) for i in range(1, len(res))]; good = max(jumps) <= 4; ok &= good; out.append(f"both turned together (MPK up, Push down): largest single screen step {max(jumps)} of 100, final {res[-1]} {'ok' if good else 'BAD'}")
        rec("K8 two controllers on one control", ok, " | ".join(out)); a.close()
    # ---- K9 wobble on knob 4 while knob 2 is turned; and while Learn waits
    if want("K9"):
        a = app(br, srv.url); out = []; ok = True
        sleep(a); mouse_set(a, FB, 30); ch0 = val(a, CH)
        w = wobble(31, 76, 83, 4, cc=25, gmin=20, gmax=50); sw = [[23, v, 20] for v in range(20, 110)]
        mixed = []; 
        for i in range(max(len(w), len(sw))):
            if i < len(sw): mixed.append([23, sw[i][1], 10])
            if i < len(w): mixed.append([25, w[i][1], 10])
        t = tr(a, mixed, [FB, CH]); good = not changed(t, 1) and abs(t[-1][3][0] - 109) <= 1.3; ok &= good
        out.append(f"knob 2 swept 20-109 with knob 4 wobbling: Feedback ends {t[-1][3][0]}, Character changes {changed(t,1)} {'ok' if good else 'BAD'}")
        # Learn: target chosen, only the wobble arrives for 15 s
        a.js("document.getElementById('midiLearnBtn').click()"); a.page.wait_for_timeout(100)
        a.page.locator("#daybreakMix").dispatch_event("pointerdown"); a.page.wait_for_timeout(100)
        toast1 = a.toast()
        t = tr(a, wobble(32, 76, 83, 15), [MIXC, CH]); st = a.js("JSON.parse(localStorage.getItem('shmungControllersV1')||'{}')")
        learned = {k: v.get("learned") for k, v in st.get("devices", {}).items()}
        good = all(not v for v in learned.values()) and not changed(t, 0) and not changed(t, 1); ok &= good
        out.append(f"Learn waiting on Echo level (toast '{toast1}'), 15 s of wobble on knob 4: learned {learned}, changes {changed(t,0)} {changed(t,1)} {'ok' if good else 'BAD: Learn grabbed the wobble'}")
        # now the real move on knob 6 while knob 4 wobbles
        mixed = []
        for i, v in enumerate(range(30, 90)):
            mixed.append([27, v, 8]); mixed.append([25, 76 + (i * 3) % 8, 8])
        t = tr(a, mixed, [MIXC]); st = a.js("JSON.parse(localStorage.getItem('shmungControllersV1')||'{}')"); learned = st["devices"].get("Akai MPK49", {}).get("learned")
        good = list((learned or {}).keys()) == ["c0:27"]; ok &= good; out.append(f"then knob 6 turned while knob 4 wobbles: learned {learned}, toast '{a.toast()}' {'ok' if good else 'BAD'}")
        rec("K9 wobble while another knob moves, and during Learn", ok, " | ".join(out)); 
        # Learn with a pad target and a knob wobbling at the top of its travel (a 127 counts as a button press)
        a.tab("pads"); a.page.wait_for_timeout(150)
        if a.js("document.getElementById('midiLearnBtn').getAttribute('aria-pressed')") != "true": a.js("document.getElementById('midiLearnBtn').click()")
        a.page.locator("#padGrid .pad[data-pad='5']").dispatch_event("pointerdown"); a.page.wait_for_timeout(100)
        tr(a, wobble(34, 121, 127, 6, cc=28), [CH]); st = a.js("JSON.parse(localStorage.getItem('shmungControllersV1')||'{}')"); learned = st["devices"].get("Akai MPK49", {}).get("learned")
        bad = "c0:28" in (learned or {})
        rec("K9b Learn waiting on a pad; an untouched knob wobbling 121-127 at the top of its travel", not bad, f"learned now {learned} {'-> the sleeping knob was learned as a pad button (a 127 from any knob counts as a press)' if bad else ''}")
        a.close()
    # ---- K10 the everyday case: knob and screen agree, the hand rests, then turns again
    if want("K10"):
        a = app(br, srv.url); out = []; ok = True
        for rest in (300, 700, 1000, 1300, 2000, 5000):
            for down in (True, False):
                sleep(a, 1450); mouse_set(a, FB, 30)
                tr(a, [[23, v, 10] for v in range(20, 81)], [FB])          # picked up at 38, followed to 80: knob and screen now agree
                agree = cv(a, FB) if False else a.js("s=>{const e=document.querySelector(s);return Math.round(+e.value/100*1270)/10}", FB)
                a.page.wait_for_timeout(rest)
                vals = list(range(79, 39, -1)) if down else list(range(81, 121))
                t = tr(a, [[23, v, 10] for v in vals] + [[23, None, 300]], [FB]); c = changed(t); hints = sorted({h for r in t for h in r[4]}); final = t[-1][3][0]
                good = abs(final - vals[-1]) <= 1.3; ok &= good
                out.append(f"rest {rest} ms then {'down to 40' if down else 'up to 120'}: screen {agree} -> {final} (knob {vals[-1]}); first change at knob {next((r[2] for r in t if c and r[0] >= c[0][0]), None)}; hint shown {hints} -> {'followed' if good else 'NOT FOLLOWED'}")
        rec("K10 knob and screen in agreement, a rest, then a plain turn (40 values at 10 ms each)", ok, " | ".join(out)); a.close()
    (HERE / ("knobs_result" + ("_" + "_".join(ONLY) if ONLY else "") + ".json")).write_text(json.dumps(RES, indent=1))
    br.close(); srv.stop()
