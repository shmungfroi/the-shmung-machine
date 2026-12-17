// Test-only instrumentation, injected before the app loads (never shipped in the app).
// It watches; it does not change what the app does, except where a test asks it to
// (fail storage writes, shift the clock, speed up or switch off the 30-second autosave timer, fake a MIDI keyboard).
(() => {
  const CFG = window.__TCFG || {};
  const T = window.__T = {
    starts: [], src: [], puts: [], persist: 0, failPuts: false, dateShift: 0, longtasks: [], dialogs: 0, ctx: null,
    fastAutosave: CFG.fastAutosave || 0, noAutosave: !!CFG.noAutosave
  };
  // remember the app's AudioContext so tests can read audio time
  for (const name of ["AudioContext", "webkitAudioContext"]) {
    const AC = window[name];
    if (!AC) continue;
    window[name] = class extends AC { constructor(...a) { super(...a); T.ctx = this; } };
  }
  // every buffer start: [when, audio time at the call, wall ms, buffer duration]
  // (5th item: an id per sound, matching T.stops)
  let srcId = 0;
  const start0 = AudioBufferSourceNode.prototype.start;
  AudioBufferSourceNode.prototype.start = function (when, ...rest) {
    try { this.__id = ++srcId; this.__when = when || 0; T.starts.push([when || 0, this.context.currentTime, performance.now(), this.buffer ? this.buffer.duration : 0, this.__id]); } catch (_) {}
    // A6: what each buffer start was asked to do [when, loop, playback rate, buffer length, loop end] (fragment event log)
    try { T.src.push([when || 0, !!this.loop, this.playbackRate.value, this.buffer ? this.buffer.length : 0, this.loopEnd || 0]); } catch (_) {}
    return start0.call(this, when, ...rest);
  };
  // every buffer stop: [id, its start time, stop time asked for, audio time at the call]
  T.stops = [];
  const stop0 = AudioBufferSourceNode.prototype.stop;
  AudioBufferSourceNode.prototype.stop = function (when, ...rest) {
    try { T.stops.push([this.__id || 0, this.__when ?? -1, when || 0, this.context.currentTime]); } catch (_) {}
    return stop0.call(this, when, ...rest);
  };
  // every storage write: [key, wall ms, audio time, rough size]
  const put0 = IDBObjectStore.prototype.put;
  IDBObjectStore.prototype.put = function (value, key) {
    let size = 0; try { size = typeof value === "string" ? value.length : JSON.stringify(value).length; } catch (_) {}
    T.puts.push([String(key), performance.now(), T.ctx ? T.ctx.currentTime : -1, size]);
    if (T.failPuts) throw new DOMException("Storage is full (test)", "QuotaExceededError");
    return put0.call(this, value, key);
  };
  // clock shift for "after 10 minutes" tests
  const now0 = Date.now;
  Date.now = () => now0() + T.dateShift;
  // the app's 30-second timers (autosave, save list refresh)
  // also: the gap between runs of the short (<= 30 ms) timers the sequencer and metronome run on, [wall ms, gap ms]
  T.tickGaps = [];
  const si0 = window.setInterval;
  window.setInterval = function (fn, delay, ...rest) {
    if (delay === 30000) { if (T.noAutosave) return 0; if (T.fastAutosave) delay = T.fastAutosave; }
    if (typeof fn === "function" && delay <= 30) {
      let last = 0; const f0 = fn;
      fn = function (...a) { const t = performance.now(); if (last && t - last > 45) T.tickGaps.push([t, t - last]); last = t; return f0.apply(this, a); };
    }
    return si0.call(window, fn, delay, ...rest);
  };
  // persistent storage request
  if (navigator.storage) {
    const persist0 = navigator.storage.persist ? navigator.storage.persist.bind(navigator.storage) : null;
    navigator.storage.persisted = () => Promise.resolve(false);
    navigator.storage.persist = () => { T.persist++; return persist0 ? persist0() : Promise.resolve(true); };
  }
  // browser pop-ups must never appear
  for (const k of ["alert", "confirm", "prompt"]) { const f = window[k]; window[k] = function (...a) { T.dialogs++; return f.apply(window, a); }; }
  // a fake MIDI keyboard
  const input = { name: "Test MIDI", onmidimessage: null };
  const access = { inputs: new Map([["t1", input]]), outputs: new Map(), onstatechange: null };
  navigator.requestMIDIAccess = () => Promise.resolve(access);
  T.midi = bytes => input.onmidimessage && input.onmidimessage({ data: new Uint8Array(bytes) });
  // EXP 0.3.43 Controllers (c tests), only when a test asks:
  // CFG.noMidi: a browser without Web MIDI (Safari stand-in).
  // CFG.midi === "controllers": fake controllers named exactly like Justin's: Akai MPK49 Port 1-3 in, Port 1-2 out; Ableton Push 2
  //   Live Port and User Port in and out (plus CFG.extraMidi: an unprofiled "Other Synth" in and out). Active sensing on both Push
  //   ports every 300 ms, clock on MPK49 Port 1 every 40 ms. T.send(name, bytes) plays from a port; T.unplug(prefix) / T.plug(prefix)
  //   remove and return ports (with a state-change event); T.sent: every message the app sent out [port name, bytes, wall ms].
  // T.liveOsc(): oscillators started and not yet told to stop (Synth notes held on), for the Panic test
  const oscLive = new Set(), oscStart0 = OscillatorNode.prototype.start, oscStop0 = OscillatorNode.prototype.stop;
  OscillatorNode.prototype.start = function (...a) { oscLive.add(this); return oscStart0.apply(this, a); };
  OscillatorNode.prototype.stop = function (...a) { oscLive.delete(this); return oscStop0.apply(this, a); };
  T.liveOsc = () => oscLive.size;
  if (CFG.noMidi) { navigator.requestMIDIAccess = undefined; }
  else if (CFG.midi === "controllers") {
    const ins = [["mpk1", "Akai MPK49 Port 1"], ["mpk2", "Akai MPK49 Port 2"], ["mpk3", "Akai MPK49 Port 3"], ["pushL", "Ableton Push 2 Live Port"], ["pushU", "Ableton Push 2 User Port"]];
    const outs = [["mpkO1", "Akai MPK49 Port 1"], ["mpkO2", "Akai MPK49 Port 2"], ["pushOL", "Ableton Push 2 Live Port"], ["pushOU", "Ableton Push 2 User Port"]];
    if (CFG.extraMidi) { ins.push(["other", "Other Synth"]); outs.push(["otherO", "Other Synth"]); }
    T.sent = [];
    const allIn = new Map(ins.map(([id, name]) => [id, { id, name, type: "input", state: "connected", onmidimessage: null }]));
    const allOut = new Map(outs.map(([id, name]) => [id, { id, name, type: "output", state: "connected", send(b) { T.sent.push([name, Array.from(b), performance.now()]); } }]));
    const acc = { inputs: new Map(allIn), outputs: new Map(allOut), onstatechange: null };
    navigator.requestMIDIAccess = () => Promise.resolve(acc);
    const byName = name => [...acc.inputs.values()].find(i => i.name === name);
    T.send = (name, bytes) => { const i = byName(name); if (i && i.onmidimessage) i.onmidimessage({ data: new Uint8Array(bytes) }); return !!(i && i.onmidimessage); };
    T.listening = () => [...acc.inputs.values()].filter(i => i.onmidimessage).map(i => i.name);
    const change = (port) => { if (acc.onstatechange) acc.onstatechange({ port }); };
    T.unplug = prefix => { for (const m of [acc.inputs, acc.outputs]) for (const [id, p] of [...m]) if (p.name.startsWith(prefix)) { m.delete(id); p.state = "disconnected"; change(p); } };
    T.plug = prefix => { for (const [all, m] of [[allIn, acc.inputs], [allOut, acc.outputs]]) for (const [id, p] of all) if (p.name.startsWith(prefix) && !m.has(id)) { p.state = "connected"; m.set(id, p); change(p); } };
    si0.call(window, () => { T.send("Ableton Push 2 Live Port", [0xFE]); T.send("Ableton Push 2 User Port", [0xFE]); }, 300);
    si0.call(window, () => T.send("Akai MPK49 Port 1", [0xF8]), 40);
  }
  // fire a MIDI note when the audio clock reaches a given time
  T.midiAt = (time, bytes) => new Promise(res => {
    const tick = () => { if (T.ctx.currentTime >= time) { T.midi(bytes); res(T.ctx.currentTime); } else setTimeout(tick, 1); };
    tick();
  });
  // the app's only idle-time callbacks are its save steps: time each one, including the promise steps that follow it
  T.idle = [];
  if (window.requestIdleCallback) {
    const ric0 = window.requestIdleCallback.bind(window);
    window.requestIdleCallback = (cb, opts) => ric0(dl => {
      const t0 = performance.now(); cb(dl);
      let hops = 0; const hop = () => { if (++hops < 40) Promise.resolve().then(hop); else T.idle.push([t0, performance.now() - t0]); };
      Promise.resolve().then(hop);
    }, opts);
  }
  // Q4: which buffer sounds were cut off by disconnecting a node further down their chain
  // (the metronome cancels a queued click by disconnecting its output). T.cuts: [sound id, audio time of the disconnect]
  T.cuts = [];
  const conn0 = AudioNode.prototype.connect, disc0 = AudioNode.prototype.disconnect;
  AudioNode.prototype.connect = function (dest, ...rest) {
    try { if (T.ctx && dest === T.ctx.destination && !(this instanceof ScriptProcessorNode)) T.toDest.push(this); } catch (_) {}
    try { const ids = this instanceof AudioBufferSourceNode ? [this] : (this.__srcs || []); if (ids.length && dest instanceof AudioNode) dest.__srcs = (dest.__srcs || []).concat(ids); } catch (_) {}
    return conn0.call(this, dest, ...rest);
  };
  AudioNode.prototype.disconnect = function (...a) {
    try { if (!a.length && this.__srcs) for (const s of this.__srcs) T.cuts.push([s.__id || 0, this.context.currentTime]); } catch (_) {}
    return disc0.apply(this, a);
  };

  // EXP 0.3.42 Returns (r tests), only when a test asks:
  // CFG.keepRenders: every offline render (the WAV export) is kept, both channels: T.renders[i] = [left, right]
  // CFG.fixedImpulse: every reverb impulse is refilled with the same seeded noise (same decay shape as the app's), so the live
  //   reverb and every export (on this page or another) use an identical impulse and renders can be compared sample by sample
  // T.tapStart() / T.tapStop(): record what the app sends to the speakers (taps the node feeding the output)
  T.renders = []; T.toDest = [];
  const OAC = window.OfflineAudioContext;
  if (OAC && CFG.keepRenders) {
    window.OfflineAudioContext = class extends OAC {
      startRendering() { return super.startRendering().then(b => { T.renders.push([b.getChannelData(0).slice(), b.getChannelData(1).slice()]); return b; }); }
    };
  }
  if (CFG.fixedImpulse) {
    const d = Object.getOwnPropertyDescriptor(ConvolverNode.prototype, "buffer");
    Object.defineProperty(ConvolverNode.prototype, "buffer", { configurable: true, get() { return d.get.call(this); }, set(b) {
      if (b) for (let ch = 0; ch < b.numberOfChannels; ch++) {
        let a = 1234567 + ch * 7919; const rnd = () => { a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
        const x = b.getChannelData(ch), n = x.length;
        for (let i = 0; i < n; i++) x[i] = (rnd() * 2 - 1) * Math.pow(1 - i / n, 2.6);
      }
      d.set.call(this, b);
    } });
  }
  // T.lin(terms, ch): rms and peak of a sum of renders on one output channel; term = [render index, factor, source channel (default ch)]
  //   (lo and hi: its smallest and largest sample)
  T.lin = (terms, ch) => { const n = Math.min(...terms.map(t => T.renders[t[0]][t[2] ?? ch].length)); let s = 0, p = 0, lo = Infinity, hi = -Infinity;
    for (let k = 0; k < n; k++) { let v = 0; for (const t of terms) v += t[1] * T.renders[t[0]][t[2] ?? ch][k]; s += v * v; if (Math.abs(v) > p) p = Math.abs(v); if (v < lo) lo = v; if (v > hi) hi = v; }
    return { rms: Math.sqrt(s / n), peak: p, lo, hi, n }; };
  T.drop = (...ids) => { for (const i of ids) T.renders[i] = null; };
  T.tapStart = () => {
    const src = T.toDest.find(n => n instanceof AnalyserNode) || T.toDest[0];
    const sp = T.ctx.createScriptProcessor(4096, 2, 2); T.tap = { sp, src, chunks: [] };
    sp.onaudioprocess = e => T.tap.chunks.push([e.playbackTime, e.inputBuffer.getChannelData(0).slice(), e.inputBuffer.getChannelData(1).slice()]);
    src.connect(sp); sp.connect(T.ctx.destination);
  };
  T.tapStop = () => { try { T.tap.src.disconnect(T.tap.sp); T.tap.sp.disconnect(); } catch (_) {} const c = T.tap.chunks, n = c.reduce((s, x) => s + x[1].length, 0);
    const L = new Float32Array(n), R = new Float32Array(n); let o = 0; for (const x of c) { L.set(x[1], o); R.set(x[2], o); o += x[1].length; }
    T.live = { L, R, t0: c.length ? c[0][0] : 0 }; return n; };
  try { new PerformanceObserver(l => { for (const e of l.getEntries()) T.longtasks.push([e.startTime, e.duration]); }).observe({ type: "longtask", buffered: true }); } catch (_) {}
  // long animation frames, with what took the time (script / style+layout / paint); only when a test asks (it adds work)
  T.loaf = [];
  if (CFG.loaf) try { new PerformanceObserver(l => { for (const e of l.getEntries()) T.loaf.push([e.startTime, e.duration, e.renderStart ? e.renderStart - e.startTime : 0, e.styleAndLayoutStart && e.renderStart ? e.styleAndLayoutStart - e.renderStart : 0, (e.scripts || []).map(s => [s.invoker || s.name, Math.round(s.duration), (s.sourceFunctionName || "") + "@" + (s.sourceCharPosition ?? "")]).slice(0, 4)]); }).observe({ type: "long-animation-frame", buffered: false }); } catch (_) {}
})();
