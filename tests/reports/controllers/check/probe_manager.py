"""Independent probe: MIDI manager, Learn, storage, project file (checks 6, 7) and lights on a real page close."""
from common import *
import sys, tempfile
ONLY = sys.argv[1:]
RES = {}
def rec(name, ok, detail=""):
    RES[name] = {"ok": bool(ok), "detail": str(detail)}; print(("PASS " if ok else "FAIL ") + name + ": " + str(detail)[:2200], flush=True)
def want(n): return not ONLY or any(n.startswith(o) for o in ONLY)
def app(br, url, cfg=None, kit=True, en=True, n=2, midi=True):
    a = R.App(br, url, cfg={**({"midi": "controllers"} if midi else {}), **(cfg or {})}, viewport=(1366, 900)).open()
    a.start_audio(kit=kit)
    if en: enable(a, n)
    return a
def devs(a): return a.js("[...document.querySelectorAll('#midiDeviceList .midi-device')].map(d=>[d.dataset.device,d.querySelector('.midi-device-on').textContent,d.querySelector('.midi-device-channel').value,d.querySelector('.midi-device-full').checked,d.querySelector('.midi-device-profile').textContent,(d.querySelector('.midi-device-folded')||{}).textContent||''])")
def store(a): return a.js("JSON.parse(localStorage.getItem('shmungControllersV1')||'{}')")
def sweep(a, port, cc, frm, to, gap=10):
    a.js("""async ([p,cc,f,t,gap])=>{const s=f<=t?1:-1;for(let v=f;s>0?v<=t:v>=t;v+=s){window.__T.send(p,[0xB0,cc,v]);await new Promise(r=>setTimeout(r,gap));}}""", [port, cc, frm, to, gap])
def learn_on(a):
    if a.js("document.getElementById('midiLearnBtn').getAttribute('aria-pressed')") != "true": a.js("document.getElementById('midiLearnBtn').click()")
def learn_off(a):
    if a.js("document.getElementById('midiLearnBtn').getAttribute('aria-pressed')") == "true": a.js("document.getElementById('midiLearnBtn').click()")
def touch(a, sel): a.page.locator(sel).first.dispatch_event("pointerdown"); a.page.wait_for_timeout(80)
def strip(ch, part=".mix-level"): return f".mixer-strip[data-mixer-channel='{ch}'] {part}"
def osc(a): return a.js("window.__T.liveOsc()") - 3   # the Synth keeps three oscillators running at rest (measured: 3 before any note)
def target(a, t): a.js("t=>{const s=document.getElementById('performanceTarget');s.value=t;s.dispatchEvent(new Event('change',{bubbles:true}));}", t); a.page.wait_for_timeout(80)

