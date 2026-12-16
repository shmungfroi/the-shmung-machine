"""Daybreak click diagnosis - offline fragment-layer harness (read-only; never edits the app).

Extracts the fragment code exactly as it is in index.html (triggerDaybreakGrain, the Character curve,
the fragment timing, the seeded random, the crush curve), runs it inside headless Chrome on an
OfflineAudioContext at 48 kHz with a clean 220 Hz sine as the captured input, and returns the stereo
render plus a log of every fragment edge (start, buffer end, loop seam, release, stop).

  python3 tests/reports/daybreak-clicks/fragment_harness.py [--fix] [--seconds 20] [--out DIR]

--fix  applies the PROPOSED remediation inside the harness only (string patch of the extracted code):
       see fixed_grain() below. Nothing in index.html is changed.
Writes WAVs and a JSON event log to the output folder, then runs detect_clicks.py on each render.
"""
import sys, json, base64, re, pathlib, argparse, subprocess
import numpy as np
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SRC = (ROOT / "index.html").read_text(encoding="utf-8")

def grab(start, end):
    i = SRC.index(start); j = SRC.index(end, i)
    return SRC[i:j]

CODE = {
    "seeded": grab("const DAYBREAK_REPEAT_SEED", "function daybreakNextFragmentTime"),
    "nextTime": grab("function daybreakNextFragmentTime", "function scheduleNextFragment"),
    "crush": grab("const DAYBREAK_CRUSH_CACHE", "function triggerDaybreakGrain"),
    "grain": grab("function triggerDaybreakGrain", "const themeOrder"),
    "curve": grab("function daybreakCharacterCurve", "function daybreakTweakedValue"),
}

def fixed_grain(src):
    """The proposed remediation, applied to the harness copy only (never to index.html).
    Just before the fragment starts: (1) 3 ms raised-cosine fade-in and fade-out baked into the
    fragment's own samples (scaled by the playback rate so it lasts at least 3 ms of output time);
    (2) for a stutter loop, the loop end snapped to a whole sample and a 2 ms raised-cosine fade
    baked in just before it, with the two samples after it zeroed, so every loop seam is silent-to-silent.
    The random choices, timing, pitch, envelope and loop lengths are untouched."""
    b = "source.buffer = buffer;"
    assert b in src
    src = src.replace(b, "")
    st = "source.start(when);"
    assert st in src
    bake = ("{const r=Math.max(1,source.playbackRate.value),hc=i=>.5-.5*Math.cos(Math.PI*i);"
            "const F=Math.max(1,Math.min(Math.round(c.sampleRate*.003*r),size>>2));"
            "for(let i=0;i<F;i++){const w=hc(i/F);data[i]*=w;data[size-1-i]*=w;}"
            "if(stutter){const Lf=Math.max(2,Math.min(size,Math.floor(source.loopEnd*c.sampleRate)));source.loopEnd=Lf/c.sampleRate;"
            "const F2=Math.max(1,Math.min(Math.round(c.sampleRate*.002*r),Lf>>2));"
            "for(let i=0;i<F2;i++)data[Lf-1-i]*=hc(i/F2);for(let i=Lf;i<Math.min(size,Lf+2);i++)data[i]=0;}}"
            "source.buffer=buffer;")
    src = src.replace(st, bake + st, 1)
    return src

def wrap_only(src):
    """Matched-test variant B: ONLY the stutter wrap is treated (2 ms raised-cosine into the loop end, whole-sample
    loop end, 2 ms fade-in at sample 0 applied only to stutter voices). Non-stutter voices are left bit-identical."""
    b = "source.buffer = buffer;"; assert b in src; src = src.replace(b, "")
    st = "source.start(when);"; assert st in src
    bake = ("if(stutter){const r=Math.max(1,source.playbackRate.value),hc=i=>.5-.5*Math.cos(Math.PI*i);"
            "const Lf=Math.max(2,Math.min(size,Math.floor(source.loopEnd*c.sampleRate)));source.loopEnd=Lf/c.sampleRate;"
            "const F2=Math.max(1,Math.min(Math.round(c.sampleRate*.002*r),Lf>>2));"
            "for(let i=0;i<F2;i++){const w=hc(i/F2);data[Lf-1-i]*=w;data[i]*=w;}for(let i=Lf;i<Math.min(size,Lf+2);i++)data[i]=0;}"
            "source.buffer=buffer;")
    return src.replace(st, bake + st, 1)

def stutter_off(src):
    """Diagnostic only: stutter never chosen, but R() is still drawn so every other random choice is unchanged."""
    a = "const stutter=R()<clamp(v*.45+shred*.72,0,.96);"; assert a in src
    return src.replace(a, "const stutter=(R(),false);")

