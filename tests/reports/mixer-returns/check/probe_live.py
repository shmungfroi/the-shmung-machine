#!/usr/bin/env python3
"""Independent check, EXP 0.3.42 Returns: the LIVE engine.

Uses probe-only copies of `main` and of this build in which one line is changed so the page's state object can be
read (`const state = window.__S = {`). Nothing else differs from the published files.

 A. Same sound, live: the same stereo noise burst is started on an exact second into two pad channels and the synth
    channel of each build (sends as in the project file), and what reaches the speakers is recorded and compared
    sample by sample (latency, level and stereo image). Chorus and Auto Filter are left unfed here: their sweep
    position depends on when the page was opened, so two pages never match (true of main against main).
 B. Solo and mute truth table: for each combination, the gains the engine settles on.
 C. Mute and unmute of a return while a steady tone passes: largest jump between neighbouring samples.

  python3 probe_live.py MAINX_DIR NEWX_DIR PROJECT_FILE OUT_JSON
"""
import json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from run import Server, App, CHROME, ARGS, set_range, open_project_file, strip, press
from playwright.sync_api import sync_playwright

CFG = {"fixedImpulse": True, "noAutosave": True}
RET = ["filter", "autoFilter", "distortion", "chorus", "delay", "reverb", "compression"]

REC = """async ()=>{const T=window.__T,c=window.__S.ctx;if(!T.recReady){const code=`registerProcessor('probe-rec',class extends AudioWorkletProcessor{process(inputs){const i=inputs[0];if(i&&i.length)this.port.postMessage({f:currentFrame,l:i[0].slice(),r:(i[1]||i[0]).slice()});return true;}})`;
    await c.audioWorklet.addModule(URL.createObjectURL(new Blob([code],{type:'application/javascript'})));T.recReady=true;}
  const src=T.toDest.find(n=>n instanceof AnalyserNode)||T.toDest[0];const node=new AudioWorkletNode(c,'probe-rec',{numberOfInputs:1,numberOfOutputs:0,channelCount:2,channelCountMode:'explicit'});
  T.rec={node,src,blocks:[]};node.port.onmessage=e=>T.rec.blocks.push(e.data);src.connect(node);
  T.recStop=()=>{src.disconnect(node);node.port.onmessage=null;const bl=T.rec.blocks;let gaps=0;for(let i=1;i<bl.length;i++)if(bl[i].f-bl[i-1].f!==128)gaps++;
    const n=bl.length*128,L=new Float32Array(n),R=new Float32Array(n);bl.forEach((x,i)=>{L.set(x.l,i*128);R.set(x.r,i*128);});T.live={L,R,f0:bl.length?bl[0].f:0};return {gaps,f0:T.live.f0,n};};}"""

# the recorder is an audio-thread worklet that stamps every 128-sample block with its frame number, so nothing is lost and
# two pages can be lined up on the exact sample (the suite's own main-thread recorder drops blocks on this machine)
BURST = """async ([secs,into])=>{const S=window.__S,c=S.ctx,sr=c.sampleRate,n=Math.floor(sr*0.35);
  const mk=(seed)=>{const b=c.createBuffer(2,n,sr);for(let ch=0;ch<2;ch++){let a=seed+ch*977;const rnd=()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};
    const x=b.getChannelData(ch);for(let i=0;i<n;i++)x[i]=(rnd()*2-1)*0.25*Math.min(1,i/200)*Math.min(1,(n-i)/2000);}return b;};
  await new Promise(r=>setTimeout(r,500));
  const F0=Math.ceil((c.currentTime+1.2)*sr/128)*128,T0=F0/sr;   /* on a whole processing block, so both pages start the burst at the same place in a block */
  const play=(buf,node,when)=>{const s=c.createBufferSource();s.buffer=buf;s.connect(node);s.start(when);};
  const half=Math.round(sr*0.5/128)*128/sr;
  if(into==='daybreak'){play(mk(11),S.graph.mixer.daybreakReturn.input,T0);}
  else{play(mk(11),S.graph.mixer.padChannels[0].input,T0);
  play(mk(23),S.graph.mixer.padChannels[2].input,T0+half);
  play(mk(37),S.graph.mixer.synth.input,T0+2*half);}
  await new Promise(r=>setTimeout(r,(T0-c.currentTime+secs)*1000));
  const st=window.__T.recStop();
  return {F0,f0:st.f0,sr,gaps:st.gaps,n:st.n};}"""