with sync_playwright() as p:
    br = browser(p); srv = R.Server(ROOT); msrv = R.Server(MAIN_DIR); tmp = Path(tempfile.mkdtemp())
    if want("G1"):
        a = app(br, srv.url, cfg={"extraMidi": True}, n=3); out = []; ok = True
        d = devs(a); out.append(f"list on Enable: {d}; button '{a.js('document.getElementById(`midiBtn`).textContent')}'; note '{a.js('document.getElementById(`midiManagerNote`).textContent')}'; listening {a.js('window.__T.listening()')}")
        ok &= [x[0] for x in d] == ["Akai MPK49", "Ableton Push 2", "Other Synth"] and sorted(a.js("window.__T.listening()")) == sorted([MPK, PUSH, "Other Synth"])
        # settings, then unplug/replug in every order
        a.js("""()=>{const q=(d,s)=>document.querySelector(`.midi-device[data-device='${d}'] ${s}`);const c=q('Akai MPK49','.midi-device-channel');c.value='1';c.dispatchEvent(new Event('change',{bubbles:true}));q('Akai MPK49','.midi-device-full').click();q('Other Synth','.midi-device-on').click();}"""); a.page.wait_for_timeout(150)
        st0 = store(a); seq = []
        for order in (["Akai MPK49", "Ableton Push 2", "Other Synth"], ["Other Synth", "Ableton Push 2", "Akai MPK49"], ["Ableton Push 2", "Akai MPK49", "Other Synth"]):
            for name in order:
                a.js("n=>window.__T.unplug(n)", name.replace("Akai MPK49", "Akai MPK49").split(" Live")[0]); a.page.wait_for_timeout(120); seq.append(("-" + name, [x[0] for x in devs(a)], a.js("document.getElementById('midiBtn').textContent")))
            note_empty = a.js("document.getElementById('midiManagerNote').textContent")
            for name in reversed(order) if order[0] != "Other Synth" else order:
                a.js("n=>window.__T.plug(n)", name); a.page.wait_for_timeout(120); seq.append(("+" + name, [x[0] for x in devs(a)]))
            d = devs(a); good = sorted(x[0] for x in d) == sorted(order) and {x[0]: x for x in d}["Akai MPK49"][2:4] == ["1", True] and {x[0]: x for x in d}["Other Synth"][1] == "Off"; ok &= good
        out.append(f"three rounds of unplug/replug in different orders: settings kept every time: {ok}; with nothing plugged in: note '{note_empty}'; store unchanged: {store(a) == st0}; trail (first round) {seq[:6]}")
        # never swaps: after replug in reversed order, a Push pad still plays the pad, MPK key the keys
        a.tab("pads"); a.js("window.__T.starts.length=0"); send(a, PUSH, [0x90, 36, 100]); a.page.wait_for_timeout(120); send(a, PUSH, [0x80, 36, 0]); s1 = a.js("window.__T.starts.length")
        target(a, "synth"); send(a, MPK, [0x90, 60, 100]); a.page.wait_for_timeout(100); o1 = osc(a); send(a, MPK, [0x80, 60, 0]); a.page.wait_for_timeout(100)
        send(a, "Other Synth", [0x90, 60, 100]); a.page.wait_for_timeout(100); o2 = osc(a); send(a, "Other Synth", [0x80, 60, 0])
        good = s1 == 1 and o1 > 0 and o2 == 0 and a.js("window.__T.listening()").count("Other Synth") == 0; ok &= good; out.append(f"after the last round: Push pad plays ({s1} sound), MPK key plays the Synth ({o1} voices), the switched-off Other Synth plays nothing ({o2}) and is not listened to {'ok' if good else 'BAD'}")
        # unplug mid-note
        send(a, MPK, [0x90, 64, 100]); send(a, MPK, [0x90, 67, 100]); a.page.wait_for_timeout(150); oh = osc(a); a.js("window.__T.unplug('Akai MPK49')"); a.page.wait_for_timeout(500); ou = osc(a)
        good = oh > 0 and ou == 0; ok &= good; out.append(f"MPK49 unplugged while two Synth notes are held: voices {oh} -> {ou} {'ok' if good else 'BAD: notes stuck on'}")
        a.js("window.__T.plug('Akai MPK49')"); a.page.wait_for_timeout(200)
        # switch a controller Off while a note is held
        a.js("document.querySelector(`.midi-device[data-device='Akai MPK49'] .midi-device-channel`).value='0';document.querySelector(`.midi-device[data-device='Akai MPK49'] .midi-device-channel`).dispatchEvent(new Event('change',{bubbles:true}))")
        send(a, MPK, [0x90, 64, 100]); a.page.wait_for_timeout(150); oh = osc(a); a.js("document.querySelector(`.midi-device[data-device='Akai MPK49'] .midi-device-on`).click()"); a.page.wait_for_timeout(400); ou = osc(a)
        good = oh > 0 and ou == 0; ok &= good; out.append(f"MPK49 switched Off with a note held: voices {oh} -> {ou} {'ok' if good else 'BAD'}")
        a.js("document.querySelector(`.midi-device[data-device='Akai MPK49'] .midi-device-on`).click()"); a.page.wait_for_timeout(200)
        # channel changed while a note is held on the old channel: does its note-off still arrive?
        send(a, MPK, [0x90, 62, 100]); a.page.wait_for_timeout(120); oh = osc(a)
        a.js("(()=>{const c=document.querySelector(`.midi-device[data-device='Akai MPK49'] .midi-device-channel`);c.value='5';c.dispatchEvent(new Event('change',{bubbles:true}))})()"); send(a, MPK, [0x80, 62, 0]); a.page.wait_for_timeout(400); ou = osc(a)
        out.append(f"Channel changed from All to 5 while a channel-1 note is held, then the key released: voices {oh} -> {ou} {'(note stuck until Panic)' if ou else 'ok'}")
        stuck_on_channel = ou > 0
        # Panic
        send(a, PUSH, [0x90, 36, 100]); n0 = len(a.js("window.__T.sent")); a.js("document.getElementById('midiPanicBtn').click()"); a.page.wait_for_timeout(400); op = osc(a); s = a.js("window.__T.sent")[n0:]
        good = op == 0 and {x[0] for x in s} <= {PUSH}; ok &= good; out.append(f"Panic: voices -> {op}; toast '{a.toast()}'; messages sent {len(s)} to {sorted({x[0] for x in s})} {'ok' if good else 'BAD'}")
        # channel filter
        a.js("(()=>{const c=document.querySelector(`.midi-device[data-device='Akai MPK49'] .midi-device-channel`);c.value='2';c.dispatchEvent(new Event('change',{bubbles:true}))})()")
        send(a, MPK, [0x90, 60, 100]); a.page.wait_for_timeout(100); o_c1 = osc(a); send(a, MPK, [0x80, 60, 0]); send(a, MPK, [0x91, 60, 100]); a.page.wait_for_timeout(100); o_c2 = osc(a); send(a, MPK, [0x81, 60, 0]); a.page.wait_for_timeout(200)
        a.tab("daybreak"); fb0 = val(a, "#daybreakFeedback"); sweep(a, MPK, 23, 0, 127, 4); fb1 = val(a, "#daybreakFeedback")
        good = o_c1 == 0 and o_c2 > 0 and fb1 == fb0; ok &= good; out.append(f"MPK49 on channel 2: channel-1 key {o_c1} voices, channel-2 key {o_c2} voices, channel-1 knob sweep moves Feedback {fb0}->{fb1} {'ok' if good else 'BAD'}")
        rec("G1 manager: list, plug/unplug in every order, mid-note, Off, channel, Panic", ok, " | ".join(out) + f" | errors {a.errors}")
        RES["G1 stuck"] = stuck_on_channel; a.close()
    if want("G2"):
        out = []; ok = True
        a = app(br, srv.url, cfg={"noMidi": True}, en=False); a.js("document.getElementById('midiBtn').click()"); a.page.wait_for_timeout(300)
        t = a.toast(); good = "no MIDI" in t and a.js("document.getElementById('midiManager').hidden") and not a.errors and not a.dialogs; ok &= good; out.append(f"browser without MIDI: toast '{t}', manager hidden {a.js('document.getElementById(`midiManager`).hidden')}, button '{a.js('document.getElementById(`midiBtn`).textContent')}', errors {a.errors} {'ok' if good else 'BAD'}")
        a.tab("pads"); n0 = a.js("window.__T.starts.length"); a.page.click("#padGrid .pad[data-pad='2']"); a.page.wait_for_timeout(200); ok &= a.js("window.__T.starts.length") > n0; a.close()
        a = app(br, srv.url, en=False); a.js("()=>{navigator.requestMIDIAccess=()=>Promise.reject(new DOMException('Permission denied','SecurityError'))}"); a.js("document.getElementById('midiBtn').click()"); a.page.wait_for_timeout(300)
        t = a.toast(); good = "not granted" in t and a.js("document.getElementById('midiManager').hidden") and not a.dialogs; ok &= good
        out.append(f"permission refused: toast '{t}', manager hidden {a.js('document.getElementById(`midiManager`).hidden')}, button '{a.js('document.getElementById(`midiBtn`).textContent')}', console {a.errors} {'ok' if good else 'BAD'}")
        a.js("()=>{navigator.requestMIDIAccess=()=>new Promise(()=>{})}"); a.js("document.getElementById('midiBtn').click()"); a.page.wait_for_timeout(600); out.append(f"permission prompt left unanswered: button '{a.js('document.getElementById(`midiBtn`).textContent')}', toast '{a.toast()}'")
        a.close()
        rec("G2 no-MIDI browser and refused permission", ok, " | ".join(out))
    if want("G3"):
        out = []; ok = True
        # the same clicks with controllers in use (settings changed, a control learned, knobs used but values put back) and without
        def drive(a):
            a.tab("sequencer")
            for s_ in (0, 5, 10): a.click_step(1, s_)
            R.set_range(a, "#daybreakFeedback", 61); R.set_range(a, "#masterGain", -7)
        w = app(br, srv.url, cfg={"noAutosave": True}); drive(w)
        w.js("document.querySelector(`.midi-device[data-device='Akai MPK49'] .midi-device-full`).click()"); learn_on(w); w.tab("daybreak"); touch(w, "#daybreakMix"); w.page.wait_for_timeout(1300); sweep(w, MPK, 28, 20, 60, 6); learn_off(w)
        mix_after_learn = val(w, "#daybreakMix"); R.set_range(w, "#daybreakMix", 52)
        send(w, PUSH, [0xB0, 85, 127]); w.page.wait_for_timeout(400); send(w, PUSH, [0xB0, 85, 127]); w.page.wait_for_timeout(300)
        f1 = w.download_project(tmp / "with.ovslab"); ls_with = w.js("Object.fromEntries(Object.keys(localStorage).map(k=>[k,localStorage.getItem(k).length]))"); st = store(w)
        idb = w.js("""()=>new Promise(res=>{const r=indexedDB.open('OtherVoicesSoundLab',1);r.onsuccess=()=>{const db=r.result;const g=db.transaction('projects').objectStore('projects').getAll();g.onsuccess=()=>{res(JSON.stringify(g.result).match(/shmungControllers|learned|midi-device|Akai|Ableton Push/gi)||[])}}})""")
        w.close()
        n = app(br, srv.url, cfg={"noAutosave": True}, en=False); drive(n); f2 = n.download_project(tmp / "without.ovslab"); ls_without = n.js("Object.fromEntries(Object.keys(localStorage).map(k=>[k,localStorage.getItem(k).length]))"); n.close()
        m = R.App(br, msrv.url, cfg={"noAutosave": True}, viewport=(1366, 900)).open(); m.start_audio(); drive(m); f3 = m.download_project(tmp / "main.ovslab"); ls_main = m.js("Object.fromEntries(Object.keys(localStorage).map(k=>[k,localStorage.getItem(k).length]))")
        j1, j2, j3 = (json.loads(f.read_text()) for f in (f1, f2, f3))
        def strip_(j, app_too=False):
            j = dict(j); j.pop("savedAt", None)
            if app_too: j.pop("app", None)
            return json.dumps(j, sort_keys=True)
        raw1 = f1.read_text(); words = [w_ for w_ in ("shmungControllers", "learned", "Akai MPK49", "Ableton Push", "c0:28", "midi-device") if w_ in raw1]
        idb = [x for x in idb if x in ("shmungControllers", "learned", "midi-device")]
        good = strip_(j1) == strip_(j2) and strip_(j2, True) == strip_(j3, True) and not words and not idb; ok &= good
        out.append(f"project file with controllers used vs without: identical apart from the time stamp: {strip_(j1) == strip_(j2)}; without vs main apart from the version label: {strip_(j2, True) == strip_(j3, True)}; controller words in the file: {words}; in the browser's project store: {idb}; learned in localStorage: {st['devices'].get('Akai MPK49')}; Echo level after Learn sweep {mix_after_learn}")
        out.append(f"localStorage keys: with controllers {sorted(ls_with)}; MIDI never enabled {sorted(ls_without)}; main {sorted(ls_main)}")
        ok &= sorted(ls_without) == sorted(ls_main) and set(ls_with) - set(ls_without) == {"shmungControllersV1"}
        # the with-controllers file opened on main and on this build without controllers: loads, re-saves the same
        R.open_project_file(m, f1); f4 = m.download_project(tmp / "main_re.ovslab"); j4 = json.loads(f4.read_text()); good = strip_(j4, True) == strip_(j1, True) and not m.errors; ok &= not m.errors
        dk = [k for k in sorted(set(j1) | set(j4)) if k not in ("savedAt", "app") and json.dumps(j1.get(k), sort_keys=True) != json.dumps(j4.get(k), sort_keys=True)]
        sub = {k: [kk for kk in sorted(set(j1[k]) | set(j4[k])) if json.dumps(j1[k].get(kk), sort_keys=True) != json.dumps(j4[k].get(kk), sort_keys=True)] for k in dk if isinstance(j1.get(k), dict) and isinstance(j4.get(k), dict)}
        out.append(f"keys that differ after main re-saves it: {dk} {sub} " + str({k: (str(j1.get(k))[:50], str(j4.get(k))[:50]) for k in dk if not isinstance(j1.get(k), (dict, list))}))
        out.append(f"the with-controllers file opened on main and saved again: same content {good}, errors {m.errors}"); m.close()
        rec("G3 nothing in the project file; settings on the device only", ok, " | ".join(out))
    if want("G4"):
        a = app(br, srv.url); out = []; ok = True
        # Learn by a REAL mouse press on the control (not a synthetic event)
        a.tab("daybreak"); a.page.wait_for_timeout(1300); learn_on(a); out.append(f"Learn on: toast '{a.toast()}', button '{a.js('document.getElementById(`midiLearnBtn`).textContent')}'")
        menu_open = a.js("document.getElementById('performanceSetupMenu').open"); 
        v0 = val(a, "#daybreakFeedback"); box = a.page.locator(".pro-knob").nth(0).bounding_box() if False else None
        h = a.js("(()=>{const e=document.getElementById('daybreakFeedback');const k=e.classList.contains('pro-knobbed')&&e.previousElementSibling||e;const r=k.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2,k.className]})()")
        a.page.mouse.move(h[0], h[1]); a.page.mouse.down(); a.page.mouse.move(h[0], h[1] - 40, steps=5); a.page.mouse.up(); a.page.wait_for_timeout(150)
        v1 = val(a, "#daybreakFeedback"); t1 = a.toast(); tgt = a.js("document.querySelectorAll('.ctl-learn-target').length")
        out.append(f"real mouse drag on the Feedback knob ({h[2]}) with Learn on: value {v0} -> {v1} (should not move), toast '{t1}', outlined targets {tgt}")
        ok &= v1 == v0 and "feedback" in t1.lower()
        sweep(a, MPK, 29, 10, 50, 6); a.page.wait_for_timeout(100); st = store(a); t2 = a.toast(); out.append(f"MPK knob 8 turned: learned {st['devices'].get('Akai MPK49',{}).get('learned')}, toast '{t2}', row says '{[d[4] for d in devs(a)]}'")
        ok &= st["devices"]["Akai MPK49"]["learned"] == {"c0:29": {"t": "id", "id": "daybreakFeedback"}}
        # override: knob 8 no longer moves its profile control (Return level) and moves Feedback after pick-up
        a.page.wait_for_timeout(1400); rl0 = val(a, "#daybreakReturnLevel"); sweep(a, MPK, 29, 0, 127, 5); rl1 = val(a, "#daybreakReturnLevel"); lp = val(a, "#daybreakFeedback")
        good = rl1 == rl0 and lp == 100; ok &= good; out.append(f"override: knob 8 swept 0-127: Return level {rl0}->{rl1} (should stay), Feedback -> {lp} {'ok' if good else 'BAD'}")
        # while Learn is still on: can the machine be played from the screen?
        still = a.js("document.getElementById('midiLearnBtn').getAttribute('aria-pressed')"); a.page.keyboard.press("Escape"); a.page.wait_for_timeout(100)
        still2 = a.js("document.getElementById('midiLearnBtn').getAttribute('aria-pressed')"); a.js("document.getElementById('performanceSetupMenu').open=false"); a.page.wait_for_timeout(100)
        run0 = a.running(); a.page.click(".pro-tp-play"); a.page.wait_for_timeout(500); run1 = a.running(); toast_top = a.toast(); tgt_top = a.js("document.querySelectorAll('.ctl-learn-target').length")
        if a.running(): a.space(); a.page.wait_for_timeout(200)
        a.tab("sequencer"); a.page.click("#playBtn"); a.page.wait_for_timeout(500); run2 = a.running(); toast_seq = a.toast()
        out.append(f"Learn on, the top bar's Play pressed: transport runs {run1}, toast '{toast_top}', a target chosen: {tgt_top}. The Sequencer page's own Play pressed: transport runs {run2}, toast '{toast_seq}'")
        a.tab("pads"); n0 = a.js("window.__T.starts.length"); a.page.click("#padGrid .pad[data-pad='4']"); a.page.wait_for_timeout(300); n1 = a.js("window.__T.starts.length")
        signs = a.js("(()=>{const b=document.body;const cs=getComputedStyle(b);return {bodyClass:b.classList.contains('midi-learn-on'),menuOpen:document.getElementById('performanceSetupMenu').open,summary:document.querySelector('#performanceSetupMenu>summary').textContent,toast:document.getElementById('toast').textContent,toastShown:document.getElementById('toast').classList.contains('show')}})()")
        a.page.screenshot(path=str(SHOTS / "G4-learn-on-menu-closed.png"))
        out.append(f"Learn stays on after learning: {still}; after Escape: {still2}. With the MIDI menu closed and Learn still on: clicking Play starts the transport: {run1} (was {run0}); clicking pad 05 sounds: {n1 - n0}; what shows that Learn is on: {signs}")
        learn_blocks_playing = (not run1) or n1 == n0
        if a.running(): a.space()
        learn_off(a)
        # saved: reload the page
        a.page.close(); a.open(); a.start_audio(kit=False); enable(a); a.tab("daybreak"); a.page.wait_for_timeout(300); R.set_range(a, "#daybreakFeedback", 20); a.page.wait_for_timeout(1300); sweep(a, MPK, 29, 0, 80, 5); lp = val(a, "#daybreakFeedback")
        good = abs(lp - 63) <= 1; ok &= good; out.append(f"after a reload the learned knob still drives Feedback: {lp} {'ok' if good else 'BAD'}")
        # learned control not on the page being shown
        a.tab("mixer"); a.page.wait_for_timeout(1400); sweep(a, MPK, 29, 80, 20, 5); lp2 = val(a, "#daybreakFeedback"); hint = a.js("document.querySelectorAll('.ctl-pickup').length"); out.append(f"on the Mixer page the learned knob still moves Feedback (not shown): {lp} -> {lp2}; hints on screen {hint}; toast '{a.toast()}'")
        # unplugged mid-Learn
        learn_on(a); a.tab("pads"); touch(a, "#padGrid .pad[data-pad='7']"); a.js("window.__T.unplug('Akai MPK49')"); a.page.wait_for_timeout(200)
        on_after = a.js("document.getElementById('midiLearnBtn').getAttribute('aria-pressed')"); a.js("window.__T.plug('Akai MPK49')"); a.page.wait_for_timeout(200); send(a, MPK, [0x91, 71, 90]); send(a, MPK, [0x81, 71, 0]); st = store(a)
        good = st["devices"]["Akai MPK49"]["learned"].get("n1:71") == {"t": "pad", "i": 7} and "c0:29" in st["devices"]["Akai MPK49"]["learned"]; ok &= good
        out.append(f"MPK49 unplugged while Learn waits on pad 08 (Learn still on: {on_after}), replugged, MPK pad (ch 2 note 71) hit: learned {st['devices']['Akai MPK49']['learned']} {'ok' if good else 'BAD'}")
        learn_off(a); a.js("window.__T.starts.length=0;"); send(a, MPK, [0x91, 71, 90]); a.page.wait_for_timeout(150); send(a, MPK, [0x81, 71, 0]); pl = a.js("[...document.querySelectorAll('#padGrid .pad')].length"); out.append(f"learned MPK pad now starts {a.js('window.__T.starts.length')} sound")
        # Forget
        fd = a.js("document.querySelector(`.midi-device[data-device='Akai MPK49'] .midi-device-forget`).disabled"); a.js("document.querySelector(`.midi-device[data-device='Akai MPK49'] .midi-device-forget`).click()"); a.page.wait_for_timeout(150); st = store(a)
        a.tab("daybreak"); a.page.wait_for_timeout(1300); lp0 = val(a, "#daybreakFeedback"); sweep(a, MPK, 29, 0, 127, 5); lp1 = val(a, "#daybreakFeedback"); rl = val(a, "#daybreakReturnLevel")
        good = st["devices"]["Akai MPK49"]["learned"] == {} and lp1 == lp0 and rl == 12; ok &= good
        out.append(f"Forget (was disabled: {fd}): learned {st['devices']['Akai MPK49']['learned']}, toast '{a.toast()}'; knob 8 is Return level again ({rl}), Feedback unmoved {lp0}->{lp1}; Forget now disabled {a.js('document.querySelector(`.midi-device[data-device=\"Akai MPK49\"] .midi-device-forget`).disabled')} {'ok' if good else 'BAD'}")
        # learn a transport button and a mute from MPK buttons and a Push pad
        learn_on(a); touch(a, "#playBtn"); send(a, MPK, [0xB0, 32, 127]); a.tab("mixer"); touch(a, strip("synth", ".mute")); send(a, PUSH, [0x90, 99, 100]); send(a, PUSH, [0x80, 99, 0]); learn_off(a); st = store(a)
        send(a, MPK, [0xB0, 32, 127]); a.page.wait_for_timeout(500); r1 = a.running(); 
        mq = "s=>{const e=document.querySelector(s);return e.getAttribute('aria-pressed')||String(e.classList.contains('active'))+'/'+e.className}"; m0 = a.js(mq, strip("synth", ".mute")); send(a, PUSH, [0x90, 99, 100]); send(a, PUSH, [0x80, 99, 0]); a.page.wait_for_timeout(150); m1 = a.js(mq, strip("synth", ".mute"))
        good = r1 and m0 != m1; ok &= good; out.append(f"MPK button 1 (cc 32, unassigned) learned to Play: running {r1}; Push top-right pad learned to Synth mute: {m0}->{m1}; store {st['devices']} {'ok' if good else 'BAD'}")
        if a.running(): a.space()
        rec("G4 Learn: map by real mouse, override, saved, off-page, unplugged, Forget, buttons", ok, " | ".join(out) + f" | errors {a.errors}")
        RES["G4 learn blocks playing"] = learn_blocks_playing; a.close()
    if want("G5"):
        # lights on a real page close: messages are written to localStorage as they are sent, then read from another page on the same origin
        a = app(br, srv.url); a.page.wait_for_timeout(300)
        a.js("()=>{localStorage.setItem('__out','[]');const s=window.__T.sent,p0=s.push.bind(s);window.__armed=true;s.push=x=>{const l=JSON.parse(localStorage.getItem('__out'));l.push(x);localStorage.setItem('__out',JSON.stringify(l));return p0(x)}}")
        a.page.goto(srv.url + "manifest.webmanifest"); a.page.wait_for_timeout(300); got = json.loads(a.page.evaluate("localStorage.getItem('__out')"))
        L = {}
        for nme, b, _ in got: L[(b[0], b[1])] = b[2]
        good = len(got) >= 67 and all(v == 0 for v in L.values()) and {x[0] for x in got} == {PUSH}
        rec("G5 leaving the page (real navigation): every Push light switched off", good, f"{len(got)} messages on the way out, all zero: {all(v == 0 for v in L.values())}, ports {sorted({x[0] for x in got})}")
        # back-forward: coming back
        a.close()
    (HERE / f"manager_result{'_' + '_'.join(ONLY) if ONLY else ''}.json").write_text(json.dumps(RES, indent=1))
    br.close(); srv.stop(); msrv.stop()
