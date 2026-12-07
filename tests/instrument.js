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
  // (a real browser stamps every MIDI message with the time it arrived; T.midiRaw sends one with no stamp)
  T.midi = bytes => input.onmidimessage && input.onmidimessage({ data: new Uint8Array(bytes), timeStamp: performance.now() });
  T.midiRaw = bytes => input.onmidimessage && input.onmidimessage({ data: new Uint8Array(bytes) });
  // latency meter tests (EXP 0.3.41):
  //  CFG.noOutputLatency: the browser reports no output delay (as Safari may)
  //  CFG.denyMic: the microphone is refused
  //  CFG.fakeLoopback {delay, gain}: the "microphone" hears whatever goes to the speakers, delay seconds later
  //    (T.loop.delay can be changed between runs); the stream plumbing adds its own fixed delay on top
  if (CFG.noOutputLatency) for (const AC of [window.AudioContext, window.webkitAudioContext]) {
    if (AC) Object.defineProperty(AC.prototype, "outputLatency", { get() { return 0; }, configurable: true });
  }
  if (CFG.denyMic && navigator.mediaDevices) navigator.mediaDevices.getUserMedia = () => Promise.reject(new DOMException("Permission denied (test)", "NotAllowedError"));
  if (CFG.fakeLoopback && navigator.mediaDevices) {
    T.gum = 0;
    const loopFor = ctx => {
      if (!T.loop) {
        const delay = ctx.createDelay(2), gain = ctx.createGain(), dest = ctx.createMediaStreamDestination();
        delay.delayTime.value = CFG.fakeLoopback.delay || 0; gain.gain.value = CFG.fakeLoopback.gain ?? 1;
        AudioNode.prototype.__conn0.call(delay, gain); AudioNode.prototype.__conn0.call(gain, dest);
        T.loop = { delay, gain, dest };
      }
      return T.loop;
    };
    T.loopFor = loopFor;
    navigator.mediaDevices.getUserMedia = () => { T.gum++; const l = loopFor(T.ctx); return Promise.resolve(new MediaStream(l.dest.stream.getAudioTracks().map(t => t.clone()))); };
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
  AudioNode.prototype.__conn0 = conn0;
  AudioNode.prototype.connect = function (dest, ...rest) {
    // fake loopback: everything sent to the speakers is also sent, delayed, to the fake microphone
    if (CFG.fakeLoopback && dest instanceof AudioDestinationNode && T.loopFor) { try { conn0.call(this, T.loopFor(this.context).delay); } catch (_) {} }
    try { const ids = this instanceof AudioBufferSourceNode ? [this] : (this.__srcs || []); if (ids.length && dest instanceof AudioNode) dest.__srcs = (dest.__srcs || []).concat(ids); } catch (_) {}
    return conn0.call(this, dest, ...rest);
  };
  AudioNode.prototype.disconnect = function (...a) {
    try { if (!a.length && this.__srcs) for (const s of this.__srcs) T.cuts.push([s.__id || 0, this.context.currentTime]); } catch (_) {}
    return disc0.apply(this, a);
  };
  try { new PerformanceObserver(l => { for (const e of l.getEntries()) T.longtasks.push([e.startTime, e.duration]); }).observe({ type: "longtask", buffered: true }); } catch (_) {}
  // long animation frames, with what took the time (script / style+layout / paint); only when a test asks (it adds work)
  T.loaf = [];
  if (CFG.loaf) try { new PerformanceObserver(l => { for (const e of l.getEntries()) T.loaf.push([e.startTime, e.duration, e.renderStart ? e.renderStart - e.startTime : 0, e.styleAndLayoutStart && e.renderStart ? e.styleAndLayoutStart - e.renderStart : 0, (e.scripts || []).map(s => [s.invoker || s.name, Math.round(s.duration), (s.sourceFunctionName || "") + "@" + (s.sourceCharPosition ?? "")]).slice(0, 4)]); }).observe({ type: "long-animation-frame", buffered: false }); } catch (_) {}
})();