FETCH = """k=>{const x=window.__T.live[k];const u=new Uint8Array(x.buffer,x.byteOffset,x.byteLength);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s);}"""


def fetch_live(a):
    import base64
    return [np.frombuffer(base64.b64decode(a.js(FETCH, k)), dtype=np.float32) for k in ("L", "R")]


def live_take(br, url, f, secs=4.0, into='sources'):
    a = App(br, url, cfg=CFG).open()
    try:
        a.start_audio(kit=False); open_project_file(a, f); a.tab("mixer"); a.page.wait_for_timeout(500)
        a.js(REC); info = a.js(BURST, [secs, into]); L, R = fetch_live(a)
        gains = a.js("""()=>{const S=window.__S,m=S.graph.mixer;const o={dry:S.graph.input.gain.value,master:S.graph.master.gain.value};
            for(const k of Object.keys(m)){if(k==='padChannels')continue;o[k]=[m[k].fader.gain.value,m[k].panner.pan?m[k].panner.pan.value:null,m[k].input.channelCount,m[k].input.channelCountMode];}
            for(const k of Object.keys(S.graph.effectReturns))o['mix:'+k]=S.graph.effectReturns[k].gain.value;return o;}""")
        return info, L, R, gains, list(a.errors)
    finally:
        a.close()


def compare(A, B):
    (ia, La, Ra), (ib, Lb, Rb) = A, B
    sr = ia["sr"]; oa = ia["F0"] - ia["f0"]; ob = ib["F0"] - ib["f0"]
    pre, win = 4096, int(sr * 3.6)
    out = {}; lags = {}
    for lag in range(-3, 4):
        sa, sb = oa - pre, ob - pre + lag
        lags[lag] = max(float(np.abs(La[sa:sa + win] - Lb[sb:sb + win]).max()), float(np.abs(Ra[sa:sa + win] - Rb[sb:sb + win]).max()))
    sa = oa - pre
    out["max_diff_same_sample"] = lags[0]; out["max_diff_if_shifted_by_samples"] = {str(k): round(v, 6) for k, v in lags.items() if k}
    out["rms_L"] = float(np.sqrt(np.mean(La[sa:sa + win] ** 2))); out["rms_R"] = float(np.sqrt(np.mean(Ra[sa:sa + win] ** 2)))
    out["peak"] = float(max(np.abs(La[sa:sa + win]).max(), np.abs(Ra[sa:sa + win]).max()))
    out["L_minus_R_rms"] = float(np.sqrt(np.mean((La[sa:sa + win] - Ra[sa:sa + win]) ** 2)))
    out["silent_before_burst"] = float(max(np.abs(La[sa:sa + pre - 8]).max(), np.abs(Lb[ob - pre:ob - 8]).max()))
    return out


READ = """()=>{const S=window.__S,g=S.graph,m=g.mixer,r=x=>Math.round(x*1000)/1000;
  const send=(n,k)=>{const p=n.sends&&n.sends[k];return p?r(p.pre.gain.value+p.post.gain.value):0;};
  const o={dry_sum:r(g.input.gain.value),drumBus:r(m.drumBus.fader.gain.value),pad1:r(m.padChannels[0].fader.gain.value),pad2:r(m.padChannels[1].fader.gain.value),
    sampler:r(m.sampler.fader.gain.value),synth:r(m.synth.fader.gain.value),live:r(m.live.fader.gain.value),daybreak:r(m.daybreakReturn.fader.gain.value),
    'pad1>reverb':send(m.padChannels[0],'reverb'),'pad2>delay':send(m.padChannels[1],'delay'),'sampler>reverb':send(m.sampler,'reverb'),'synth>delay':send(m.synth,'delay'),'live>reverb':send(m.live,'reverb'),
    'pad1>daybreak':send(m.padChannels[0],'daybreak'),'sampler>daybreak':send(m.sampler,'daybreak'),'daybreak>reverb':send(m.daybreakReturn,'reverb')};
  o.reverbRet=m.reverbReturn?r(m.reverbReturn.fader.gain.value):'(no strip: always open)';o.delayRet=m.delayReturn?r(m.delayReturn.fader.gain.value):'(no strip: always open)';
  o.chorusRet=m.chorusReturn?r(m.chorusReturn.fader.gain.value):'(no strip: always open)';return o;}"""

