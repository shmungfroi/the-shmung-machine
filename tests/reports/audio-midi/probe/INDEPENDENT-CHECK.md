# Audio probe 1 (Release A1): independent check

16 Dec 2026. Independent check by an agent that did not build the probe. Report only: nothing was fixed, committed or pushed.

**Verdict: NOT READY.** One Must: the "channels arrived" number can be the browser's stand-in stereo, not a count of what arrived, and the report states it as fact. Everything else is Should or Could.

Checked: `reviews/spec-audio-midi/release-a1-probe.md`, `probe/index.html`, `tests/probe_test.py`, `netlify.toml`, the four screenshots. The root `index.html` was not opened.

## Test run

`python3 tests/probe_test.py` → **12/12 passed** (Chrome 158.0.8127.107, headless, fake devices). The run re-stamped `RESULTS.md` (time and one file name only); I restored it with `git checkout`, so the tree is as I found it apart from this file.

My own experiment (script kept outside the repo, `/tmp/chk/exp.py`): the probe page was fed four stand-in streams in the same Chrome. Results are quoted in the findings.

## Findings

| id | Finding, with evidence | Priority | Suggested change |
|---|---|---|---|
| F1 | **"Arrived" can be a default, not a count (silent wrong number).** The counter takes the largest channel count seen in the first 250 ms after the first non-empty block (`attach()`, lines 237–243). In Chrome the source node hands the counter 2 channels before, and whether or not, any audio has come from the device. Experiment: a stream that never delivers a single sample (made in a suspended engine) was reported as `Asked for every channel: 2 channels arrived · browser says 18`, on the page as "2 channels delivered", and in Listening as "2 channels arriving … every channel stayed silent". So on a real rig, if the interface takes longer than about a quarter of a second to deliver its first block (likely when the sweep opens and closes the same interface three times in a row), the sweep line can say 2 when more are coming. Because the code keeps the maximum, it also over-counts: a 1-channel stream was reported as `2 channels arrived · browser says 1`, with the tone on both channels. "Only channels 1–2" is one of the three answers that decide Release B, so this is the worst case named in the brief. Chrome proven here; Safari is believed to share the same starting behaviour (from memory of WebKit, not verified); Firefox believed not to. The live Listen view does follow later changes (line 416), so it can disagree with the sweep lines for the same input. | **Must** | Do not call a number "arrived" until non-zero samples have been seen, or the count has held steady for a longer window (for example 1 s after the first block). Report the last steady count, not the maximum, and say if it changed. When the count is 2 and every sample was exactly zero, say "no audio arrived; 2 may be the browser's placeholder" rather than "2 channels arrived". Add a test with a never-delivering stream and a late-arriving one. |
| F2 | **Chrome may fold everything to 2 on the one route the probe measures.** Experiment: an 8-channel page-made stream gave `2 channels arrived · browser says 8`. The spec's section 4 admits this for page-made streams and the test fake works around it by patching `createMediaStreamSource` (test lines 37–44). Whether Chrome does the same to a real interface is unknown here. If it does, the probe will truthfully say "2 arrived, browser says 18", but the engineer could wrongly conclude Chrome can't reach channel 4 at all, when another route (reading the track directly, `MediaStreamTrackProcessor`, Chrome only) may carry all channels. | Should | Where the browser has `MediaStreamTrackProcessor`, read one block from the track and report its channel count as a third number ("direct from the track"). At minimum, add a line to "What this browser offers" saying whether that route exists. |
| F3 | **The page says "delivered" when nothing was counted.** `got()` (line 281) falls back to the browser's claim. Experiment with the counter blocked: the report honestly says `arriving channels could not be counted · browser says 2`, but the page line reads "2 channels delivered". Same fallback decides whether the exact-N retry runs (line 293) and which request Listen uses. | Should | On the page, show "browser says N (not counted)" when `measured` is null. Keep `got()` for internal choices only. |
| F4 | **A hang has no message.** `await ctx.resume()` (lines 315, 331, 413) has no time limit. If a browser leaves it pending (possible on iPhone while the audio session is interrupted by the microphone opening), the page stays on "Waiting for you to allow the microphone…" with both buttons disabled. Not a wrong number, but a dead end for a non-coder. | Should | Race `resume()` against a 2 s timer, carry on, and let the existing "could not be counted" path report it. Add the engine state after each wait to the report. |
| F5 | **Owner's first name is hard-coded on a public page**: `Note from Justin:` (line 559; the test at line 256 expects it). Device names can also carry personal names (for example a phone's microphone named after its owner) and go into the report unfiltered. No student names or codes anywhere. | Should | Change to `Note:`. Add one line to the checklist: device names appear in the report as the computer shows them. |
| F6 | **The live site's isolation headers are untested.** `netlify.toml` sets COOP `same-origin` and COEP `require-corp`; the test server sends neither (test lines 77–80), and the report's own line shows `isolated page no`. The counter is loaded from a blob address (line 210). I expect that to work under those headers (same-origin, no content-security policy set), and a failure would be honest ("Channel counter could not start" under Problems, `channel counter: not available`), but F3 then applies on the page. | Should | Serve the test page with the same three headers in one test and assert `isolated page yes` and `channel counter: audio thread`. |
| F7 | **Sweep opens every listed input three times, including duplicates.** Chrome lists "Default - …" as well as the device itself, so the Apollo is opened about six times in a few seconds; any other input (a phone used as a microphone, Bluetooth headset) is opened too, which can chime, switch a headset to call mode, or make the interface click. The spec's section 4 mentions the click only. This rapid open/close also makes F1's late first block more likely. | Should | Skip the `default` and `communications` duplicates in the sweep (list them as "same as …"), and pause briefly between requests. Mention the phone/headset effect in the checklist. |
| F8 | Code names shown to the reader: "browser processing still on: echoCancellation, noiseSuppression" (line 366) and raw error names in status lines (lines 326, 342, 405). The report is the right place for those; the page is not. | Could | Page: "echo cancelling, noise reduction, auto level". Keep the raw names in the report. |
| F9 | Firefox sample-rate mismatch: `createMediaStreamSource` throwing is caught (line 267) and reported honestly as `arriving channels could not be counted (…)`; the page line then shows the browser's claim as "delivered" plus "could not be counted" in the same row (F3). The report does not record the input's rate beside the engine's as the likely cause. | Could | When the granted sample rate differs from the engine rate and counting failed, say so in plain words on that line. |
| F10 | Layout, from the four screenshots: nothing broken, no sideways scroll, light and dark both hold. Clumsy spots: at 390 px the background number-diamond digits sit behind text and collide with the step numeral "1" beside "Look" (reads like "13") and with "Send the report"; at both widths the "Found 1 input and 2 outputs." and MIDI status lines sit hard against the rule below them; a list's bottom rule is followed closely by the section rule (two lines 40 px apart) under Look and MIDI. The report box cuts long lines and scrolls sideways inside itself, which is acceptable. | Could | Fade or drop the trace behind `main` at phone width; add 8–10 px under `.status` before `.found`; drop the last list item's bottom border. |
| F11 | Small: `MAX_ROWS` 32 caps meters but the report loop (line 582) uses the full count, fine. "Today" request uses `{ideal: 2}`; the spec says "the way the app asks today" and I did not open the app to confirm that is what it sends. `iPhone audio session` is set to play-and-record (line 316), which can interrupt music playing on the phone; no sound is made. | Could | Confirm the "today" constraint against the app at build time; note the iPhone interruption in the checklist. |

