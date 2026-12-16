#!/usr/bin/env python3
"""Audio probe 1 (Audio & MIDI commission, Release A1): tests for probe/index.html.

Run:  python3 tests/probe_test.py            (all)
      python3 tests/probe_test.py p3 p8      (only tests whose name starts with these)
      python3 tests/probe_test.py --shots    (also write screenshots to tests/reports/audio-midi/probe/)
Needs python playwright and Google Chrome at /usr/bin/google-chrome (or CHROME=path).
The interface, the browsers' real limits and MIDI hardware are stood in for by fakes: a pass here does not prove
what a real Apollo, Firefox or Safari will do. That is what the probe itself is for.
"""
import json, os, re, socket, sys, threading, time, traceback
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "tests" / "reports" / "audio-midi" / "probe"
CHROME = os.environ.get("CHROME", "/usr/bin/google-chrome")
ARGS = ["--autoplay-policy=no-user-gesture-required", "--use-fake-ui-for-media-stream", "--use-fake-device-for-media-stream"]
SHOTS = "--shots" in sys.argv

# A stand-in interface. cfg: {delivers: channels the "browser" passes on, offers: channels the device claims,
# tone: 1-based channel carrying a tone (0 = none), refuse: error name for every request, label: device name}
FAKE = r"""
(() => {
  const cfg = window.__FAKE; if (!cfg) return;
  let src = null;
  // Chrome folds a page-made stream down to stereo before it reaches createMediaStreamSource, so the stream only
  // carries the track; the channels themselves are made inside the page's own engine, where the probe's counter
  // and meters read them exactly as they would read a real interface's.
  function rig(n) {
    src = src || new AudioContext();
    if (cfg.realStream) {      // a genuine page-made multichannel stream, left to Chrome's own hand-over (no stand-in source)
      const merger = src.createChannelMerger(n), dest = new MediaStreamAudioDestinationNode(src, { channelCount: n, channelCountMode: "explicit", channelInterpretation: "discrete" });
      const o = src.createOscillator(), g = src.createGain(); g.gain.value = 0.25; o.connect(g); g.connect(merger, 0, cfg.tone - 1); o.start();
      const fl = src.createConstantSource(); fl.offset.value = 0.00001; fl.start(); for (let c = 0; c < n; c++) fl.connect(merger, 0, c);
      merger.connect(dest); src.resume(); return dest.stream;
    }
    const dest = src.createMediaStreamDestination(); src.resume();
    dest.stream.__n = n; return dest.stream;
  }
  const realSource = AudioContext.prototype.createMediaStreamSource;
  AudioContext.prototype.createMediaStreamSource = function (stream) {
    if (!stream.__n || cfg.dead) return realSource.call(this, stream);      // dead: a stream that never delivers a sample
    if (cfg.lateMs) {       // the device's first audio lands late: a silent stereo stand-in first, then the real channels
      const out = this.createGain(); out.channelCountMode = "max"; out.channelInterpretation = "discrete";
      const stand = this.createChannelMerger(2), z = this.createConstantSource(); z.offset.value = 0; z.connect(stand, 0, 0); z.start(); stand.connect(out);
      const real = this.createChannelMerger(stream.__n), o = this.createOscillator(), g = this.createGain(); g.gain.value = 0.25; o.connect(g); g.connect(real, 0, cfg.tone - 1); o.start();
      setTimeout(() => { stand.disconnect(); real.connect(out); }, cfg.lateMs);
      return out;
    }
    const merger = this.createChannelMerger(stream.__n);
    // a real preamp is never perfectly silent: every channel carries a noise floor around -100 dB (floor: false gives digital silence)
    const idle = this.createConstantSource(); idle.offset.value = cfg.floor === false ? 0 : 0.00001; idle.start();
    for (let c = 0; c < (cfg.floor === false ? 1 : stream.__n); c++) idle.connect(merger, 0, c);
    if (cfg.tone && cfg.tone <= stream.__n) { const o = this.createOscillator(), g = this.createGain(); g.gain.value = 0.25; o.frequency.value = 330; o.connect(g); g.connect(merger, 0, cfg.tone - 1); o.start(); }
    return merger;
  };
  const err = (name, constraint) => { const e = new DOMException("fake", name); if (constraint) e.constraint = constraint; return e; };
  window.__fakeCalls = []; window.__fakeTracks = [];
  if (cfg.trackSays) window.MediaStreamTrackProcessor = function () {      // a track reader that carries cfg.trackSays channels, tone on cfg.trackTone
    const frame = () => ({ numberOfChannels: cfg.trackSays, numberOfFrames: 480, format: "f32-planar", close() {},
      copyTo(dest, o) { dest.fill(o.planeIndex === (cfg.trackTone || 1) - 1 ? 0.25 : 0.00001); } });
    this.readable = { getReader: () => ({ read: () => new Promise(r => setTimeout(() => r({ value: frame(), done: false }), 10)), cancel() {} }) };
  };
  else if (!cfg.realStream) window.MediaStreamTrackProcessor = undefined;
  navigator.mediaDevices.getUserMedia = async c => {
    const cc = c && c.audio && c.audio.channelCount; window.__fakeCalls.push(JSON.parse(JSON.stringify(c)));
    if (cfg.refuse) throw err(cfg.refuse);
    let n = cfg.delivers;
    if (cc && cc.exact != null) { if (cc.exact > cfg.delivers) throw err("OverconstrainedError", "channelCount"); n = cc.exact; }
    else if (cc && cc.ideal != null) n = Math.min(cfg.delivers, cc.ideal);
    const stream = rig(n), track = stream.getAudioTracks()[0];
    Object.defineProperty(track, "label", { value: cfg.label || "Apollo Twin X (fake)" });
    track.getSettings = () => ({ channelCount: n, sampleRate: 48000, sampleSize: 16, latency: 0.01, echoCancellation: !!cfg.processing, noiseSuppression: false, autoGainControl: false, deviceId: "apollo" });
    track.getCapabilities = () => ({ channelCount: { min: 1, max: cfg.offers || cfg.delivers }, sampleRate: { min: 44100, max: 192000 } });
    window.__fakeTracks.push(track);
    return stream;
  };
  navigator.mediaDevices.enumerateDevices = async () => [
    ...(cfg.defaultDouble ? [{ kind: "audioinput", deviceId: "default", label: "Default - Apollo Twin X (fake)", groupId: "g1" }] : []),
    { kind: "audioinput", deviceId: "apollo", label: cfg.label || "Apollo Twin X (fake)", groupId: "g1" },
    { kind: "audiooutput", deviceId: "apollo-out", label: "Apollo Twin X out (fake)", groupId: "g1" },
    { kind: "audiooutput", deviceId: "spk", label: "MacBook Pro Speakers (fake)", groupId: "g2" }
  ];
  if (cfg.midi === "none") { try { delete Navigator.prototype.requestMIDIAccess; } catch (_) {} navigator.requestMIDIAccess = undefined; }
  if (cfg.midi === "two") {
    const mk = (id, name, manufacturer) => ({ id, name, manufacturer, state: "connected", connection: "open", type: "input", onmidimessage: null });
    const ins = new Map([["a", mk("a", "MPK49 (fake)", "Akai")], ["b", mk("b", "Sub 37 (fake)", "Moog")]]);
    const outs = new Map([["o", { id: "o", name: "Sub 37 (fake)", manufacturer: "Moog", state: "connected", type: "output" }]]);
    window.__fakeMidi = { inputs: ins, outputs: outs, sysexEnabled: false, onstatechange: null };
    navigator.requestMIDIAccess = async () => window.__fakeMidi;
  }
})();
"""


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def end_headers(self):
        self.send_header("Cache-Control", "no-cache")
        # the same isolation headers the live site sends (netlify.toml)
        self.send_header("Cross-Origin-Opener-Policy", "same-origin"); self.send_header("Cross-Origin-Embedder-Policy", "require-corp"); self.send_header("Cross-Origin-Resource-Policy", "same-origin")
        super().end_headers()


