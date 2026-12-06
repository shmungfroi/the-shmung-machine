#!/usr/bin/env python3
"""Independent-check probes for batch 2a (written by the checker, not the builder).
Usage: python3 probes.py <name> ...   (ids a5 a6 a2 a1 net)"""
import json, sys, tempfile, time
from pathlib import Path
REPO = Path("/home/claude/the-shmungmachine")
sys.path.insert(0, str(REPO / "tests"))
import run as R
from playwright.sync_api import sync_playwright

OLD = Path("/tmp/chk/main")
OUT = {}
SET = R.SET_CONTROL
TW = ["transformMix","fragmentLayerCheck","grainSize","grainDensity","grainScatter","grainPitch","grainStereo","grainColour","grainReverse","grainShred","grainCrush","grainRing","grainBurst"]
READ = "ids=>Object.fromEntries(ids.map(i=>{const e=document.getElementById(i);return [i,e.type==='checkbox'?e.checked:Number(e.value)]}))"
VIS = """()=>{const out={};for(const e of document.querySelectorAll('#tab-daybreak input,#tab-daybreak select,#tab-daybreak button,#tab-daybreak summary')){
  let t=e;if(e._proKnob)t=e._proKnob;if(e.type==='checkbox'||e.type==='radio')t=e.closest('label')||e;const r=t.getBoundingClientRect();
  const key=e.id||('('+e.tagName.toLowerCase()+') '+(e.textContent||'').trim().slice(0,30));
  out[key]=r.width>4&&r.height>4&&t.checkVisibility({checkVisibilityCSS:true,opacityProperty:true,visibilityProperty:true});}return out;}"""

