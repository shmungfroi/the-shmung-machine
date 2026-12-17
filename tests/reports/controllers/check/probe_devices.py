"""Independent probe: Push 2 profile, MPK49 profile, MIDI manager, Learn (checks 4-7). Own inputs through the fake controllers."""
from common import *
import sys, tempfile, time
ONLY = sys.argv[1:]
RES = {}
def rec(name, ok, detail=""):
    RES[name] = {"ok": bool(ok), "detail": str(detail)}; print(("PASS " if ok else "FAIL ") + name + ": " + str(detail)[:1800], flush=True)
def want(n): return not ONLY or any(n.startswith(o) for o in ONLY)
def app(br, url, cfg=None, kit=True, en=True, n=2, vp=(1366, 900)):
    a = R.App(br, url, cfg={"midi": "controllers", **(cfg or {})}, viewport=vp).open()
    a.start_audio(kit=kit)
    a.js("""()=>{window.__played=[];new MutationObserver(ms=>ms.forEach(m=>{if(m.target.classList&&m.target.classList.contains('pad')&&m.target.classList.contains('playing')&&!(m.oldValue||'').includes('playing'))window.__played.push(+m.target.dataset.pad)})).observe(document.getElementById('padGrid'),{subtree:true,attributes:true,attributeFilter:['class'],attributeOldValue:true});
      window.__act=[];new MutationObserver(ms=>ms.forEach(m=>{if(m.target.classList&&m.target.classList.contains('midi-activity')&&m.target.classList.contains('is-on'))window.__act.push(m.target.closest('.midi-device').dataset.device)})).observe(document.getElementById('midiManager'),{subtree:true,attributes:true,attributeFilter:['class']});}""")
    if en: enable(a, n)
    return a
def played(a, wait=120): a.page.wait_for_timeout(wait); return a.js("window.__played.splice(0)")
def starts(a): return a.js("window.__T.starts.length")
def sent(a): return a.js("window.__T.sent")
def store(a): return a.js("JSON.parse(localStorage.getItem('shmungControllersV1')||'{}')")
def hit(a, port, note, vel=100, ch=0, hold=60): send(a, port, [0x90 | ch, note, vel]); a.page.wait_for_timeout(hold); send(a, port, [0x80 | ch, note, 0])
def target(a, t): a.js("t=>{const s=document.getElementById('performanceTarget')||document.getElementById('midiTarget');s.value=t;s.dispatchEvent(new Event('change',{bubbles:true}));}", t)
def cv(a, sel): return a.js("s=>{const e=document.querySelector(s);const mn=+e.min||0,mx=+e.max||100;return Math.round((+e.value-mn)/(mx-mn)*1270)/10}", sel)
def strip(ch, part=".mix-level"): return f".mixer-strip[data-mixer-channel='{ch}'] {part}"
def lights(s):
    out = {}
    for name, b, _ in s:
        if name == PUSH and len(b) == 3: out[("n" if b[0] & 0xF0 == 0x90 else "c") + str(b[1])] = b[2]
    return out
def sweep(a, port, cc, frm, to, gap=10):
    a.js("""async ([p,cc,f,t,gap])=>{const s=f<=t?1:-1;for(let v=f;s>0?v<=t:v>=t;v+=s){window.__T.send(p,[0xB0,cc,v]);await new Promise(r=>setTimeout(r,gap));}}""", [port, cc, frm, to, gap])