class Server:
    def __init__(self, directory):
        s = socket.socket(); s.bind(("127.0.0.1", 0)); self.port = s.getsockname()[1]; s.close()
        self.httpd = ThreadingHTTPServer(("127.0.0.1", self.port), partial(Quiet, directory=str(directory)))
        threading.Thread(target=self.httpd.serve_forever, daemon=True).start()
        self.url = f"http://127.0.0.1:{self.port}/probe/"
    def stop(self): self.httpd.shutdown(); self.httpd.server_close()


class Fail(Exception): pass
def check(cond, msg):
    if not cond: raise Fail(msg)


class Probe:
    def __init__(self, br, url, fake=None, viewport=(1366, 900), scheme="dark", clipboard=False):
        self.ctx = br.new_context(viewport={"width": viewport[0], "height": viewport[1]}, color_scheme=scheme, accept_downloads=True,
                                  permissions=["clipboard-read", "clipboard-write"] if clipboard else [])
        if fake is not None:
            self.ctx.add_init_script(f"window.__FAKE={json.dumps(fake)};"); self.ctx.add_init_script(FAKE)
        self.errors, self.dialogs = [], []
        self.page = self.ctx.new_page()
        self.page.on("console", lambda m: self.errors.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)
        self.page.on("pageerror", lambda e: self.errors.append(f"pageerror: {e}"))
        self.page.on("dialog", lambda d: (self.dialogs.append(d.message), d.dismiss()))
        self.page.goto(url); self.page.wait_for_selector("#startBtn")
    def js(self, code, arg=None): return self.page.evaluate(code, arg)
    def start(self, wait_listen=True):
        self.page.click("#startBtn")
        self.page.wait_for_selector("#againBtn:not([hidden]):not([disabled])", timeout=30000)
        if wait_listen:
            self.page.wait_for_function("document.querySelectorAll('#chans .ch').length>0", timeout=10000); self.page.wait_for_timeout(900)
    def report(self): return self.js("window.__probe.report()")
    def clean(self): check(not self.errors, f"console errors: {self.errors}"); check(not self.dialogs, f"browser pop-ups: {self.dialogs}")
    def close(self):
        try: self.ctx.close()
        except Exception: pass