def p_ids(br, new, old):
    res = {}
    ids = {}
    ctl = {}
    for name, srv in (("old", old), ("new", new)):
        a = R.App(br, srv.url, viewport=(1280, 800)).open()
        a.full_machine(); a.tab("daybreak"); a.page.wait_for_timeout(400)
        ids[name] = set(a.js("[...document.querySelectorAll('[id]')].map(e=>e.id)"))
        ctl[name] = set(a.js("[...document.querySelectorAll('#tab-daybreak input[id],#tab-daybreak select[id],#tab-daybreak button[id]')].map(e=>e.id)"))
        a.close()
    res["ids_old"] = len(ids["old"]); res["ids_new"] = len(ids["new"])
    res["ids_gone"] = sorted(ids["old"] - ids["new"]); res["ids_added"] = sorted(ids["new"] - ids["old"])
    res["daybreak_controls_old"] = len(ctl["old"]); res["daybreak_controls_gone_from_tab"] = sorted(ctl["old"] - ctl["new"])
    # first-timer view, fresh profile, both workspace modes and phone
    for label, vp, full in (("laptop_first_open", (1280, 800), False), ("laptop_full_machine", (1280, 800), True), ("phone_first_open", (390, 844), False)):
        a = R.App(br, new.url, viewport=vp).open()
        res[label + "_focus_mode"] = a.js("document.body.classList.contains('daybreak-focus-mode')")
        if full: a.full_machine()
        a.js("document.querySelector('.tab[data-tab=\"daybreak\"]').click()"); a.page.wait_for_timeout(300)
        res[label + "_daybreak_tab_active"] = a.js("document.getElementById('tab-daybreak').classList.contains('active')")
        v = a.js(VIS)
        res[label + "_visible"] = sorted(k for k, x in v.items() if x)
        res[label + "_folds_open"] = a.js("[...document.querySelectorAll('#tab-daybreak details')].filter(d=>d.open).map(d=>d.id||d.className)")
        res[label + "_page_height"] = a.js("document.documentElement.scrollHeight")
        if label == "laptop_full_machine":
            # reachability of every old control with both folds open
            a.page.click("#daybreakSoundDesignBtn"); a.page.wait_for_timeout(300)
            v = a.js(VIS)
            res["btn_text_open"] = a.js("document.getElementById('daybreakSoundDesignBtn').textContent")
            hidden = sorted(i for i in ctl["old"] if i in v and not v[i])
            res["old_controls_not_visible_with_folds_open"] = hidden
            a.page.click("#daybreakFreeModeBtn"); a.js(SET, ["daybreakAutoFilterMode", "free"]); a.page.wait_for_timeout(200)
            v2 = a.js(VIS)
            res["still_hidden_after_free_modes"] = sorted(i for i in hidden if not v2.get(i))
            # all nested details inside the folds?
            res["nested_details"] = a.js("[...document.querySelectorAll('#tab-daybreak details')].map(d=>[d.id||d.className,d.open])")
            # which panel does each control belong to
            res["panel_of"] = a.js("""()=>{const o={echo:[],transform:[],neither:[]};for(const e of document.querySelectorAll('#tab-daybreak input[id],#tab-daybreak select[id],#tab-daybreak button[id]')){(e.closest('.db-echo')?o.echo:e.closest('.db-transform')?o.transform:o.neither).push(e.id);}return o;}""")
            res["af_unit"] = a.js("""()=>{const u=document.getElementById('daybreakAutoFilterUnit');return {controls:[...u.querySelectorAll('input,select,button')].map(e=>e.id||e.textContent.trim().slice(0,20)),inEchoMore:!!u.closest('#daybreakEchoMore'),
               afOutside:[...document.querySelectorAll('[id^=daybreakAutoFilter],[id^=daybreakAuto]')].filter(e=>/^(INPUT|SELECT|BUTTON)$/.test(e.tagName)&&!u.contains(e)).map(e=>e.id)}}""")
        res[label + "_errors"] = a.errors; res[label + "_dialogs"] = a.dialogs
        a.close()
    # fold persistence in a fresh profile, no setting touched (so the leave-page question does not appear)
    a = R.App(br, new.url, viewport=(1280, 800)).open(); a.full_machine(); a.tab("daybreak")
    a.page.click("#daybreakSoundDesignBtn"); a.page.wait_for_timeout(200)
    st = a.js("localStorage.getItem('shmungDaybreakFolds')")
    a.reload(); a.full_machine(); a.tab("daybreak")
    res["folds_after_reload_both_open"] = [st, a.js("[document.getElementById('daybreakEchoMore').open,document.getElementById('daybreakTransformMore').open]"), a.js("document.getElementById('daybreakSoundDesignBtn').textContent")]
    a.page.click("#daybreakEchoMore > summary"); a.page.wait_for_timeout(150)
    a.reload(); a.full_machine(); a.tab("daybreak")
    res["folds_after_closing_echo_only"] = a.js("[document.getElementById('daybreakEchoMore').open,document.getElementById('daybreakTransformMore').open]")
    res["fold_dialogs"] = a.dialogs; a.close()
    return res