COMBOS = [
    ("nothing soloed", []),
    ("solo pad 1", [("pad-0", "solo")]),
    ("solo Drum Bus", [("drumBus", "solo")]),
    ("solo Sampler", [("sampler", "solo")]),
    ("solo Synth", [("synth", "solo")]),
    ("solo Live Input", [("live", "solo")]),
    ("solo Daybreak Return", [("daybreakReturn", "solo")]),
    ("solo Reverb Return", [("reverbReturn", "solo")]),
    ("solo Reverb + Delay Returns", [("reverbReturn", "solo"), ("delayReturn", "solo")]),
    ("solo pad 1 + Reverb Return", [("pad-0", "solo"), ("reverbReturn", "solo")]),
    ("solo Sampler + Reverb Return", [("sampler", "solo"), ("reverbReturn", "solo")]),
    ("solo Daybreak Return + Reverb Return", [("daybreakReturn", "solo"), ("reverbReturn", "solo")]),
    ("solo pad 1, mute Reverb Return", [("pad-0", "solo"), ("reverbReturn", "mute")]),
    ("solo Reverb Return, mute Reverb Return", [("reverbReturn", "solo"), ("reverbReturn", "mute")]),
    ("solo Reverb Return, mute Sampler", [("reverbReturn", "solo"), ("sampler", "mute")]),
    ("solo Reverb Return, mute Drum Bus", [("reverbReturn", "solo"), ("drumBus", "mute")]),
    ("mute Daybreak Return", [("daybreakReturn", "mute")]),
    ("solo Reverb Return, Effects switched off", [("reverbReturn", "solo"), ("#bypass", "")]),
]


def solo_table(br, url, has_returns):
    a = App(br, url, cfg=CFG).open(); rows = {}
    try:
        a.start_audio(); a.tab("mixer")
        for sel, v in (("pad-0-reverb", 60), ("pad-1-delay", 60), ("sampler-reverb", 50), ("synth-delay", 50), ("live-reverb", 40),
                       ("pad-0-daybreak", 50), ("sampler-daybreak", 50), ("daybreakReturn-reverb", 50)):
            set_range(a, f"#mix-send-{sel}", v)
        a.page.wait_for_timeout(400)
        bypass = "(()=>{const c=document.getElementById('effectsBypass');c.checked=!c.checked;c.dispatchEvent(new Event('input',{bubbles:true}));c.dispatchEvent(new Event('change',{bubbles:true}));})()"
        for name, acts in COMBOS:
            if not has_returns and any("Return" in ch and ch != "daybreakReturn" for ch, _ in acts): continue
            for ch, what in acts:
                if ch == "#bypass": a.js(bypass)
                else: press(a, ch, what)
            a.page.wait_for_timeout(450)
            rows[name] = a.js(READ)
            if any(ch == "#bypass" for ch, _ in acts): rows[name]["reverb Mix gain"] = round(a.js("window.__S.graph.effectReturns.reverb.gain.value"), 3)
            for ch, what in reversed(acts):
                if ch == "#bypass": a.js(bypass)
                else: press(a, ch, what)
            a.page.wait_for_timeout(250)
        rows["_errors"] = list(a.errors)
        return rows
    finally:
        a.close()