TESTS = []
def test(name):
    def deco(fn): TESTS.append((name, fn)); return fn
    return deco


@test("p1.loads_quiet_and_closed")
def p1(br, srv):
    p = Probe(br, srv.url)
    try:
        p.page.wait_for_timeout(500); p.clean()
        hidden = p.js("['listenSection','midiSection','reportSection','againBtn'].map(i=>document.getElementById(i).hidden)")
        check(all(hidden), f"steps 2-4 should be hidden before Start: {hidden}")
        fonts = p.js("document.fonts.ready.then(()=>[document.fonts.check('16px \"G Outfit\"'),document.fonts.check('40px \"G Poiret\"')])")
        check(all(fonts), f"family fonts not loaded: {fonts}")
        check(p.js("getComputedStyle(document.body,'::before').backgroundImage").startswith("url("), "number-diamond trace missing")
        calls = p.js("performance.getEntriesByType('resource').map(r=>r.name).filter(n=>!n.startsWith(location.origin))")
        check(not calls, f"the page fetched from another site: {calls}")
        return "page opens with no errors or pop-ups, steps 2-4 closed, family fonts and trace present, nothing fetched from elsewhere"
    finally: p.close()


@test("p2.chrome_fake_microphone_end_to_end")
def p2(br, srv):
    p = Probe(br, srv.url)
    try:
        p.start(); p.clean(); r = p.report()
        check(re.search(r"Inputs \([1-9]", r), "no inputs in the report")
        check(re.search(r"Asked for every channel: \d+ channels? arrived", r), "arriving channels were not counted")
        check("channel counter: audio thread" in r, "audio-thread counter not used")
        check("isolated page yes" in r, "the test server should send the live site's isolation headers")
        check(re.search(r"read straight from the track: \d", r), "Chrome should also read the count straight from the track")
        check(p.js("document.getElementById('report').value.length") > 400, "report box is empty")
        rows = p.js("document.querySelectorAll('#chans .ch').length"); check(rows >= 1, "no channel meters")
        return f"Chrome's own fake microphone: devices listed, {rows} channel(s) counted on the audio thread, report written"
    finally: p.close()