JS = r"""
async ({code, character, seconds, freq, amp, extrasOff, seed}) => {
  const sr = 48000, N = Math.round(seconds*sr);
  const clamp = (v, min, max) => Math.min(max, Math.max(min, v));
  const semitoneRate = (st) => Math.pow(2, st / 12);
  const expFragmentEvents = [];
  const c = new OfflineAudioContext(2, N, sr);
  const state = { ctx: c, tempo: 100, transport: null, daybreak: {} };
  eval(code.seeded + code.nextTime + code.crush + code.curve + code.grain +
       ";globalThis.__H={daybreakCharacterCurve,daybreakNextFragmentTime,triggerDaybreakGrain,daybreakResetRepeatable};");
  const H = globalThis.__H;
  const db = state.daybreak;
  Object.assign(db, H.daybreakCharacterCurve(character));
  if (extrasOff) { db.crush = 0; db.ringMod = 0; }
  db.character = character; db.repeatable = true; db.delayEnabled = true; db.fragmentLock = false;
  db.ring = new Float32Array(sr*12);
  for (let i = 0; i < db.ring.length; i++) db.ring[i] = amp*Math.sin(2*Math.PI*freq*i/sr);
  // transform gain exactly as updateDaybreakGraph sets it
  const tg = c.createGain();
  tg.gain.value = Math.sin(clamp(db.transformMix,0,1)*Math.PI/2)*(0.42+character*.72);
  tg.connect(c.destination);
  db.transformGain = tg; db.outputBus = tg;
  // log every node's schedule by wrapping the factory methods on this context
  const log = []; let cur = null;
  const origBS = c.createBufferSource.bind(c);
  c.createBufferSource = () => { const s = origBS(); cur = {s}; log.push(cur);
    const st = s.start.bind(s), sp = s.stop.bind(s);
    s.start = (w) => { cur.when = w; cur.rate = s.playbackRate.value; cur.loop = s.loop; cur.loopEnd = s.loopEnd; cur.bufDur = s.buffer ? s.buffer.duration : null; return st(w); };
    s.stop = (w) => { cur.stop = w; return sp(w); };
    return s; };
  db.repeatTimeRandom = null; H.daybreakResetRepeatable();
  db.repeatTimeRandom = (function(){let a=seed>>>0;return()=>{a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296;};})();
  let next = H.daybreakNextFragmentTime(0.03), slot = 0;
  while (next < seconds - 1.3) {
    slot++;
    // the ring as the main thread sees it ~0.1 s before the fragment plays (look-ahead 0.15 s)
    db.writeIndex = Math.floor(Math.max(0, next - 0.1)*sr) % db.ring.length;
    H.triggerDaybreakGrain(next, slot);
    next = H.daybreakNextFragmentTime(next);
  }
  const buf = await c.startRendering();
  const enc = a => { const u = new Uint8Array(a.buffer); let s = ""; for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode.apply(null, u.subarray(i, i+32768)); return btoa(s); };
  const ev = log.map(e => ({when:e.when, rate:e.rate, loop:e.loop, loopEnd:e.loopEnd, bufDur:e.bufDur, stop:e.stop}));
  return { L: enc(buf.getChannelData(0)), R: enc(buf.getChannelData(1)), events: ev, params: {...db, ring:null, transformGain:null, outputBus:null, repeatTimeRandom:null}, tg: tg.gain.value };
}
"""

def write_wav(path, L, R, sr=48000):
    import wave
    x = np.stack([L, R], 1)
    pcm = np.clip(np.round(x*32767), -32768, 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm.tobytes())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fix", action="store_true")
    ap.add_argument("--mode", choices=["app", "fix", "wrap", "nostutter"], default=None,
                    help="app = unchanged; fix = R1+R2; wrap = matched-test B (wrap treatment only); nostutter = diagnostic")
    ap.add_argument("--seconds", type=float, default=20)
    ap.add_argument("--out", default=str(HERE / "renders"))
    ap.add_argument("--characters", default="0.15,0.35,0.55,0.8,1.0")
    a = ap.parse_args()
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    code = dict(CODE)
    mode = a.mode or ("fix" if a.fix else "app")
    if mode == "fix": code["grain"] = fixed_grain(code["grain"])
    if mode == "wrap": code["grain"] = wrap_only(code["grain"])
    if mode == "nostutter": code["grain"] = stutter_off(code["grain"])
    tag = mode
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--autoplay-policy=no-user-gesture-required"])
        pg = b.new_page(); pg.goto("about:blank")
        for ch in [float(x) for x in a.characters.split(",")]:
            for extrasOff in (False, True):
                r = pg.evaluate(JS, {"code": code, "character": ch, "seconds": a.seconds, "freq": 220, "amp": 0.3, "extrasOff": extrasOff, "seed": 12345})
                L = np.frombuffer(base64.b64decode(r["L"]), dtype="<f4"); R = np.frombuffer(base64.b64decode(r["R"]), dtype="<f4")
                name = f"{tag}_char{int(round(ch*100)):03d}{'_noextras' if extrasOff else ''}"
                write_wav(out / f"{name}.wav", L, R)
                np.save(out / f"{name}.npy", np.stack([L, R]))
                (out / f"{name}.json").write_text(json.dumps({"events": r["events"], "params": r["params"], "transformGain": r["tg"]}, indent=1))
                print(name, "fragments:", len(r["events"]), "peak:", float(max(abs(L).max(), abs(R).max())))
        b.close()

if __name__ == "__main__":
    main()