TONE = """async ([ch])=>{const S=window.__S,c=S.ctx,sr=c.sampleRate;const o=c.createOscillator();o.frequency.value=200;const g=c.createGain();g.gain.value=0.3;
  o.connect(g).connect(S.graph.effectInputs.filter);o.start();await new Promise(r=>setTimeout(r,500));await new Promise(r=>setTimeout(r,600));
  const b=document.querySelector(`.mixer-strip[data-mixer-channel='${ch}'] .mute`);b.click();await new Promise(r=>setTimeout(r,700));b.click();await new Promise(r=>setTimeout(r,700));
  const so=document.querySelector(`.mixer-strip[data-mixer-channel='delayReturn'] .solo`);so.click();await new Promise(r=>setTimeout(r,700));
  document.querySelector(`.mixer-strip[data-mixer-channel='delayReturn'] .solo`).click();await new Promise(r=>setTimeout(r,700));
  const st=window.__T.recStop();o.stop();return {sr,gaps:st.gaps};}"""


def mute_ramp(br, url):
    a = App(br, url, cfg=CFG).open()
    try:
        a.start_audio(); a.tab("mixer"); set_range(a, "#filterFreq", 18000); a.page.wait_for_timeout(300)
        a.js(REC); info = a.js(TONE, ["filterReturn"]); L, R = fetch_live(a)
        step = np.abs(np.diff(L)); sr = info["sr"]
        steady = float(step[: int(sr * .4)].max()); amp = float(np.abs(L[: int(sr * .4)]).max())
        env = np.array([np.abs(L[i:i + 480]).max() for i in range(0, len(L) - 480, 480)])
        return {"steady_amplitude": amp, "largest_step_steady_tone": steady, "largest_step_whole_take (mute, unmute, another return's solo on and off)": float(step.max()),
                "recorder_gaps": info["gaps"], "lowest_level_reached": float(env.min()), "level_at_end": float(env[-5:].mean()), "errors": list(a.errors),
                "envelope_10ms": [round(float(x), 4) for x in env]}
    finally:
        a.close()


def main():
    mx, nx, f, outp = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
    ms, ns = Server(mx), Server(nx); res = {}
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=CHROME, headless=True, args=ARGS)
        takes = {}
        for name, url in (("main", ms.url), ("main again", ms.url), ("new", ns.url), ("new again", ns.url)):
            for attempt in range(3):
                info, L, R, gains, errs = live_take(br, url, f)
                if info["gaps"] == 0: break
            takes[name] = (info, L, R); res[f"take {name}"] = {"info": info, "gains": gains, "errors": errs}
            print(name, info, errs, flush=True)
        for x, y in (("main", "main again"), ("new", "new again"), ("main", "new"), ("main again", "new again")):
            res[f"live {x} vs {y}"] = compare(takes[x], takes[y]); print("live", x, "vs", y, res[f"live {x} vs {y}"], flush=True)
        # Daybreak Return soloed in the file (and sending to Reverb, Delay, Distortion): a burst straight into the Daybreak Return strip
        fd = f.parent / "live-daybreak-solo.ovslab"; dk = {}
        for name, url in (("main", ms.url), ("new", ns.url)):
            for attempt in range(3):
                info, L, R, gains, errs = live_take(br, url, fd, into="daybreak")
                if info["gaps"] == 0: break
            dk[name] = (info, L, R); res[f"take daybreak-solo {name}"] = {"info": info, "gains": gains, "errors": errs}
        res["live, Daybreak Return soloed in the file: main vs new"] = compare(dk["main"], dk["new"]); print("daybreak solo", res["live, Daybreak Return soloed in the file: main vs new"], flush=True)
        for nm in ("main", "new"):
            info, L, R = dk[nm]; o = info["F0"] - info["f0"]; seg = slice(o + int(info["sr"] * .6), o + int(info["sr"] * 3))   # after the burst has ended: only effect tails
            res[f"daybreak-solo tail rms {nm}"] = float(np.sqrt(np.mean(L[seg] ** 2 + R[seg] ** 2))); print("tail", nm, res[f"daybreak-solo tail rms {nm}"], flush=True)
        res["solo main"] = solo_table(br, ms.url, False); res["solo new"] = solo_table(br, ns.url, True)
        for k in res["solo new"]:
            print("SOLO", k, "\n   new :", res["solo new"][k], "\n   main:", res["solo main"].get(k), flush=True)
        res["mute ramp"] = mute_ramp(br, ns.url)
        print({k: v for k, v in res["mute ramp"].items() if k != "envelope_10ms"}, flush=True)
        br.close()
    ms.stop(); ns.stop()
    outp.write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