@test("p3.eight_channels_tone_on_4_only")
def p3(br, srv):
    p = Probe(br, srv.url, fake={"delivers": 8, "offers": 8, "tone": 4})
    try:
        p.start(); p.page.wait_for_timeout(600); p.clean(); r = p.report()
        check("Asked for every channel: 8 channels arrived" in r, "8 channels not reported:\n" + r[900:2600])
        check("Asked the way the Shmung Machine asks today (2 channels): 2 channels arrived" in r, "today's 2-channel request not reported")
        l = p.js("window.__probe.state.listen")
        check(l["channels"] == 8, f"listening on {l['channels']} channels, expected 8")
        loud = l["loudest"]; check(loud[3] > 0.1, f"channel 4 tone not seen: {loud}")
        check(all(0 < v < 0.0001 for i, v in enumerate(loud) if i != 3), f"tone leaked into another channel, or the noise floor was lost: {loud}")
        check("loudest engine channel: 4" in r, "report does not name channel 4")
        check(sum("loudest peak -100.0 dB" in ln for ln in r.splitlines() if ln.strip().startswith("engine channel ")) == 7, "seven channels should read as a quiet live floor near -100 dB")
        top = p.js("[...document.querySelectorAll('#chans .ch')].map(e=>e.classList.contains('top'))")
        check(top == [False, False, False, True, False, False, False, False], f"wrong meter highlighted: {top}")
        asks = p.js("window.__fakeCalls.map(c=>c.audio)")
        check(all(a["echoCancellation"] is False and a["noiseSuppression"] is False and a["autoGainControl"] is False for a in asks), "a request left browser processing on")
        return "8-channel fake: all 8 counted, tone on channel 4 arrives only as channel 4, report and meter both say 4, every request asks for processing off"
    finally: p.close()


@test("p4.browser_caps_at_two_of_eighteen")
def p4(br, srv):
    p = Probe(br, srv.url, fake={"delivers": 2, "offers": 18, "tone": 4, "processing": True})
    try:
        p.start(); p.clean(); r = p.report()
        check("Asked for every channel: 2 channels arrived" in r, "should report 2 arriving")
        check("device offers: channels 1-18" in r, "device's 18 not reported")
        check(re.search(r"Asked for exactly 18 channels: refused\. OverconstrainedError \(channelCount\)", r), "the exact-18 retry and its refusal are not in the report")
        check("echo cancellation on" in r, "processing left on by the browser was not reported")
        note = p.js("document.getElementById('listenNote').textContent")
        check("offers 18" in note and "passing on 2" in note, f"plain warning missing: {note!r}")
        found = p.js("document.querySelector('#found .more').textContent")
        check("the device offers 18" in found and "echoCancellation" in found, f"found line incomplete: {found!r}")
        check("Asked the way the Shmung Machine asks today" not in r and "Today's 2-channel request not repeated" in r, "with 2 or fewer channels today's request is not repeated, and the report says so")
        check("every engine channel stayed silent" not in r and "engine channel 1: loudest peak -100.0 dB" in r, "channels 1-2 should show a quiet live floor")
        return "2-of-18 fake: says 2 arrive, the device offers 18, the exact-18 request was refused, processing still on, and warns plainly on the page"
    finally: p.close()


@test("p5.microphone_refused")
def p5(br, srv):
    p = Probe(br, srv.url, fake={"delivers": 2, "refuse": "NotAllowedError"})
    try:
        p.start(wait_listen=False); p.clean()
        s = p.js("document.getElementById('status').textContent")
        check("didn't allow the microphone" in s and "Look again" in s, f"refusal wording: {s!r}")
        check(p.js("document.getElementById('listenSection').hidden") and not p.js("document.getElementById('reportSection').hidden"), "after a refusal: Listen stays closed, the report opens")
        r = p.js("document.getElementById('report').value")
        check("Microphone not opened: NotAllowedError" in r and "What this browser offers" in r, "report should still describe the browser")
        return "refusal: plain message with the next step, no pop-up, report still written"
    finally: p.close()


@test("p6.no_microphone_found")
def p6(br, srv):
    p = Probe(br, srv.url, fake={"delivers": 2, "refuse": "NotFoundError"})
    try:
        p.start(wait_listen=False); p.clean()
        check("no audio input" in p.js("document.getElementById('status').textContent"), "no-input wording missing")
        return "no input: says so and how to retry"
    finally: p.close()


@test("p7.midi_two_controllers")
def p7(br, srv):
    p = Probe(br, srv.url, fake={"delivers": 2, "midi": "two"})
    try:
        p.start(); p.page.click("#midiBtn"); p.page.wait_for_selector("#midiList li")
        p.js("(()=>{const i=window.__fakeMidi.inputs.get('a');i.onmidimessage({data:new Uint8Array([0x92,60,100])});i.onmidimessage({data:new Uint8Array([0xB2,74,10])});i.onmidimessage({data:new Uint8Array([0xF8])});})()")
        p.page.wait_for_timeout(700); p.clean(); r = p.report()
        check("MPK49 (fake) (Akai) · connected · 3 messages · clock, controller, note · MIDI channel 3" in r, "MIDI activity line wrong:\n" + r[r.find("MIDI"):][:500])
        check("Sub 37 (fake) (Moog) · connected · nothing received yet" in r, "silent controller not listed")
        check("outputs (1)" in r, "MIDI output not listed")
        check(p.js("document.querySelectorAll('#midiList li').length") == 3, "page should list 2 inputs and 1 output")
        return "MIDI fake: two inputs and one output listed; messages counted by kind and MIDI channel per controller"
    finally: p.close()