def p_a5(br, new, old):
    res = {}
    a = R.App(br, new.url, viewport=(1280, 800)).open()
    a.full_machine(); a.tab("daybreak")
    a.js("document.getElementById('daybreakTransformMore').open=true")
    s = lambda i, v: (a.js(SET, [i, v]), a.page.wait_for_timeout(80))
    rd = lambda: a.js(READ, TW)
    s("daybreakCharacter", 0); c0 = rd()
    s("daybreakCharacter", 20); c20 = rd()
    s("daybreakCharacter", 80); c80 = rd()
    s("daybreakCharacter", 20)
    tweaks = {"grainScatter": c20["grainScatter"] + 15, "grainSize": c20["grainSize"] - 200, "grainPitch": c20["grainPitch"] + 5}
    for k, v in tweaks.items(): s(k, v)
    t20 = rd()
    res["reset_enabled_after_tweaks"] = not a.js("document.getElementById('daybreakResetTweaks').disabled")
    res["tweak_note"] = a.js("document.getElementById('daybreakTweakNote').textContent")
    s("daybreakCharacter", 80); t80 = rd()
    res["clean_0"] = c0; res["clean_20"] = c20; res["clean_80"] = c80; res["tweaked_20"] = t20; res["tweaked_80"] = t80
    res["settings_that_moved_20_to_80_with_tweaks"] = sorted(k for k in TW if t20[k] != t80[k])
    res["settings_that_moved_0_to_80_clean"] = sorted(k for k in TW if c0[k] != c80[k])
    res["tweaks_kept_at_80"] = {k: [t80[k], c80[k], round(t80[k] - c80[k], 3), round(tweaks[k] - c20[k], 3)] for k in tweaks}
    res["untweaked_equal_clean_at_80"] = all(t80[k] == c80[k] for k in TW if k not in tweaks)
    a.page.click("#daybreakResetTweaks"); a.page.wait_for_timeout(150)
    res["after_reset_equals_clean_80"] = rd() == c80
    res["reset_disabled_after"] = a.js("document.getElementById('daybreakResetTweaks').disabled")
    # undo brings tweaks back?
    a.js("document.getElementById('undoBtn').click()"); a.page.wait_for_timeout(200)
    res["after_undo_equals_tweaked_80"] = rd() == t80
    res["errors"] = a.errors; res["dialogs"] = a.dialogs
    a.close()
    # a real old project: made in the EXP 0.3.34 app itself (with locks), opened in the new one
    tmp = Path(tempfile.mkdtemp())
    o = R.App(br, old.url, viewport=(1280, 800)).open()
    o.full_machine(); o.tab("daybreak")
    so = lambda i, v: (o.js(SET, [i, v]), o.page.wait_for_timeout(80))
    so("daybreakCharacter", 55); so("grainScatter", 12); so("grainPitch", 19); so("grainBurst", 5); so("grainReverse", False); so("grainCrush", 77)
    oldvals = o.js(READ, TW + ["daybreakCharacter"])
    f = o.download_project(tmp / "old.ovslab")
    od = json.loads(f.read_text())["daybreak"]
    res["old_file_locks"] = od.get("characterLocks"); res["old_file_has_offsets"] = "characterOffsets" in od
    o.close()
    a = R.App(br, new.url, viewport=(1280, 800)).open()
    a.full_machine(); a.tab("daybreak")
    a.utility(True); a.page.set_input_files("#loadFileInput", str(f)); a.page.wait_for_timeout(600)
    if a.ask_visible(): a.ask_click("Open it")
    a.page.wait_for_function("document.getElementById('toast').textContent.startsWith('Project loaded')"); a.utility(False)
    newvals = a.js(READ, TW + ["daybreakCharacter"])
    res["old_project_values_old_app"] = oldvals; res["old_project_values_new_app"] = newvals
    res["old_project_same_values"] = oldvals == newvals
    a.js(SET, ["daybreakCharacter", 85]); a.page.wait_for_timeout(100)
    moved = a.js(READ, TW)
    res["old_project_after_character_85"] = moved
    res["old_project_all_numbers_moved"] = sorted(k for k in TW if moved[k] == newvals[k])
    f2 = a.download_project(tmp / "new.ovslab"); nd = json.loads(f2.read_text())["daybreak"]
    res["resaved_offsets"] = nd.get("characterOffsets"); res["resaved_has_locks"] = "characterLocks" in nd
    res["errors2"] = a.errors; res["dialogs2"] = a.dialogs
    a.close()
    return res

def p_a6(br, new, old):
    res = {}
    a = R.App(br, new.url).open()
    a.start_audio(kit=False); a.tab("daybreak")
    a.page.click("#daybreakMicBtn")
    a.page.wait_for_function("!document.getElementById('daybreakDelayBtn').disabled", timeout=10000)
    a.js(SET, ["daybreakCharacter", 55]); a.page.wait_for_timeout(300)
    runs = {}
    for name, rep in (("off1", False), ("off2", False), ("on1", True), ("on2", True), ("off3", False), ("on3", True)):
        a.js(SET, ["daybreakRepeatable", rep])
        runs[name] = R.fragment_run(a, 7); a.page.wait_for_timeout(500)
    res["counts"] = {k: len(v) for k, v in runs.items()}
    def same(x, y):
        k = min(len(x), len(y)) - 2
        return [k, x[:k] == y[:k], next((i for i in range(k) if x[i] != y[i]), None)]
    res["on1_vs_on2"] = same(runs["on1"], runs["on2"]); res["on1_vs_on3"] = same(runs["on1"], runs["on3"])
    res["off1_vs_off2"] = same(runs["off1"], runs["off2"]); res["off1_vs_on1"] = same(runs["off1"], runs["on1"]); res["off3_vs_on1"] = same(runs["off3"], runs["on1"])
    res["sample_on1"] = runs["on1"][:4]; res["sample_on2"] = runs["on2"][:4]; res["sample_off1"] = runs["off1"][:4]
    res["errors"] = a.errors; res["dialogs"] = a.dialogs
    a.close()
    return res