with sync_playwright() as p:
    br = browser(p); srv = R.Server(ROOT); msrv = R.Server(MAIN_DIR)
    # ================= PUSH 2 =================
    if want("P1"):
        a = app(br, srv.url); out = []; ok = True
        tsel = a.js("(()=>{const s=[...document.querySelectorAll('select')].find(s=>[...s.options].some(o=>o.value==='synth')&&[...s.options].some(o=>o.value==='pads'));return s&&s.id})()")
        for tgt in ("pads", "sample", "synth"):
            a.js("([id,t])=>{const s=document.getElementById(id);s.value=t;s.dispatchEvent(new Event('change',{bubbles:true}));}", [tsel, tgt]); a.page.wait_for_timeout(100)
            s0, o0 = starts(a), a.js("window.__T.liveOsc()"); a.js("window.__act.length=0"); played(a, 10)
            for n in range(0, 13):
                send(a, PUSH, [0x90, n, 127]); send(a, PUSH, [0x90, n, 1]); a.page.wait_for_timeout(15); send(a, PUSH, [0x80, n, 0]); send(a, PUSH, [0x90, n, 0])
            a.page.wait_for_timeout(250)
            s1, o1, act, pl = starts(a), a.js("window.__T.liveOsc()"), a.js("window.__act.slice()"), played(a)
            good = s1 == s0 and o1 == o0 and not act and not pl; ok &= good
            out.append(f"target {tgt}: sounds started {s1 - s0}, synth voices {o1 - o0}, activity light {act}, pads lit {pl} {'ok' if good else 'BAD'}")
        # Learn cannot take a touch note
        a.tab("pads"); a.js("document.getElementById('midiLearnBtn').click()"); a.page.locator("#padGrid .pad[data-pad='2']").dispatch_event("pointerdown"); a.page.wait_for_timeout(80)
        for n in range(0, 13): send(a, PUSH, [0x90, n, 127]); send(a, PUSH, [0x80, n, 0])
        for _ in range(50): send(a, PUSH, [0xFE]); send(a, PUSH, [0xF8]); send(a, MPK, [0xF8]); send(a, MPK, [0xFA]); send(a, MPK, [0xFC])
        st = store(a); good = not any(d.get("learned") for d in st.get("devices", {}).values()); ok &= good
        out.append(f"Learn waiting on pad 03: 13 touch notes, 50 active-sensing, clock, start, stop: learned {[d.get('learned') for d in st.get('devices',{}).values()]} {'ok' if good else 'BAD'}")
        send(a, PUSH, [0x90, 99, 100]); send(a, PUSH, [0x80, 99, 0]); st = store(a); out.append(f"then the top-right Push pad (note 99, a dark one) pressed: learned {st['devices'].get('Ableton Push 2',{}).get('learned')}")
        rec("P1 Push touch notes 0-12 never sound, light or get learned", ok, " | ".join(out) + f" | console errors {a.errors}"); a.close()
    if want("P2"):
        a = app(br, srv.url); a.tab("pads"); a.page.wait_for_timeout(200); out = []; ok = True
        rects = a.js("[...document.querySelectorAll('#padGrid .pad')].map(e=>{const r=e.getBoundingClientRect();return [+e.dataset.pad,Math.round(r.left),Math.round(r.top)]})")
        xs = sorted({r[1] for r in rects}); ys = sorted({r[2] for r in rects}); bad = []
        check_grid = len(xs) == 4 and len(ys) == 4
        for pad, x, y in rects:
            col = xs.index(x); row_from_bottom = 3 - ys.index(y); note = 36 + 8 * row_from_bottom + col
            s0 = starts(a); hit(a, PUSH, note, 90, hold=40); got = played(a, 140); s1 = starts(a)
            if got != [pad] or s1 - s0 != 1: bad.append((note, pad, got, s1 - s0))
        ok &= check_grid and not bad; out.append(f"on-screen grid {len(xs)}x{len(ys)}; 16 Push pads pressed by position: wrong {bad}")
        # the other 48, in each MIDI target, with note-on velocities 1 and 127, poly pressure too
        tsel = a.js("(()=>{const s=[...document.querySelectorAll('select')].find(s=>[...s.options].some(o=>o.value==='synth')&&[...s.options].some(o=>o.value==='pads'));return s&&s.id})()")
        four = {36 + 8 * r + c for r in range(4) for c in range(4)}; others = [n for n in range(36, 100) if n not in four] + list(range(13, 36)) + list(range(100, 128))
        for tgt in ("pads", "sample", "synth"):
            a.js("([id,t])=>{const s=document.getElementById(id);s.value=t;s.dispatchEvent(new Event('change',{bubbles:true}));}", [tsel, tgt]); a.page.wait_for_timeout(80)
            s0, o0 = starts(a), a.js("window.__T.liveOsc()"); played(a, 10)
            for n in others:
                send(a, PUSH, [0x90, n, 127]); send(a, PUSH, [0xA0, n, 90]); send(a, PUSH, [0x80, n, 0])
            a.page.wait_for_timeout(300); s1, o1, pl = starts(a), a.js("window.__T.liveOsc()"), played(a)
            good = s1 == s0 and o1 == o0 and not pl; ok &= good; out.append(f"target {tgt}: the other 48 grid notes plus every note 13-35 and 100-127: sounds {s1-s0}, synth voices {o1-o0}, pads lit {pl} {'ok' if good else 'BAD'}")
        L = [(b[1], b[2]) for nme, b, _ in sent(a) if nme == PUSH and b[0] == 0x90]
        litbad = sorted({n for n, v in L if n not in four and v != 0}); ok &= not litbad; out.append(f"notes outside the 4x4 ever sent a colour: {litbad}")
        rec("P2 Push 4x4 in screen position; the other 48 silent and dark", ok, " | ".join(out) + f" | errors {a.errors}"); a.close()
    if want("P3"):
        out = []; ok = True
        # before MIDI is enabled: play, sequence, change Look; nothing may be sent anywhere
        a = app(br, srv.url, cfg={"extraMidi": True}, en=False); a.tab("sequencer")
        for s_ in (0, 4, 8, 12): a.click_step(0, s_)
        a.play(); a.page.wait_for_timeout(1500); a.stop(); a.tab("pads"); a.page.click("#padGrid .pad[data-pad='3']"); a.page.wait_for_timeout(300)
        s = sent(a); listening = a.js("window.__T.listening()"); good = not s and not listening; ok &= good; out.append(f"MIDI never enabled, pattern played and pads pressed: messages sent {len(s)}, inputs listened to {listening} {'ok' if good else 'BAD'}")
        enable(a, 3); a.page.wait_for_timeout(400); s = sent(a); ports = sorted({x[0] for x in s}); L = lights(s)
        good = ports == [PUSH] and all(len(x[1]) == 3 and x[1][0] in (0x90, 0xB0) for x in s); ok &= good
        out.append(f"on Enable MIDI: {len(s)} messages, ports {ports}, all 3-byte note-on/controller on channel 1: {good}; colours used {sorted(set(L.values()))}")
        # unprofiled 'Other Synth' and the MPK: hit things, run the pattern; still nothing to them
        hit(a, "Other Synth", 60); hit(a, MPK, 60); sweep(a, MPK, 23, 10, 60); a.play(); a.page.wait_for_timeout(1200); a.stop(); a.page.wait_for_timeout(200)
        s = sent(a); ports = sorted({x[0] for x in s}); good = ports == [PUSH]; ok &= good; out.append(f"after playing the MPK49, another synth and the pattern: ports written to {ports} {'ok' if good else 'BAD'}")
        flashes = [x for x in s if x[0] == PUSH and x[1][0] == 0x90 and x[1][2] == 122]; out.append(f"white flashes seen {len(flashes)}")
        # Off switch for the Push
        def all_off(s_from):
            L = lights(s_from); return all(v == 0 for v in L.values()) and len([k for k in L if k.startswith('n')]) >= 16, sorted((k, v) for k, v in L.items() if v)
        n0 = len(sent(a)); a.js("document.querySelector(`.midi-device[data-device='Ableton Push 2'] .midi-device-on`).click()"); a.page.wait_for_timeout(300)
        s = sent(a); good, left = all_off(s); ok &= good; out.append(f"Push switched Off: {len(s)-n0} messages, every light off: {good} {left[:4]}")
        n0 = len(s); a.page.click("#padGrid .pad[data-pad='1']", force=True) if False else a.js("document.querySelector(\"#padGrid .pad[data-pad='1']\").dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))"); a.page.wait_for_timeout(400)
        good = len(sent(a)) == n0; ok &= good; out.append(f"while Off, a pad pressed on screen: messages sent {len(sent(a))-n0} {'ok' if good else 'BAD'}")
        a.js("document.querySelector(`.midi-device[data-device='Ableton Push 2'] .midi-device-on`).click()"); a.page.wait_for_timeout(400)
        L = lights(sent(a)); good = sum(1 for k, v in L.items() if k.startswith('n') and v) == 16; ok &= good; out.append(f"switched On again: 16 pads lit again: {good}")
        # hidden tab
        n0 = len(sent(a)); a.js("()=>{Object.defineProperty(document,'hidden',{configurable:true,get:()=>true});Object.defineProperty(document,'visibilityState',{configurable:true,get:()=>'hidden'});document.dispatchEvent(new Event('visibilitychange'));}"); a.page.wait_for_timeout(300)
        good, left = all_off(sent(a)); ok &= good; out.append(f"tab hidden: every light off: {good} {left[:4]}")
        n1 = len(sent(a)); a.play(); a.page.wait_for_timeout(1200); a.stop(); a.page.wait_for_timeout(200); good = len(sent(a)) == n1; ok &= good; out.append(f"pattern playing while hidden: messages sent {len(sent(a))-n1} {'ok' if good else 'BAD'}")
        a.js("()=>{Object.defineProperty(document,'hidden',{configurable:true,get:()=>false});Object.defineProperty(document,'visibilityState',{configurable:true,get:()=>'visible'});document.dispatchEvent(new Event('visibilitychange'));}"); a.page.wait_for_timeout(300)
        L = lights(sent(a)); good = sum(1 for k, v in L.items() if k.startswith('n') and v) == 16; ok &= good; out.append(f"tab shown again: 16 pads lit: {good}")
        # unplug the Push with lights on, then replug
        n0 = len(sent(a)); a.js("window.__T.unplug('Ableton Push 2')"); a.page.wait_for_timeout(400); a.play(); a.page.wait_for_timeout(600); a.stop()
        s = sent(a)[n0:]; good = not [x for x in s if x[0] != PUSH]; ok &= good; out.append(f"Push unplugged, pattern played: messages to other ports {len([x for x in s if x[0]!=PUSH])}, to the (gone) Push {len([x for x in s if x[0]==PUSH])}; list {a.js('[...document.querySelectorAll(`#midiDeviceList .midi-device`)].map(d=>d.dataset.device)')}")
        n0 = len(sent(a)); a.js("window.__T.plug('Ableton Push 2')"); a.page.wait_for_timeout(500); s = sent(a)[n0:]; L = lights(s)
        good = sum(1 for k, v in L.items() if k.startswith('n') and v) == 16 and len(s) >= 16; ok &= good; out.append(f"replugged: {len(s)} messages, 16 pads lit from scratch: {good}")
        # Turn MIDI off
        n0 = len(sent(a)); a.js("document.getElementById('midiOffBtn').click()"); a.page.wait_for_timeout(300); good, left = all_off(sent(a)[n0:]); ok &= good
        out.append(f"Turn MIDI off: every light off: {good}; listening {a.js('window.__T.listening()')}; manager hidden {a.js('document.getElementById(`midiManager`).hidden')}; markers {a.js('document.querySelectorAll(`.ctl-eight-mark`).length')}; button '{a.js('document.getElementById(`midiBtn`).textContent')}'")
        n1 = len(sent(a)); a.play(); a.page.wait_for_timeout(800); a.stop(); good = len(sent(a)) == n1 and not a.js("window.__T.listening()"); ok &= good; out.append(f"after MIDI off, pattern played: sent {len(sent(a))-n1} {'ok' if good else 'BAD'}")
        # page close: a real navigation away, messages relayed to Python as they are sent
        enable(a, 3); a.page.wait_for_timeout(300); got = []
        a.page.expose_function("pySent", lambda s_: got.append(json.loads(s_)))
        a.js("()=>{const s=window.__T.sent,p0=s.push.bind(s);s.push=x=>{try{window.pySent(JSON.stringify(x))}catch(_){ }return p0(x)}}")
        a.page.goto("about:blank"); a.page.wait_for_timeout(500)
        L = lights(got); good = len(got) >= 16 and all(v == 0 for v in L.values()) and {x[0] for x in got} == {PUSH}; ok &= good
        out.append(f"page left (real navigation): {len(got)} messages on the way out, all lights off: {good}, ports {sorted({x[0] for x in got})}")
        rec("P3 lights: only the Push Live Port, never before Enable, all off on Off / hidden / unplug / MIDI off / page close", ok, " | ".join(out)); a.close()
    if want("P4"):
        a = app(br, srv.url); a.set_tempo(180); a.tab("sequencer"); out = []
        a.js("()=>{for(let p=0;p<16;p++)for(let s=0;s<16;s++){const b=document.querySelector(`.seq-step[data-pad='${p}'][data-step='${s}']`);if(b)b.click();}}"); a.page.wait_for_timeout(300)
        n0 = len(sent(a)); a.play(); a.page.wait_for_timeout(10000); a.stop(); a.page.wait_for_timeout(300)
        s = [x for x in sent(a)[n0:]]; ts = sorted(x[2] for x in s); dur = (ts[-1] - ts[0]) / 1000 if ts else 0
        worst1 = max((sum(1 for t in ts if t0 <= t < t0 + 1000) for t0 in ts), default=0)
        bursts = {}; 
        for t in ts: bursts[round(t / 5)] = bursts.get(round(t / 5), 0) + 1
        gaps = [ts[i] - ts[i - 1] for i in range(1, len(ts)) if ts[i] - ts[i - 1] > 2]
        ports = sorted({x[0] for x in s})
        detail = f"16 pads on all 16 steps at 180 BPM for 10 s (12 steps a second, 192 pad hits a second): {len(s)} messages in {dur:.1f} s = {len(s)/max(dur,.1):.0f} a second on average; worst single second {worst1}; biggest burst inside 5 ms {max(bursts.values()) if bursts else 0}; shortest gap between bursts {min(gaps) if gaps else 0:.0f} ms; ports {ports}; bytes a second at worst {worst1*3}"
        lt = a.js("window.__T.longtasks.filter(l=>l[1]>50).length")
        rec("P4 no message flood at 180 BPM", worst1 * 3 < 3125 * 4 and ports == [PUSH], detail + f"; long tasks over 50 ms during the run {lt}; errors {a.errors}"); a.close()
    if want("P5"):
        a = app(br, srv.url); out = []; ok = True; a.tab("daybreak"); a.page.wait_for_timeout(150)
        ids = ["#daybreakSubdivision", "#daybreakFeedback", "#daybreakMix", "#daybreakCharacter", "#daybreakHPF", "#daybreakLPF", "#daybreakSpread", "#daybreakReturnLevel"]
        for i, sel in enumerate(ids):
            v0 = val(a, sel); 
            for _ in range(6): send(a, PUSH, [0xB0, 71 + i, 1])
            v1 = val(a, sel)
            for _ in range(12): send(a, PUSH, [0xB0, 71 + i, 127])
            v2 = val(a, sel)
            good = v1 > v0 and v2 < v1; ok &= good; out.append(f"enc {i+1} {sel[9:]}: {v0} -> right x6 {v1} -> left x12 {v2}{'' if good else ' BAD'}")
        # fast turns and the limits
        for sel, cc in (("#daybreakFeedback", 72),):
            for _ in range(10): send(a, PUSH, [0xB0, cc, 63])
            top = val(a, sel)
            for _ in range(10): send(a, PUSH, [0xB0, cc, 65])
            bot = val(a, sel); send(a, PUSH, [0xB0, cc, 64]); b64 = val(a, sel); send(a, PUSH, [0xB0, cc, 0]); b0 = val(a, sel)
            good = top == 100 and bot == 0; ok &= good; out.append(f"fast: +63 x10 -> {top} (max 100), -63 x10 -> {bot} (min 0); value 64 (-64) -> {b64}; value 0 -> {b0} {'ok' if good else 'BAD'}")
        t0 = int(a.js("document.getElementById('tempoInput').value"))
        for _ in range(5): send(a, PUSH, [0xB0, 14, 1])
        a.page.wait_for_timeout(400); t1 = int(a.js("document.getElementById('tempoInput').value"))
        for _ in range(8): send(a, PUSH, [0xB0, 14, 127])
        a.page.wait_for_timeout(400); t2 = int(a.js("document.getElementById('tempoInput').value"))
        for _ in range(30): send(a, PUSH, [0xB0, 14, 20])
        a.page.wait_for_timeout(400); thi = int(a.js("document.getElementById('tempoInput').value"))
        for _ in range(30): send(a, PUSH, [0xB0, 14, 108])
        a.page.wait_for_timeout(400); tlo = int(a.js("document.getElementById('tempoInput').value"))
        good = t1 == t0 + 5 and t2 == t1 - 8 and thi == 220 and tlo == 40; ok &= good; out.append(f"tempo {t0} -> +5 clicks {t1} -> -8 clicks {t2}; far right {thi} (limit 220), far left {tlo} (limit 40) {'ok' if good else 'BAD'}")
        saved_tempo = a.js("document.getElementById('tempoInput').value"); 
        a.tab("mixer"); a.page.wait_for_timeout(200); m = strip("master"); rng = a.js("s=>{const e=document.querySelector(s);return [+e.min,+e.max,+e.step||1]}", m); v0 = val(a, m)
        send(a, PUSH, [0xB0, 79, 1]); v1 = val(a, m); send(a, PUSH, [0xB0, 79, 127]); send(a, PUSH, [0xB0, 79, 127]); v2 = val(a, m)
        for _ in range(40): send(a, PUSH, [0xB0, 79, 30])
        vh = val(a, m)
        for _ in range(40): send(a, PUSH, [0xB0, 79, 100])
        vl = val(a, m)
        good = v1 > v0 and v2 < v1 and vh == rng[1] and vl == rng[0]; ok &= good; out.append(f"master {v0} -> right {v1} -> left x2 {v2}; far right {vh} (max {rng[1]}), far left {vl} (min {rng[0]}); one click = {v1-v0} dB {'ok' if good else 'BAD'}")
        for _ in range(60): send(a, PUSH, [0xB0, 79, 2])
        a.tab("sequencer"); sw0 = val(a, "#swingRange"); 
        for _ in range(10): send(a, PUSH, [0xB0, 15, 2])
        sw1 = val(a, "#swingRange"); good = sw1 > sw0; ok &= good; out.append(f"swing encoder: {sw0} -> {sw1} (label {a.js('document.getElementById(`swingValue`).textContent')}) {'ok' if good else 'BAD'}")
        # Mixer page: the eight encoders = eight strips
        a.tab("mixer"); a.page.wait_for_timeout(200); eight = ["drumBus", "sampler", "synth", "live", "daybreakReturn", "filterReturn", "autoFilterReturn", "master"]; mv = []
        for i, ch in enumerate(eight):
            v0 = val(a, strip(ch)); send(a, PUSH, [0xB0, 71 + i, 127]); send(a, PUSH, [0xB0, 71 + i, 127]); mv.append(val(a, strip(ch)) < v0)
        ok &= all(mv); out.append(f"Mixer page, encoders 1-8 move {eight}: {mv}")
        order = a.js("[...document.querySelectorAll('.mixer-strip[data-mixer-channel]')].map(s=>s.dataset.mixerChannel).filter(c=>!c.startsWith('pad-'))"); out.append(f"mixer strips in screen order (non-pad): {order}")
        # buttons
        b = []
        send(a, PUSH, [0xB0, 85, 127]); a.page.wait_for_timeout(500); b.append(("Play press", a.running())); send(a, PUSH, [0xB0, 85, 0]); a.page.wait_for_timeout(150); b.append(("release", a.running()))
        L = lights(sent(a)); b.append(("play light", L.get("c85")))
        send(a, PUSH, [0xB0, 85, 127]); a.page.wait_for_timeout(400); b.append(("Play again", a.running())); send(a, PUSH, [0xB0, 85, 0]); a.page.wait_for_timeout(200); b.append(("play light", lights(sent(a)).get("c85")))
        r0 = a.js("document.getElementById('seqRecordBtn').getAttribute('aria-pressed')"); send(a, PUSH, [0xB0, 86, 127]); send(a, PUSH, [0xB0, 86, 0]); a.page.wait_for_timeout(250); r1 = a.js("document.getElementById('seqRecordBtn').getAttribute('aria-pressed')"); b.append(("record", r0, r1, lights(sent(a)).get("c86")))
        send(a, PUSH, [0xB0, 86, 127]); send(a, PUSH, [0xB0, 86, 0]); a.page.wait_for_timeout(250); b.append(("record again", a.js("document.getElementById('seqRecordBtn').getAttribute('aria-pressed')"), lights(sent(a)).get("c86")))
        m0 = a.js("document.getElementById('metronomeBtn').getAttribute('aria-pressed')"); send(a, PUSH, [0xB0, 9, 127]); send(a, PUSH, [0xB0, 9, 0]); a.page.wait_for_timeout(250); m1 = a.js("document.getElementById('metronomeBtn').getAttribute('aria-pressed')"); b.append(("metronome", m0, m1, lights(sent(a)).get("c9")))
        send(a, PUSH, [0xB0, 9, 127]); send(a, PUSH, [0xB0, 9, 0]); a.page.wait_for_timeout(250); b.append(("metronome again", a.js("document.getElementById('metronomeBtn').getAttribute('aria-pressed')"), lights(sent(a)).get("c9")))
        t_before = a.js("document.getElementById('tempoInput').value"); 
        for _ in range(4): send(a, PUSH, [0xB0, 3, 127]); send(a, PUSH, [0xB0, 3, 0]); a.page.wait_for_timeout(120)
        send(a, PUSH, [0xB0, 59, 127]); send(a, PUSH, [0xB0, 59, 0]); b.append(("tap tempo x4 + User: tempo", t_before, a.js("document.getElementById('tempoInput').value"), "running", a.running()))
        # pitch bend from the touch strip
        send(a, PUSH, [0xE0, 0, 96]); pb = a.js("typeof state!=='undefined'?state.pitchBend:null") if False else None
        out.append("buttons " + str(b))
        rec("P5 Push encoders (both ways, fast, limits), tempo, master, swing, Play/Record/Metronome", ok, " | ".join(out) + f" | errors {a.errors}"); a.close()
    # ================= MPK49 =================
    if want("M1"):
        a = app(br, srv.url); out = []; ok = True; a.tab("pads")
        tsel = a.js("(()=>{const s=[...document.querySelectorAll('select')].find(s=>[...s.options].some(o=>o.value==='synth')&&[...s.options].some(o=>o.value==='pads'));return s&&s.id})()"); out.append(f"MIDI target select #{tsel}")
        # same notes on main through its one fake keyboard: the yardstick for "today's behaviour"
        m = R.App(br, msrv.url, viewport=(1366, 900)).open(); m.start_audio(); m.js("document.getElementById('midiBtn').click()"); m.page.wait_for_timeout(300)
        m.js("""()=>{window.__played=[];new MutationObserver(ms=>ms.forEach(x=>{if(x.target.classList&&x.target.classList.contains('pad')&&x.target.classList.contains('playing')&&!(x.oldValue||'').includes('playing'))window.__played.push(+x.target.dataset.pad)})).observe(document.getElementById('padGrid'),{subtree:true,attributes:true,attributeFilter:['class'],attributeOldValue:true})}""")
        notes = [(1, 60), (1, 62), (1, 64), (1, 65), (1, 71), (1, 74), (1, 76), (1, 77), (2, 78), (0, 36), (0, 48), (0, 84)]
        for tgt in ("pads", "sample", "synth"):
            rows = []
            for app_, is_main in ((a, False), (m, True)):
                app_.js("([id,t])=>{const s=document.getElementById(id);s.value=t;s.dispatchEvent(new Event('change',{bubbles:true}));}", [tsel, tgt]); app_.page.wait_for_timeout(80)
                got = []
                for ch, n in notes:
                    s0, o0 = app_.js("window.__T.starts.length"), app_.js("window.__T.liveOsc?window.__T.liveOsc():0")
                    if is_main: app_.js("b=>window.__T.midi(b)", [0x90 | ch, n, 100])
                    else: send(app_, MPK, [0x90 | ch, n, 100])
                    app_.page.wait_for_timeout(70); o1 = app_.js("window.__T.liveOsc?window.__T.liveOsc():0")
                    if is_main: app_.js("b=>window.__T.midi(b)", [0x80 | ch, n, 0])
                    else: send(app_, MPK, [0xD0 | ch, 55]); send(app_, MPK, [0x80 | ch, n, 0])
                    app_.page.wait_for_timeout(50); pl = app_.js("window.__played.splice(0)")
                    got.append((pl, app_.js("window.__T.starts.length") - s0, (o1 - o0) if not is_main else None))
                rows.append(got)
            same = [x[:2] for x in rows[0]] == [x[:2] for x in rows[1]]; ok &= same
            out.append(f"target {tgt}: pads lit / sounds started for 12 notes (8 pad notes ch 2, one ch 3, three keys ch 1) same as main: {same}; here {[(x[0], x[1], x[2]) for x in rows[0]][:12]}")
        m.close()
        rec("M1 MPK49 keys and pad notes (empty pad table) play exactly as on main", ok, " | ".join(out) + f" | errors {a.errors}"); a.close()
    if want("M2"):
        a = app(br, srv.url); out = []; ok = True; a.tab("mixer"); a.page.wait_for_timeout(200)
        seven = {13: "drumBus", 14: "sampler", 15: "synth", 16: "live", 17: "daybreakReturn", 18: "filterReturn", 19: "master"}
        allstrips = a.js("[...document.querySelectorAll('.mixer-strip[data-mixer-channel]')].map(s=>s.dataset.mixerChannel)")
        def levels(): return a.js("Object.fromEntries([...document.querySelectorAll('.mixer-strip[data-mixer-channel]')].map(s=>[s.dataset.mixerChannel,[+s.querySelector('.mix-level').value,s.querySelector('.mute').getAttribute('aria-pressed')||String(s.querySelector('.mute').classList.contains('active'))]]))")
        for cc in range(12, 20):
            a.page.wait_for_timeout(50); before = levels(); sweep(a, MPK, cc, 127, 0, gap=4); a.page.wait_for_timeout(60); after = levels()
            moved = sorted(k for k in after if after[k][0] != before[k][0]); expect = [seven[cc]] if cc in seven else []
            good = moved == expect and (not expect or after[expect[0]][0] == a.js("s=>+document.querySelector(s).min", strip(expect[0]))); ok &= good
            out.append(f"fader cc {cc} 127->0: moved {moved} (expected {expect}) {'ok' if good else 'BAD'}")
        for cc in range(32, 40):
            before = levels(); send(a, MPK, [0xB0, cc, 127]); a.page.wait_for_timeout(60); mid = levels(); send(a, MPK, [0xB0, cc, 127]); a.page.wait_for_timeout(160); after = levels()
            t1 = sorted(k for k in mid if mid[k][1] != before[k][1]); t2 = sorted(k for k in after if after[k][1] != before[k][1]); expect = [seven[cc - 20]] if cc - 20 in seven else []
            good = t1 == expect; ok &= good; out.append(f"button cc {cc}: one press toggles {t1} (expected {expect}); a second press 60 ms later leaves toggled {t2} {'ok' if good else 'BAD'}")
            if t2: send(a, MPK, [0xB0, cc, 127]); a.page.wait_for_timeout(160)
        # two presses 60 ms apart: is the second one lost? (a quick double press)
        before = levels(); send(a, MPK, [0xB0, 33, 127]); a.page.wait_for_timeout(200); send(a, MPK, [0xB0, 33, 127]); a.page.wait_for_timeout(100); after = levels(); out.append(f"button 33 twice 200 ms apart: back to start {after['drumBus'][1]==before['drumBus'][1]}")
        first_ret = next((c for c in allstrips if c.endswith("Return") and c != "daybreakReturn"), None); out.append(f"first effect return in mixer order on screen: {first_ret}")
        ok &= first_ret == "filterReturn"
        # transport
        tr_ = []
        send(a, MPK, [0xB0, 118, 127]); a.page.wait_for_timeout(500); tr_.append(("118 play", a.running())); send(a, MPK, [0xB0, 118, 127]); a.page.wait_for_timeout(300); tr_.append(("118 again (stays playing)", a.running()))
        a.page.wait_for_timeout(700); st0 = a.js("state?.sequence?.currentPlayStep ?? null") if False else None
        pos0 = a.js("(document.querySelector('.seq-step.playhead,.seq-step.current,.seq-col-playing')||{}).dataset?.step ?? null")
        send(a, MPK, [0xB0, 115, 127]); a.page.wait_for_timeout(120); tr_.append(("115 rewind while playing: still running", a.running()))
        send(a, MPK, [0xB0, 116, 127]); a.page.wait_for_timeout(120); tr_.append(("116 nothing: running", a.running()))
        r0 = a.js("document.getElementById('seqRecordBtn').getAttribute('aria-pressed')"); send(a, MPK, [0xB0, 119, 127]); a.page.wait_for_timeout(200); tr_.append(("119 record", r0, a.js("document.getElementById('seqRecordBtn').getAttribute('aria-pressed')")))
        send(a, MPK, [0xB0, 119, 127]); a.page.wait_for_timeout(200)
        send(a, MPK, [0xB0, 117, 127]); a.page.wait_for_timeout(400); tr_.append(("117 stop", a.running())); send(a, MPK, [0xB0, 115, 127]); a.page.wait_for_timeout(100); tr_.append(("115 while stopped: running", a.running()))
        ok &= tr_[0][1] is True and tr_[1][1] is True and tr_[2][1] is True and tr_[5][1] is False
        out.append("transport " + str(tr_))
        rec("M2 MPK49 faders 13-19, buttons 33-39 (12 and 32 unassigned), transport 115-119", ok, " | ".join(out) + f" | errors {a.errors}"); a.close()
    if want("M3"):
        a = app(br, srv.url); out = []; ok = True; a.tab("pads")
        # clock flood: cost of 200,000 clock bytes, and of the same number of calls to a do-nothing handler
        r = a.js("""()=>{const i=(function(){let x=null;const acc=navigator.requestMIDIAccess; return null})();const t0=performance.now();for(let k=0;k<200000;k++)window.__T.send('Akai MPK49 Port 1',[0xF8]);const t1=performance.now();for(let k=0;k<200000;k++)window.__T.send('Akai MPK49 Port 9',[0xF8]);const t2=performance.now();return [t1-t0,t2-t1]}""")
        a.js("window.__act.length=0"); a.js("for(let k=0;k<2000;k++){window.__T.send('Akai MPK49 Port 1',[0xF8]);window.__T.send('Akai MPK49 Port 1',[0xFE]);window.__T.send('Akai MPK49 Port 1',[0xFA]);window.__T.send('Akai MPK49 Port 1',[0xFC]);window.__T.send('Akai MPK49 Port 1',[0xF2,1,2]);}"); a.page.wait_for_timeout(200)
        act = a.js("window.__act.slice()"); good = r[0] < 400 and not act; ok &= good
        out.append(f"200,000 clock messages took {r[0]:.0f} ms in the app ({r[0]/200:.2f} microseconds each... {r[0]*5:.1f} ns x1000) against {r[1]:.0f} ms for the fake port alone; activity light during clock/sensing/start/stop/song-position: {act} {'ok' if good else 'BAD'}")
        # clock at 100x real rate while a pattern plays: step timing unchanged?
        a.tab("sequencer"); 
        for s_ in range(0, 16, 2): a.click_step(0, s_)
        a.set_tempo(140)
        def late():
            a.js("window.__T.starts.length=0"); a.play(); a.page.wait_for_timeout(4000); a.stop(); st = a.js("window.__T.starts"); return len(st), round(min((s[0] - s[1]) for s in st) * 1000, 1) if st else None
        base = late(); iv = a.js("window.__fl=setInterval(()=>{for(let k=0;k<50;k++)window.__T.send('Akai MPK49 Port 1',[0xF8])},10)"); fl = late(); a.js("clearInterval(window.__fl)")
        out.append(f"pattern 4 s at 140 BPM: hits/min lead time {base} without clock, {fl} with 5,000 clock messages a second (real MPK49: 56 a second at 140 BPM)")
        ok &= fl[0] >= base[0] - 1 and (fl[1] is None or fl[1] > 0)
        # Full level: measure the loudest sample of one soft pad hit
        def peak(vel, ch=1, note=36):
            a.js("window.__T.tapStart()"); a.page.wait_for_timeout(150); send(a, MPK, [0x90 | ch, note, vel]); a.page.wait_for_timeout(500); send(a, MPK, [0x80 | ch, note, 0]); a.page.wait_for_timeout(100); a.js("window.__T.tapStop()")
            return a.js("(()=>{let m=0;for(const c of [window.__T.live.L,window.__T.live.R])for(let i=0;i<c.length;i++){const v=Math.abs(c[i]);if(v>m)m=v;}return m})()")
        a.tab("pads"); soft, loud = peak(12), peak(127)
        a.js("document.querySelector(`.midi-device[data-device='Akai MPK49'] .midi-device-full`).click()"); a.page.wait_for_timeout(100); fsoft, floud = peak(12), peak(127)
        st = store(a); good = soft < loud * .5 and abs(fsoft - loud) / loud < .05 and st["devices"]["Akai MPK49"]["full"] is True; ok &= good
        out.append(f"pad hit peak: velocity 12 -> {soft:.3f}, velocity 127 -> {loud:.3f}; with Full level: velocity 12 -> {fsoft:.3f}, 127 -> {floud:.3f}; saved on the device: {st['devices']['Akai MPK49']['full']} {'ok' if good else 'BAD'}")
        # Full level must not change keys (Sampler/Synth velocity)
        rec("M3 clock ignored at no cost; Full level", ok, " | ".join(out) + f" | errors {a.errors}"); a.close()
    (HERE / f"devices_result{'_' + '_'.join(ONLY) if ONLY else ''}.json").write_text(json.dumps(RES, indent=1))
    br.close(); srv.stop(); msrv.stop()