@test("p20.light_test_and_controller_map")
def p20(br, srv):
    p = Probe(br, srv.url, fake={"delivers": 2, "midi": "two"})
    try:
        p.start(); p.page.click("#midiBtn"); p.page.wait_for_selector("#lightRow button")
        p.js("window.__sent=[];window.__fakeMidi.outputs.forEach(o=>{o.send=d=>window.__sent.push([o.name,[...d]])})")
        p.page.click("#lightRow button"); sent = p.js("window.__sent")
        check(len(sent) == 17 and sent[0][1] == [0x90, 36, 127] and sent[15][1] == [0x90, 63, 122] and sent[16][1] == [0xB0, 85, 127], f"light messages wrong: {sent[:3]} ... {len(sent)}")
        p.page.click("#lightYes"); sent = p.js("window.__sent")
        check(len(sent) == 34 and all(m[1][2] == 0 for m in sent[17:]), "lights were not switched off after the answer")
        p.js("window.__fakeMidi.inputs.get('a').onmidimessage({data:new Uint8Array([0x90,36,90])})")
        p.page.fill("#presetInput", "1 LiveLite"); p.page.click("#mapStart")
        p.js("(()=>{const i=window.__fakeMidi.inputs.get('a'),s=a=>i.onmidimessage({data:new Uint8Array(a)});s([0x99,36,100]);s([0x89,36,0]);s([0x99,38,80]);s([0x99,36,60]);s([0xFE]);s([0xF8]);})()")
        p.page.click("#mapNext"); p.page.click("#mapSkip")
        p.js("(()=>{const i=window.__fakeMidi.inputs.get('a'),s=a=>i.onmidimessage({data:new Uint8Array(a)});s([0xB0,71,1]);s([0xB0,71,127]);s([0xB0,72,64]);s([0xFA]);})()")
        for _ in range(11): p.page.click("#mapNext")
        p.clean(); r = p.report(); part = r[r.find("Light test"):r.find("Detail for Claude")]
        for want in ["(fake): pads lit", "MPK49 preset: 1 LiveLite", "1) note 36 ch 10 (hit at 100) · MPK49 (fake)", "2) note 38 ch 10 (hit at 80)",
                     "for bank B, hit pads 1 to 4 in order, then go back to bank A. (skipped)", "1) controller 71 ch 1 (first 1, range 1 to 127, 2x)", "2) controller 72 ch 1", "3) start ·", "nothing heard"]:
            check(want in part, f"report lacks: {want}\n{part[:1500]}")
        check("note 36 ch 1 " not in part and "active sensing" not in part and "clock" not in part, "the map kept a note played before it started, or clock / active sensing")
        check("Map finished" in p.js("document.getElementById('mapPrompt').textContent") and not p.js("document.getElementById('mapStart').hidden"), "the map did not finish cleanly")
        return "lights: 16 pads and Play sent to the chosen output, switched off after the answer; map: controls listed in played order per step, releases, clock and active sensing left out, skip and preset recorded"
    finally: p.close()


@test("p8.midi_not_offered")
def p8(br, srv):
    p = Probe(br, srv.url, fake={"delivers": 2, "midi": "none"})
    try:
        p.start(); p.page.click("#midiBtn"); p.page.wait_for_timeout(300); p.clean()
        check("no MIDI for web pages" in p.js("document.getElementById('midiStatus').textContent"), "no-MIDI wording missing")
        r = p.report(); check("not offered by this browser" in r and "MIDI no" in r, "report should say MIDI is not offered")
        return "no MIDI (as in Safari): said plainly on the page and in the report"
    finally: p.close()


