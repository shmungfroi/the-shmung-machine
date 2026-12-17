"""Keyboard-only use and screen-reader names of the new controls (independent check)."""
from common import *
with sync_playwright() as p:
    br = browser(p); srv = R.Server(ROOT)
    a = R.App(br, srv.url, cfg={"midi": "controllers", "extraMidi": True, "noAutosave": True}, viewport=(1366, 900)).open(); a.start_audio(kit=False)
    # keyboard only: open the menu, Enable MIDI, walk every control with Tab
    a.page.locator("#performanceSetupMenu>summary").focus(); a.page.keyboard.press("Enter"); a.page.wait_for_timeout(150)
    seq = []
    for _ in range(40):
        a.page.keyboard.press("Tab")
        d = a.js("(()=>{const e=document.activeElement;if(!e||e===document.body)return null;const r=e.getBoundingClientRect();const c=getComputedStyle(e);return {id:e.id,tag:e.tagName,cls:e.className.toString().slice(0,30),text:(e.getAttribute('aria-label')||e.textContent||'').trim().slice(0,28),inMenu:!!e.closest('#performanceSetupMenu'),ring:c.outlineStyle!=='none'&&parseFloat(c.outlineWidth)>=2,fv:e.matches(':focus-visible'),vis:r.width>0&&r.top>=0&&r.bottom<=innerHeight}})()")
        if not d or not d["inMenu"]: seq.append(("LEFT THE MENU", d and d["id"])); break
        seq.append((d["id"] or d["cls"], d["text"], "ring" if d["ring"] else "NO RING", "" if d["vis"] else "OUT OF VIEW"))
        if d["id"] == "midiBtn" and "Enable" in d["text"]: a.page.keyboard.press("Enter"); a.page.wait_for_timeout(500)
    print("Tab order from the menu's summary (Enable MIDI pressed with Enter on the way):"); [print("  ", s) for s in seq]
    # operate by keyboard: Learn (Space), On/Off (Enter), Channel (arrow keys), Full level (Space), Panic (Enter), Turn MIDI off (Enter)
    r = {}
    a.page.locator("#midiLearnBtn").focus(); a.page.keyboard.press("Space"); r["Learn by Space"] = a.js("document.getElementById('midiLearnBtn').getAttribute('aria-pressed')")
    # can a keyboard user choose a Learn target? focus a slider and press keys
    a.js("document.getElementById('performanceSetupMenu').open=false"); a.tab("daybreak"); a.page.locator("#daybreakFeedback").focus(); a.page.keyboard.press("Enter"); a.page.keyboard.press("Space"); a.page.keyboard.press("ArrowRight"); a.page.wait_for_timeout(100)
    r["Learn target chosen by keyboard (focus a slider, Enter/Space/arrow)"] = (a.js("document.querySelectorAll('.ctl-learn-target').length"), "Feedback now", val(a, "#daybreakFeedback"), "toast", a.toast())
    a.js("document.getElementById('performanceSetupMenu').open=true"); a.page.locator("#midiLearnBtn").focus(); a.page.keyboard.press("Enter")
    sw = a.page.locator(".midi-device[data-device='Other Synth'] .midi-device-on"); sw.focus(); a.page.keyboard.press("Enter"); a.page.wait_for_timeout(100); r["On/Off by Enter"] = a.js("document.querySelector(`.midi-device[data-device='Other Synth'] .midi-device-on`).textContent"); r["focus kept after On/Off (list is rebuilt)"] = a.js("(()=>{const e=document.activeElement;return e?e.tagName+'.'+e.className.toString().slice(0,30):null})()")
    ch = a.page.locator(".midi-device[data-device='Akai MPK49'] .midi-device-channel"); ch.focus(); a.page.keyboard.press("ArrowDown"); a.page.keyboard.press("ArrowDown"); a.page.wait_for_timeout(100); r["Channel by arrows"] = a.js("JSON.parse(localStorage.getItem('shmungControllersV1')).devices['Akai MPK49'].channel")
    fl = a.page.locator(".midi-device[data-device='Akai MPK49'] .midi-device-full"); fl.focus(); a.page.keyboard.press("Space"); r["Full level by Space"] = a.js("JSON.parse(localStorage.getItem('shmungControllersV1')).devices['Akai MPK49'].full")
    a.page.locator("#midiPanicBtn").focus(); a.page.keyboard.press("Enter"); r["Panic by Enter"] = a.toast()
    a.page.keyboard.press("Escape"); a.page.wait_for_timeout(100); r["Escape closes the menu"] = not a.js("document.getElementById('performanceSetupMenu').open")
    a.js("document.getElementById('performanceSetupMenu').open=true")
    print(json.dumps(r, indent=1))
    # names a screen reader gets
    try:
        snap = a.page.locator("#midiManager").aria_snapshot(); print("ARIA SNAPSHOT of the manager:\n" + snap)
    except Exception as e: print("aria_snapshot not available:", e)
    names = a.js("""()=>[...document.querySelectorAll('#midiManager button,#midiManager select,#midiManager input')].map(e=>{const lab=e.getAttribute('aria-label')||(e.closest('label')&&e.closest('label').textContent.trim().slice(0,30))||e.textContent.trim();return [e.tagName,lab,e.getAttribute('aria-pressed'),e.title||'',e.closest('.midi-device')?e.closest('.midi-device').dataset.device:'']})""")
    print("names:", names)
    print("list item labelled by controller name?", a.js("[...document.querySelectorAll('.midi-device')].map(d=>[d.getAttribute('role'),d.getAttribute('aria-label'),d.getAttribute('aria-labelledby')])"))
    print("toast is a live region:", a.js("(()=>{const t=document.getElementById('toast');return [t.getAttribute('role'),t.getAttribute('aria-live')]})()"))
    print("markers hidden from screen readers:", a.js("[...document.querySelectorAll('.ctl-eight-mark')].every(m=>m.getAttribute('aria-hidden')==='true')"), "; hint role:", "status (body-level)")
    print("errors", a.errors); a.close(); br.close(); srv.stop()