## Measurement risks asked about: wrong number or honest line?

| Risk | Outcome |
|---|---|
| Late first block from the device (Chrome; Safari believed the same) | **Silent wrong number** (F1) |
| Mono input in Chrome | **Silent over-count**: 2 "arrived", both carrying the signal (F1) |
| Chrome folding to stereo on the Web Audio route | True for that route, but **misleading** without a second route (F2) |
| Safari/iPhone engine not running after the permission prompt | Honest: no blocks → `could not be counted` after 1.5 s, engine state in the report. Possible hang instead (F4) |
| Blob-address counter under COEP/COOP | Expected to work; if not, honest in the report, misleading on the page (F3, F6). Untested |
| Firefox sample-rate mismatch | Honest in the report (F9) |
| No `getCapabilities` or missing settings fields | Honest: "this browser doesn't say" / "not reported" (lines 137, 261–265, 546). No exact-N retry is attempted, which is correct |
| "default" duplicates in the device list | Not wrong; slower and noisier (F7). Auto-pick skips them (line 379) |
| `{ideal: 64}` | Safe: an ideal cannot be refused. What each browser does with it is the thing being measured |
| `{exact: N}` retry | Safe: only when the device claims more than was got; a refusal is recorded as a refusal (lines 293, 538) |
| 250 ms / 1500 ms timing | 1500 ms with no blocks → honest null. 250 ms window → the cause of F1 |