@test("p9.copy_and_download")
def p9(br, srv):
    p = Probe(br, srv.url, fake={"delivers": 8, "offers": 8, "tone": 4}, clipboard=True)
    try:
        p.start(); p.page.fill("#noteInput", "C414 on input 4"); p.page.wait_for_timeout(600)
        p.page.click("#copyBtn"); p.page.wait_for_timeout(300)
        check("Copied" in p.js("document.getElementById('copyStatus').textContent"), "no copy confirmation")
        clip = p.js("navigator.clipboard.readText()")
        check(clip.startswith("Shmung Machine · Audio probe 1") and "Note: C414 on input 4" in clip, "clipboard does not hold the report with the note")
        check(json.loads(clip.split("Detail for Claude\n", 1)[1])["inputs"][0]["asks"][0]["measured"] == 8, "detail block is not valid or lacks the count")
        with p.page.expect_download() as d: p.page.click("#saveBtn")
        name = d.value.suggested_filename
        check(re.fullmatch(r"shmung-audio-probe-chrome-\d{8}-\d{4}\.txt", name), f"file name: {name}")
        body = Path(d.value.path()).read_text()
        check("Asked for every channel: 8 channels arrived" in body, "downloaded file lacks the result")
        check('"deviceId":' not in clip and '"groupId":' not in clip and '"apollo"' not in clip and '"g1"' not in clip, "device identifiers should not be in the report")
        p.clean()
        return f"Copy puts the whole report (with the note) on the clipboard; Download saves {name}; no device identifiers in it"
    finally: p.close()


@test("p10.input_stops_on_its_own")
def p10(br, srv):
    p = Probe(br, srv.url, fake={"delivers": 2, "offers": 2, "tone": 1})
    try:
        p.start(); p.js("window.__fakeTracks[window.__fakeTracks.length-1].dispatchEvent(new Event('ended'))"); p.page.wait_for_timeout(700)
        check("has stopped" in p.js("document.getElementById('listenLine').textContent"), "page does not say the input stopped")
        r = p.report(); check("stopped on its own" in r, "report does not record the input stopping")
        p.clean(); return "input ending (interface dropping out): shown on the page and recorded in the report with its time"
    finally: p.close()


@test("p11.look_again_and_makes_no_sound")
def p11(br, srv):
    p = Probe(br, srv.url, fake={"delivers": 8, "offers": 8, "tone": 4})
    try:
        p.js("""(()=>{const c=AudioNode.prototype.connect;window.__toOut=[];AudioNode.prototype.connect=function(d,...a){if(d instanceof AudioDestinationNode)window.__toOut.push(this instanceof GainNode?this.gain.value:'direct');return c.call(this,d,...a);};})()""")
        p.start(); p.page.click("#againBtn"); p.page.wait_for_selector("#againBtn:not([disabled])", timeout=30000); p.page.wait_for_timeout(900); p.clean()
        check(p.js("window.__probe.state.sweep.length") == 1, "Look again should replace the list, not add to it")
        out = p.js("window.__toOut"); check(out == [0], f"only one silent (gain 0) connection may reach the speakers: {out}")
        livecount = p.js("window.__fakeTracks.filter(t=>t.readyState==='live').length")
        check(livecount == 1, f"{livecount} inputs left open; only the one being listened to should be")
        return "Look again re-runs cleanly; the only path to the speakers is at zero volume; earlier inputs are closed"
    finally: p.close()


@test("p13.stream_that_never_delivers")
def p13(br, srv):
    p = Probe(br, srv.url, fake={"delivers": 18, "offers": 18, "dead": True})
    try:
        p.page.click("#startBtn"); p.page.wait_for_selector("#againBtn:not([hidden]):not([disabled])", timeout=40000); p.page.wait_for_timeout(600); p.clean(); r = p.report()
        check("channels arrived" not in r and "channel arrived" not in r, "a stream with no audio must never be reported as channels arrived:\n" + r[r.find("Inputs"):][:500])
        check("Asked for every channel: no audio arrived" in r, "should say no audio arrived")
        found = p.js("document.querySelector('#found .got').textContent + ' / ' + document.querySelector('#found .more').textContent")
        check("delivered" not in found and "no audio arrived" in found and "the browser says 18, unconfirmed" in found, f"page line: {found!r}")
        line = p.js("document.getElementById('listenLine').textContent"); check("delivered" not in line, f"listen line claims delivery: {line!r}")
        check("may be a stand-in" in r, "listening section should flag the stand-in")
        return "a stream that never delivers: nowhere called 'arrived' or 'delivered'; says no audio arrived and that the browser's 18 is unconfirmed"
    finally: p.close()