def p_a2(br, new, old):
    res = {}
    a = R.App(br, new.url, viewport=(1280, 800)).open()
    a.start_audio(kit=False); a.tab("daybreak")
    s = lambda i, v: a.js(SET, [i, v])
    s("daybreakCharacter", 0); a.page.wait_for_timeout(400)
    b, r = R.echo_blobs(a)
    res["before_sound"] = {"blobs": len(b), "mode": r and r["mode"], "cssH": r and r["cssH"], "pxH": r and r["pxH"], "scale": r and r["k"], "fragment_key_hidden": r and r["keyHidden"]}
    res["canvas_box"] = a.js("(()=>{const c=document.getElementById('expEchoCanvas'),r=c.getBoundingClientRect();return {w:r.width,h:r.height,pw:c.width,ph:c.height}})()")
    a.page.click("#daybreakFreeModeBtn"); a.page.wait_for_timeout(100)
    res["free_attrs"] = a.js("(()=>{const e=document.getElementById('daybreakFreeTime');return [e.min,e.max,e.step,e.value]})()")
    a.page.click("#daybreakTestBtn"); a.page.wait_for_timeout(800)
    gaps = {}
    for pos in (55, 72):
        s("daybreakFreeTime", pos); s("daybreakFeedback", 60); s("daybreakMix", 100); a.page.wait_for_timeout(300)
        ms = int(a.js("document.getElementById('expEchoSummary').textContent").split(" ms")[0])
        R.wait_quiet_picture(a, 20)
        a.page.click("#daybreakTestBtn"); a.page.wait_for_timeout(int(ms * 3.6) + 300)
        b1, _ = R.echo_blobs(a)
        gaps[ms] = {"summary": a.js("document.getElementById('expEchoSummary').textContent"), "gaps_s": R.echo_gaps(b1), "heights": [h for _, h in b1]}
    res["time_changes_spacing"] = gaps
    fade = {}
    s("daybreakFreeTime", 55)
    for fb in (10, 50, 90):
        s("daybreakFeedback", fb); R.wait_quiet_picture(a, 30)
        a.page.click("#daybreakTestBtn"); a.page.wait_for_timeout(2300)
        b1, _ = R.echo_blobs(a); fade[fb] = [h for _, h in b1]
    res["feedback_changes_fade_heights_oldest_first"] = fade
    # the proof it is the real return, not a model: with Echo level at 0 the repeats must vanish from the picture
    lvl = {}
    s("daybreakFeedback", 60)
    for mix in (0, 100):
        s("daybreakMix", mix); R.wait_quiet_picture(a, 30)
        a.page.click("#daybreakTestBtn"); a.page.wait_for_timeout(2300)
        b1, _ = R.echo_blobs(a); lvl[mix] = [h for _, h in b1]
    res["echo_level_0_vs_100_heights"] = lvl
    # Hold
    s("daybreakFeedback", 25); R.wait_quiet_picture(a, 20)
    a.page.click("#daybreakTestBtn"); a.page.wait_for_timeout(700)
    a.page.click("#daybreakHoldBtn"); a.page.wait_for_timeout(5000)
    b1, _ = R.echo_blobs(a)
    res["hold"] = {"heights": [h for _, h in b1], "summary": a.js("document.getElementById('expEchoSummary').textContent"), "hint": a.js("document.getElementById('expEchoHint').textContent")}
    a.page.click("#daybreakHoldBtn"); a.page.wait_for_timeout(300)
    # lanes
    s("daybreakCharacter", 60); a.page.wait_for_timeout(700); _, r = R.echo_blobs(a)
    res["character_60"] = {"mode": r["mode"], "cssH": r["cssH"], "pxH": r["pxH"], "key_hidden": r["keyHidden"]}
    s("daybreakCharacter", 0); a.page.wait_for_timeout(700); _, r = R.echo_blobs(a)
    res["character_0_again"] = {"mode": r["mode"], "cssH": r["cssH"], "pxH": r["pxH"], "key_hidden": r["keyHidden"]}
    # hidden tab: no drawing
    a.tab("pads"); a.js("document.getElementById('daybreakTestBtn').click()")
    d1 = a.js("document.getElementById('expEchoCanvas').toDataURL()"); a.page.wait_for_timeout(800)
    res["no_drawing_on_other_tab"] = d1 == a.js("document.getElementById('expEchoCanvas').toDataURL()")
    res["errors"] = a.errors; res["dialogs"] = a.dialogs
    a.close()
    # phone + reduced motion
    ctxa = R.App(br, new.url, viewport=(390, 844))
    ctxa.ctx.close(); ctxa.ctx = br.new_context(viewport={"width": 390, "height": 844}, reduced_motion="reduce", accept_downloads=True)
    ctxa.ctx.add_init_script("window.__TCFG={};"); ctxa.ctx.add_init_script(R.INSTRUMENT)
    a = ctxa.open()
    a.start_audio(kit=False); a.tab("daybreak"); a.js(SET, ["daybreakCharacter", 0])
    a.js("document.getElementById('daybreakTestBtn').click()"); a.page.wait_for_timeout(500)
    urls = set(); t0 = time.time(); n = 0
    while time.time() - t0 < 3:
        urls.add(a.js("document.getElementById('expEchoCanvas').toDataURL().length+':'+document.getElementById('expEchoCanvas').toDataURL().slice(-200)")); n += 1; a.page.wait_for_timeout(60)
    res["reduced_motion_phone"] = {"samples": n, "distinct_pictures_in_3s": len(urls), "box": a.js("(()=>{const c=document.getElementById('expEchoCanvas'),r=c.getBoundingClientRect();return {w:r.width,h:r.height,pw:c.width,ph:c.height,dpr:devicePixelRatio}})()"), "errors": a.errors}
    a.close()
    return res