## Could anything reach the speakers?

No path found. The input goes only into the counter (line 245); the counter never writes its output; that silent output goes through a gain fixed at 0 to the speakers (line 205). Nothing else connects to the destination, there is no audio element, oscillator or recorder. Test p11 confirms exactly one connection to the destination, at gain 0. No feedback is possible. Side effects that are not sound from the page: F7 and F11.

## Do the tests test what they claim?

| Test | Genuine? | Cannot prove |
|---|---|---|
| p1 | Yes | Only checks requests made while loading |
| p2 | Partly. Its "2 channel(s) counted" for Chrome's fake microphone is the same default-stereo figure as F1, so it would pass with no audio arriving | That the count reflects arrivals |
| p3 | Yes for the counter and meters given N channels inside the engine. The fake bypasses the stream entirely (it replaces `createMediaStreamSource`) | Any browser's real hand-over of more than 2 channels |
| p4 | Yes for wording and the refused retry; the "2" is the fake's own number | Same |
| p5, p6 | Yes | Real browser wording of errors in Firefox/Safari |
| p7, p8 | Yes for counting and wording; MIDI objects are hand-made | Real Web MIDI, Firefox's add-on prompt |
| p9 | Yes (clipboard, download, no identifiers). Only the clipboard path with permission granted; the fallback copy path is not run | Safari/Firefox clipboard rules |
| p10 | Yes, with a synthetic "ended" event | A real unplug |
| p11 | Yes for the page's own connections and the fake's tracks. Checks connections made after its patch only | Real device release |
| p12 | Checks overflow, text size and button height only; does not look at overlap or spacing (F10) | Real iPhone Safari rendering |

No test covers: a stream that delivers late or never (F1), the counter being blocked (F3), the live site's headers (F6), a device list with duplicates or more than one input, Firefox or Safari at all.

## Spec rows

| id | Result | Evidence |
|---|---|---|
| S1 | Met | `git diff --stat main...HEAD`: 20 files, all under `probe/`, `reviews/`, `tests/`; no app file. No mention of `probe` in `sw.js` or `manifest.webmanifest`. Root `index.html` not opened; the diff shows it unchanged |
| S2 | Met | No fetch, XHR, beacon, recorder or audio element in the page; fonts and CSS local; p1, p11 pass; gain 0 at line 205 |
| S3 | Met | `readEnvironment()` lines 158–174, `readEngine()` 216–222, report lines 561–566 |
| S4 | **Partly** | Asks and read-back are right (lines 224–229, 261–265). The audio-thread count is separate from the browser's claim, but is not reliably a count of what arrives (F1) |
| S5 | Met | Lines 289–293; refusal recorded (p4) |
| S6 | Partly | Meters, held peaks and exact-zero "silent" work (p3). A channel that is only the browser's placeholder is also shown as a silent channel (F1) |
| S7 | Met, with F3 | Lines 362, 366, 437–439; p4. Wording uses code names (F8) |
| S8 | Met | No `alert`/`confirm`/`prompt` in the file (searched); p5, p6, p10. A stuck `resume()` would give no message (F4) |
| S9 | Met | Lines 277, 573–575 |
| S10 | Met | Lines 477–533; p7, p8 |
| S11 | Met | Lines 551–623; identifiers stripped at 599–600; p9. Owner's name hard-coded (F5) |
| S12 | Met | p11 |
| S13 | Partly checked | Fonts, trace, light/dark, both widths confirmed by p1, p12 and the screenshots; clumsy spots in F10. I did not run the design checker |