@test("p14.first_audio_lands_late")
def p14(br, srv):
    p = Probe(br, srv.url, fake={"delivers": 8, "offers": 8, "tone": 4, "lateMs": 900})
    try:
        p.start(); p.page.wait_for_timeout(1500); p.clean(); r = p.report()
        check("Asked for every channel: 8 channels arrived" in r, "late audio: the early stereo stand-in was counted instead of the real 8:\n" + r[r.find("Inputs"):][:400])
        l = p.js("window.__probe.state.listen"); check(l["channels"] == 8 and l["heard"] and l["loudest"][3] > 0.1, f"listening did not follow the real channels: {l}")
        check(p.js("document.querySelectorAll('#chans .ch').length") == 8, "meters should grow to 8")
        return "audio that lands 0.9 s late behind a silent stereo stand-in: still counted as 8, meters follow"
    finally: p.close()


@test("p15.counter_reports_one_when_given_one")
def p15(br, srv):
    p = Probe(br, srv.url, fake={"delivers": 1, "offers": 1, "tone": 1})
    try:
        p.start(); p.clean(); r = p.report()
        check("Asked for every channel: 1 channel arrived" in r, "a 1-channel input must not be counted as 2")
        return "the counter reports 1 when the engine is handed 1 (a real 1-channel stream in Chrome is copied to 2: see p19 for the real hand-over)"
    finally: p.close()


@test("p16.track_disagrees_with_the_engine")
def p16(br, srv):
    p = Probe(br, srv.url, fake={"delivers": 2, "offers": 18, "tone": 1, "trackSays": 18})
    try:
        p.start(); p.clean(); r = p.report()
        check("2 channels arrived · browser says 2 · read straight from the track: 18" in r, "the track's own count is not reported beside the engine's:\n" + r[r.find("Inputs"):][:400])
        check("track carries 18; engine receives 2" in p.js("document.querySelector('#found .got').textContent"), "page headline should show the disagreement")
        check("Asked the way the Shmung Machine asks today" in r, "with more than 2 on the track, today's request should be tried too")
        return "when the track carries 18 but the engine receives 2, both numbers are reported side by side"
    finally: p.close()


@test("p18.track_carries_more_than_the_engine_gets")
def p18(br, srv):
    p = Probe(br, srv.url, fake={"delivers": 2, "offers": 18, "tone": 1, "trackSays": 18, "trackTone": 4})
    try:
        p.start(); p.page.wait_for_timeout(1200); p.clean(); r = p.report()
        check(p.js("document.querySelectorAll('#chans .ch').length") == 18, "meters should show the track's 18 channels")
        top = p.js("[...document.querySelectorAll('#chans .ch')].findIndex(e=>e.classList.contains('top'))"); check(top == 3, f"meter 4 should be the loud one, got {top + 1}")
        line = p.js("document.getElementById('listenLine').textContent + ' / ' + document.getElementById('listenNote').textContent")
        check("the track carries 18 channels; the audio engine receives 2" in line and "isn't passing that input on" not in line and "first 2" in line, f"page wording: {line!r}")
        check("read straight from the track: 18 channels" in r and "loudest track channel: 4" in r and "track channel 4: loudest peak -12.0 dB" in r, "report lacks the track's per-channel levels:\n" + r[r.find("Listening"):][:700])
        check("audio engine: 2 channels arriving" in r and "loudest engine channel: 1" in r, "engine's own numbers should still be reported")
        return "track carries 18, engine gets 2: the meters and the report show all 18 from the track and name channel 4; the page no longer says the input isn't passed on"
    finally: p.close()


@test("p19.chromes_real_hand_over_of_an_8_channel_stream")
def p19(br, srv):
    p = Probe(br, srv.url, fake={"delivers": 8, "offers": 8, "tone": 4, "realStream": True})
    try:
        p.start(); p.page.wait_for_timeout(1500); p.clean(); r = p.report()
        m = re.search(r"Asked for every channel: (\d+) channels? arrived · browser says 8 · read straight from the track: (\d+)", r)
        check(m, "no counted line:\n" + r[r.find("Inputs"):][:500])
        eng, trk = int(m.group(1)), int(m.group(2))
        check(trk == 8, f"Chrome's own track reader should see all 8 channels, saw {trk}")
        if eng < 8:
            check("loudest track channel: 4" in r, "with the engine folded down, the track's levels must still find channel 4:\n" + r[r.find("Listening"):][:900])
            check(p.js("document.querySelectorAll('#chans .ch').length") == 8, "meters should show the track's 8")
        else: check("loudest engine channel: 4" in r, "channel 4 not found")
        return f"no stand-ins: a real 8-channel stream in Chrome {br.version.split('.')[0]} reaches the engine as {eng} and the track reader as {trk}; channel 4 is found either way"
    finally: p.close()