def p_a1(br, new, old):
    """My own slow-machine run: Daybreak on screen at Character 60 (two-lane picture, fragments playing), a test sound every 1.5 s so the picture is always drawing,
    both folds open (tone curve), autosave every 2 s, pattern of 16ths on pad 1 at 128 BPM with swing left alone."""
    res = []
    for throttle in (1, 4, 1, 4, 4):
        a = R.App(br, new.url, cfg={"fastAutosave": 2000, "loaf": True}, viewport=(1280, 800)).open()
        a.start_audio(); a.tab("sequencer"); a.set_tempo(128)
        for st in range(16): a.click_step(0, st)
        a.play(); a.page.wait_for_timeout(600); a.stop(); a.page.wait_for_timeout(2500)
        a.tab("daybreak"); a.js(SET, ["daybreakCharacter", 60])
        a.page.click("#daybreakSoundDesignBtn")
        a.js("document.getElementById('daybreakTestBtn').click()"); a.page.wait_for_timeout(600)
        a.js("document.getElementById('expDaybreakView').scrollIntoView({block:'center'})")
        cdp = a.ctx.new_cdp_session(a.page)
        if throttle > 1: cdp.send("Emulation.setCPUThrottlingRate", {"rate": throttle})
        n0 = len(a.js("window.__T.starts")); g0 = len(a.js("window.__T.tickGaps"))
        a.js("()=>{window.__f=0;const f=()=>{window.__f++;requestAnimationFrame(f)};requestAnimationFrame(f);window.__pics=new Set();window.__pi=setInterval(()=>{document.getElementById('daybreakTestBtn').click();},1500);}")
        a.play(); secs = 30
        a.page.wait_for_timeout(secs * 1000)
        a.js("clearInterval(window.__pi)")
        starts = a.js("window.__T.starts")[n0:]; gaps = a.js("window.__T.tickGaps")[g0:]; frames = a.js("window.__f")
        mode = a.js("document.getElementById('expDaybreakView').dataset.mode"); saves = len([p for p in a.puts("autosave:")])
        a.stop()
        if throttle > 1: cdp.send("Emulation.setCPUThrottlingRate", {"rate": 1})
        errs = list(a.errors); a.close()
        sps = 60 / 128 / 4
        ahead = [x for x in starts if x[0] > x[1] + 0.001 or x[0] < x[1]]
        from collections import Counter
        dur = Counter(round(x[3], 6) for x in starts).most_common(1)[0][0]
        pad = sorted([x for x in starts if round(x[3], 6) == dur], key=lambda x: x[0])
        t0 = pad[0][0]; idx = [round((x[0] - t0) / sps) for x in pad]
        expected = idx[-1] + 1; missing = expected - len(set(idx)); dup = len(idx) - len(set(idx))
        late = [round((x[1] - x[0]) * 1000, 1) for x in pad if x[0] < x[1] - 1e-6]
        offgrid = max(abs((x[0] - t0) / sps - round((x[0] - t0) / sps)) * sps for x in pad) * 1000
        slack = sorted((x[0] - x[1]) * 1000 for x in pad)
        res.append({"cpu": f"x{throttle}", "seconds": secs, "steps_expected": expected, "steps_queued": len(set(idx)), "missed": missing, "doubled": dup, "late": len(late), "late_ms": late[:10],
                    "min_slack_ms": round(slack[0], 1), "median_slack_ms": round(slack[len(slack)//2], 1), "max_off_grid_ms": round(offgrid, 3), "worst_timer_gap_ms": round(max([g[1] for g in gaps] or [0]), 1),
                    "screen_frames_per_s": round(frames / secs, 1), "picture_mode": mode, "autosaves_total": saves, "errors": errs})
        print(json.dumps(res[-1]), flush=True)
    return res

def p_net(br, new, old):
    a = R.App(br, new.url, viewport=(1280, 800))
    reqs = []
    a.ctx.on("request", lambda r: reqs.append(r.url))
    a.open(); a.start_audio(kit=False); a.tab("daybreak")
    a.page.click("#daybreakSoundDesignBtn"); a.js("document.getElementById('daybreakTestBtn').click()")
    a.js(SET, ["daybreakCharacter", 70]); a.js(SET, ["daybreakRepeatable", True]); a.page.wait_for_timeout(3000)
    for t in ("guide", "daybreak"): a.tab(t)
    ver = a.js("""()=>({title:document.title,desc:document.querySelector('meta[name=description]')?.content,footer:document.querySelector('footer').textContent.trim().slice(0,60),
       header:[...document.querySelectorAll('header *')].map(e=>e.childElementCount?'':e.textContent).filter(t=>/EXP/.test(t)),
       allExp:[...new Set((document.body.innerText.match(/EXP \\d+\\.\\d+\\.\\d+[^\\n·.,;)]*/g)||[]))]})""")
    guide = a.js("(()=>{const g=document.getElementById('tab-guide');return (g.innerText.match(/[^\\n]*(Daybreak|echo|Echo|Character|fragment)[^\\n]*/g)||[]).slice(0,60)})()")
    out = {"external_requests": sorted(set(u for u in reqs if not u.startswith(new.url) and not u.startswith("data:") and not u.startswith("blob:"))), "request_count": len(reqs),
           "local_requests": sorted(set(u.replace(new.url, "/") for u in reqs if u.startswith(new.url))), "version": ver, "guide_lines": guide, "errors": a.errors, "dialogs": a.dialogs}
    a.close()
    return out

if __name__ == "__main__":
    new = R.Server(REPO); old = R.Server(OLD)
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=R.CHROME, headless=True, args=R.ARGS)
        for name in sys.argv[1:]:
            try: out = globals()["p_" + name](br, new, old)
            except Exception as e:
                import traceback; out = {"PROBE_ERROR": traceback.format_exc()}
            Path(f"/tmp/chk/probe-{name}.json").write_text(json.dumps(out, indent=1))
            print("==", name); print(json.dumps(out, indent=1)[:9000])
        br.close()
    new.stop(); old.stop()