## Wording

Australian English throughout (`lang="en-AU"`, no American spellings in visible text), short plain sentences, clear next steps. No browser pop-ups. Exceptions: F5 (name), F8 (code names on the page). "Paste it into your chat with Claude" and "Detail for Claude" name the tool, which seems intended.

## Not checked, or could not be checked

- Firefox, Safari and iPhone Safari: not run at all. Statements about them are from reading the code and from memory of how those browsers behave.
- A real Apollo or any real multichannel input. The Chrome behaviour in F1 and F2 was shown with stand-in streams, not hardware; how long the Apollo takes to deliver its first block is unknown.
- The live Netlify headers (F6).
- The design checker (S13) and whether `probe/shmungfroi-1.0.css` is an unchanged copy.
- The root `index.html`, so not what the app's "today" request really is (F11).
- A web search to confirm Chrome's stereo fold for real devices (F2) was inconclusive; treat F2 as a risk to design around, not an established fact.

---

## Re-check of fixes (7a3b60c)

16 Dec 2026. Independent re-check of the fixes only (`git diff d4f12b0 7a3b60c -- probe/index.html tests/probe_test.py`), by the same checking agent. Report only; nothing fixed or committed.

**New verdict: READY WITH SHOULDS.** The Must (F1) is fixed. No remaining route to a silently wrong "arrived" number was found. Two Shoulds remain, both about the case where Chrome's audio engine gets 2 channels while the track carries more (R1, R2).

### Test run

`python3 tests/probe_test.py` → **17/17 passed** (Chrome 158.0.8127.107, headless, fake devices, now served with the live COOP/COEP/CORP headers). RESULTS.md restored afterwards.

### My own streams against the new code (same script as before, real Chrome, no fake source patch)

| Stream | Report now prints | Page now says |
|---|---|---|
| Never delivers a sample, browser claims 18 | `Asked for every channel: no audio arrived (2 channels of pure digital silence, which may be the browser's stand-in and is not counted) · browser says 18 · read straight from the track: not reported`. Listening: `2 channels arriving · browser says 18 · … every sample was exactly zero, so this count may be a stand-in and not the device` | "no audio arrived · the browser says 18, unconfirmed"; Listen: "no audio has arrived yet" |
| 1 channel, with signal | `Asked for every channel: 2 channels arrived · browser says 1 · read straight from the track: 1`. Listening shows the same level on channels 1 and 2 | "2 channels delivered · the track itself carries 1" |
| 8 channels, with signal | `2 channels arrived · browser says 8 · read straight from the track: 8` | "2 channels delivered · the track itself carries 8"; Listen note: "If your microphone's input isn't one of these, this browser isn't passing that input on." |
| Counter blocked | `arriving channels could not be counted (no audio-thread counter in this browser) · browser says 2 · read straight from the track: not possible in this browser` | "not counted · the browser says 2, unconfirmed" |

### By finding

