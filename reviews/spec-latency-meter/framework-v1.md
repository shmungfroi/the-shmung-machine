# Latency meter — framework v1 (step 1 of the low-latency engine)

Drafted 8 Dec 2026 by Claude (Sonnet, chat; no agents used). **Status: WAITING FOR JUSTIN. Nothing is built.**

```
STEP 1 · Shmung Machine EXP 0.3.41 Meter (proposed) · 8 Dec 2026
Read: CLAUDE.md ✓ REVIEWS.md ✓ USAGE.md ✓ review LOG ✓ (last entry D25) · Gate: framework, waiting for approval · Approved by: not yet
Routing (proposed): build Opus · panel layout Fable · independent check fresh Fable agent · unavailable: none known (this chat can't start agents; the build runs in a session that can)
Open questions touching this step: Q2 (Return level, not related), L1–L7 below
```

## 1. Aim

Give Justin, and every later step (2 audio-thread pad engine, 3 MIDI fast path, 4 synth and keys, 5 live input), **one honest, repeatable number for "how long from touch to sound"**, per input path. Step 1 changes nothing about how the machine sounds or feels. It only measures. Its job is a **baseline**, so steps 2–5 can prove they made it better (or didn't).

## 2. What exists today (found in the code, EXP 0.3.40)

- A fold on the Pads page, "Latency details", with three readouts:
  - **Browser audio** = the browser's own `baseLatency + outputLatency` guess. Shows "not reported" when the browser gives nothing. Safari/iPhone may well give nothing for the output part (to verify).
  - **Input event** = time between the operating system stamping the tap and our code seeing it.
  - **Shmung hit** = how long our own code took to set up the sound.
- Only the **on-screen pads** feed it. MIDI, computer keyboard, the synth keys and the sampling keyboard do not.
- The audio engine is opened with the browser's smallest-buffer setting ("interactive"). A hit starts "now" (current audio time), so the floor is the browser's audio block plus the device's output delay.
- `netlify.toml` turns on cross-origin isolation (more precise timers). **GitHub Pages, the backup link, can't send those headers**, so timers there are coarser. The meter must say which one it is running on, so numbers from the two links aren't compared as if equal.

**What it can't tell you:** none of the three numbers is the real total. The browser's guess can be wrong (Bluetooth especially), and nothing here hears the actual sound. Closing that gap needs a loopback test (L3).

## 3. Scope

**In**
1. Extend the existing fold into a proper meter (same place, same folded-by-default look). No new page.
2. Measure per path, each with the same three parts (input delay, our processing, browser audio estimate): **on-screen pads, computer keyboard, MIDI (pads and keys), synth keys, sampling keys**.
3. Rolling statistics over the last 50 hits per path: **median, slowest 5% (95th percentile), worst**. One number flattering on a good day is no use; the slow ones are what a drummer feels.
4. **Copy report** button: one block of plain text (version, link host, isolated yes/no, device and browser, audio settings, the stats per path) Justin can paste to me or ChatGPT. He doesn't need to read it.
5. Show timer precision and whether the page is cross-origin isolated.
6. A loopback **Tap test** (L3), if approved: a manual button, never running during play.

**Out (reported, not fixed)**
- Any change to the audio engine, buffer size, scheduling, MIDI handling, Daybreak, the sequencer, looks, or the default views. Steps 2–5 do those.
- Live-input round trip (step 5) beyond what Tap test gives.
- Any visual change outside the fold.

**Rule the build must meet:** the meter must not add measurable delay or any dropped or late hit (checked by the existing timing tests, section 5).

## 4. Decisions needed (numbered; my recommendation first)

| # | Question | Recommendation |
|---|---|---|
| L1 | Where does the meter live? | Extend the existing fold on the Pads page; the same readout is reused by the other paths. No new tab. |
| L2 | Which paths in step 1? | Pads, computer keyboard, MIDI, synth keys, sampling keys. Live input is step 5. |
| L3 | Add the **Tap test** (machine plays a click, listens on the microphone, reports the real round trip)? | Yes, as a separate manual button. It's the only way to get a true figure, and the one part that needs a real device. Needs microphone permission, and it measures speaker-to-mic, so it includes the mic's own delay: labelled as a round trip, not "pad latency". Say no if you'd rather keep this step purely software. |
| L4 | Statistics and report | Median, slowest 5%, worst, last 50 hits, plus Copy report. |
| L5 | Visibility | Stays folded by default, same as today, so nothing changes for students. |
| L6 | Targets ("good" numbers) | Set **after** the baseline, not before. I won't guess a figure for an iPhone or Bluetooth until we've measured one. |
| L7 | Baseline devices | I measure on desktop Chrome (a self-check, simulated, not your hardware). You open the meter once on your iPhone 15 Pro Max and your laptop (wired and, if you like, Bluetooth), tap Copy report, and paste it to me. Real-device numbers then go in the log next to mine. |

## 5. Test plan

New tests added to `tests/run.py` (suite is 37 now; a2 is the known flaky one):

| test | passes when |
|---|---|
| m1 pads | 20 pad hits fill the pad stats; the three parts are numbers, processing under a few ms |
| m2 MIDI | the test kit's fake MIDI keyboard hits fill the MIDI stats (this path reports nothing today) |
| m3 keys | computer keyboard, synth and sampling keys each fill their own stats |
| m4 no side effects | the A1 and B3 timing tests: 0 missed, 0 late, meter on and meter off, normal speed and 4× slowdown; cost of the meter per hit measured and reported |
| m5 report | Copy report text contains version, host, isolation flag and stats, and names no student |
| m6 not reported | when the browser gives no output delay, the meter says "not reported" and never shows a made-up number |
| m7 isolation flag | correct on the isolated test server and on a plain one (as GitHub Pages) |
| m8 tap test | (if L3) finds a known test delay injected into a fake round trip |

Then the full suite (all must pass or be named), one independent check (fresh Fable agent given only this spec and the build), and your preview before any "push".

**Not testable by me:** real iPhone and real Bluetooth numbers, and listening. Those come from you (L7).

## 6. Size, routing, order

- Size **M** (USAGE.md: one feature, a full run, one check; ~45 chat steps, Fable check ~150k tokens). L3 on its own would push it towards M+.
- Order: you approve this framework → I write the correction register if any (none expected; this is a new feature) → build on side branch `latency-meter` as **EXP 0.3.41 Meter**, pushed at each milestone → self-check → one independent check → your preview → your "push".
- The build and check need a session that can start agents. This chat can't, so I'd start the build in one, or say so first if not.
- Docs: LOG, USAGE row and Guide line updated in the same step.

## 7. Findings noticed, not acted on

- `netlify.toml`'s comment promises "precise timers" only on the Netlify link; GitHub Pages lacks that.
- The existing "Input event" figure is OS-stamp-to-our-code time, not finger-to-glass, so it can't be summed with the others into a total.