@test("p17.default_double_not_opened")
def p17(br, srv):
    p = Probe(br, srv.url, fake={"delivers": 2, "offers": 2, "tone": 1, "defaultDouble": True})
    try:
        p.start(); p.clean(); r = p.report()
        check(p.js("window.__probe.state.sweep.length") == 1 and "not opened separately" in r and "Default - Apollo" in r, "the Default double should be listed but not opened")
        n = p.js("window.__fakeCalls.length"); check(n <= 3, f"too many opens of the interface: {n}")
        return f"the browser's 'Default' double is named but not opened; the interface was opened {n} times in all"
    finally: p.close()


@test("p12.phone_and_laptop_layout")
def p12(br, srv):
    notes = []
    for (w, h, scheme) in [(390, 844, "dark"), (390, 844, "light"), (1366, 900, "dark"), (1366, 900, "light")]:
        p = Probe(br, srv.url, fake={"delivers": 8, "offers": 18, "tone": 4, "midi": "two"}, viewport=(w, h), scheme=scheme)
        try:
            p.start(); p.page.click("#midiBtn"); p.page.wait_for_selector("#midiList li"); p.page.wait_for_timeout(500); p.clean()
            over = p.js("document.documentElement.scrollWidth-document.documentElement.clientWidth"); check(over <= 0, f"{w}px {scheme}: page scrolls sideways by {over}px")
            small = p.js("[...document.querySelectorAll('main *')].filter(e=>e.children.length===0&&e.textContent.trim()&&parseFloat(getComputedStyle(e).fontSize)<12).length")
            check(small == 0, f"{w}px: {small} pieces of text under 12 px")
            short = p.js("[...document.querySelectorAll('button:not([hidden])')].filter(b=>b.offsetParent&&b.getBoundingClientRect().height<44).length")
            check(short == 0, f"{w}px: {short} buttons under 44 px tall")
            if SHOTS:
                OUT.mkdir(parents=True, exist_ok=True); p.page.screenshot(path=str(OUT / f"probe-{w}-{scheme}.png"), full_page=True)
            notes.append(f"{w}px {scheme}")
        finally: p.close()
    return "no sideways scroll, no text under 12 px, buttons 44 px or taller at " + ", ".join(notes)


def main():
    want = [a for a in sys.argv[1:] if not a.startswith("--")]
    srv = Server(ROOT); results = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(executable_path=CHROME, headless=True, args=ARGS)
        for name, fn in TESTS:
            if want and not any(name.startswith(w) for w in want): continue
            t = time.time()
            try: results.append((name, "PASS", fn(br, srv), time.time() - t))
            except Fail as e: results.append((name, "FAIL", str(e), time.time() - t))
            except Exception as e: results.append((name, "ERROR", f"{e}\n{traceback.format_exc(limit=3)}", time.time() - t))
            print(f"{results[-1][1]:5} {name}  {results[-1][2]}", flush=True)
        ver = br.version; br.close()
    srv.stop()
    passed = sum(r[1] == "PASS" for r in results)
    print(f"\n{passed}/{len(results)} passed (Chrome {ver})")
    if not want:
        OUT.mkdir(parents=True, exist_ok=True)
        lines = ["# Audio probe 1: test results", "", f"{time.strftime('%Y-%m-%d %H:%M')} · Chrome {ver} (headless, fake devices) · **{passed}/{len(results)} passed**", "",
                 "Fakes stand in for the interface, the browser's channel limit and MIDI hardware. A pass here does not prove what a real Apollo, Firefox or Safari will do.", "",
                 "| test | result | what it showed |", "|---|---|---|"]
        lines += [f"| {n} | {s} | {d.splitlines()[0].replace('|', '/')} |" for n, s, d, _ in results]
        (OUT / "RESULTS.md").write_text("\n".join(lines) + "\n")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