| id | Result | Evidence |
|---|---|---|
| F1 | **Fixed** | `attach()` now needs a non-zero sample and then 400 ms of unchanged count; the worklet reports the latest count, not the largest; 3 s limit gives "no audio arrived" or "(the count was still changing)". Never-delivering stream no longer called arrived or delivered anywhere (table above; p13 uses the real source node, so it is a genuine test). p14 passes |
| F2 | **Partly** | The third number is there and works with Chrome's real track reader (table above: 1 and 8 read correctly; p2). What it does not yet do is in R1 and R2 |
| F3 | **Fixed** | `got()` is the counted number only; page says "not counted" / "no audio arrived" with "the browser says N, unconfirmed" |
| F4 | **Fixed** | `resumeEngine()` gives up after 1.5 s at all three places; an engine that isn't running is written under Problems. Not exercised by a test, and not run on an iPhone |
| F5 | **Fixed** | `Note:` (report line and test). The checklist line about device names was not looked at (docs are outside this re-check) |
| F6 | **Fixed for Chrome** | Test server sends the three live headers; p2 asserts `isolated page yes` and the audio-thread counter, so the blob-address counter is proven under those headers in Chrome. Firefox and Safari still unrun |
| F7 | **Fixed** | Doubles named, not opened (p17: 3 opens). No pause was added between requests; with the new 400 ms rule that no longer risks a wrong count |

### Is the new rule sound?

Yes, as far as I can test and reason. A non-zero sample shows real audio is flowing; the stand-in I could produce in Chrome is exact zeros (peak 0 on both channels for the whole run), so it cannot set "heard". The count must then hold for 400 ms from whichever came later, the first non-zero sample or the last change of count. Remaining edges, none silent:

- A device that truly sends only digital zeros (a muted or virtual input, or the Mac withholding the microphone from the browser) is reported as "no audio arrived … not counted", with the browser's claim and the track's number beside it. Honest.
- "Heard" is one non-zero sample on any channel, latched for the life of the connection. If a browser changed the channel count more than 400 ms after real audio began, the sweep line would keep the earlier count. I know of no browser that does this on its own; the Listen section follows changes live and resets its peaks, so it would show the new count. Could.
- Whether Safari's stand-in is also exact zeros is from memory, not tested.

### New findings

| id | Finding, with evidence | Priority | Suggested change |
|---|---|---|---|
| R1 | **When the engine gets 2 and the track carries more, the page still leads with "2 channels delivered" and the Listen note says "this browser isn't passing that input on".** Shown with the real 8-channel stream above. In that case the browser is passing the input on; it just isn't reaching these meters. The report itself has all three numbers, so the engineer is not misled, but the reader of the page is told the wrong conclusion. Same for 1 channel: "2 channels delivered" with the one signal doubled on both meters. | Should | When the track's count differs from the engine's, say so in the headline and the note: "The audio engine receives 2; the track carries 8. Channels above 2 exist but can't be shown on these meters." For the doubled case: "the track carries 1; the browser has copied it to both channels." |
| R2 | **In that same case the probe cannot answer its main question.** If Chrome folds the Apollo to 2 on the engine route, the report will say the track carries 18 but not which of the 18 has the microphone, and a second round with the rig would be needed. | Should | When the track carries more channels than the engine receives, read a second or two of blocks from the track reader and report loudest peak per channel from there ("levels read straight from the track"). |
| R3 | p15's name overclaims. It passes because the fake replaces the source node; a real 1-channel stream in Chrome reads as 2 (table above). It proves the counter, not the browser. | Could | Rename to say "counter reports 1 when given 1", or assert the real behaviour and the track's 1 beside it. |
| R4 | Wording: with the counter unavailable, the Listening report line says "no channels arriving … every sample was exactly zero, so this count may be a stand-in", though nothing was sampled. And the track number prints "not reported" when no block came within 2 s, which reads like a missing field. | Could | "not counted (no audio-thread counter)" for the first; "no block arrived in 2 s" for the second. |
| R5 | Today's 2-channel request is now skipped when 2 or fewer were seen, so the report has no "today" line in that case and does not say why. Spec row S5 should match what the page now does. | Could | One report line ("today's request not repeated: 2 or fewer channels seen") and the same in the spec. |

### Not checked in this re-check

The whole page again (by instruction), the four new screenshots, the spec and checklist text, the uncommitted changes to REVIEWS.md, LOG.md and framework-v1.md in the working tree, Firefox, Safari, iPhone, real hardware. The earlier Could findings (F8–F11) were not re-examined.
