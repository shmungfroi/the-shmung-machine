# EXP 0.3.41.1 Bar tidy — build report, part 1 (words, Guide, markup, tests, docs)

9 Dec 2026 · branch `input-bar-fixes` (from `main` fef64ca, EXP 0.3.41 Bar) · spec `reviews/spec-input-bar/framework-v2.md` (approved: "Go", F1-F5 as recommended)

Built by: one Opus 5.5 agent (`claude-opus-5-5`). No other agents or models used. Every check below is a **self-check** by the builder, not an independent check.
Part 2 (the visual finish C1 meter track, C2 trim label, C3 Monitor box, tests i12 and i13, all-Looks screenshots) is for a separate Fable agent and is **not** in this report. No visual styling was touched here.

## Results

| item | what was asked | result |
|---|---|---|
| S1 | Echo's line under the dials stops telling you to enable input, choose a channel or monitor | **PASS**. It now reads "Start the delay when you want echoes. Input set-up is in the Input bar above." |
| F1 | A microphone refusal shows once, in the Input bar only; "Input active" and "Input disconnected" messages still reach Echo's line | **PASS**. On a refusal Echo's line goes back to what it said just before "Requesting the selected audio input…" (on a fresh page, the idle line above), so it is never blank or stuck on "Requesting…". Covers all three refusal kinds: refused microphone (including the browser's own refusal, which goes through the same code), a loopback device, and a browser with no microphone support |
| S2 | Guide says Monitor and Refresh inputs are in the Input bar (the four lines named by the check) | **PASS**. Monitor line, quick start ("Monitor on (in the Input bar)"), feedback fix ("switch Monitor off in the Input bar") and "Input won't connect" ("tap Refresh inputs in the Input bar"). Rest of the Guide and every tooltip searched: no other line sends you to Echo for input. Every Guide line that names Monitor, Refresh inputs, Input device, Input channel or Input trim now says "Input bar" (6 lines) |
| C5 | Refusal sentence browser-neutral, with the next step | **PASS**. New text: "The microphone was not allowed, or the input could not be opened. Allow the microphone in your browser's site settings, tap Refresh inputs, then tap retry." The old sentence was produced in one place only. **One addition to the approved wording, for your decision (B7 in the LOG):** "then tap retry". Refresh inputs only re-lists devices; it does not reopen the input, so without "retry" a student would be left waiting |
| C8 | Screen-reader markup, no visual change | **PASS**. Drop-down is a group named "Input set-up". "Input level" is now on a real meter (0 to 100) whose value follows the sound in steps of 10. Status pill is a polite live region; it is only rewritten when its words actually change, so nothing is announced on load or when other controls move |
| C9 | Old repo name in three review documents | **PASS**. `the-shmungmachine` → `the-shmung-machine` in `reviews/CHATGPT-PROJECT-INSTRUCTIONS.md` (5 lines), `reviews/spec-machine-review/PROMPT-FOR-CHATGPT.md` (2) and `REVIEW-BRIEF.md` (2). Every hit was the repo name inside a GitHub or GitHub Pages address. You'll need to paste the new instructions into ChatGPT's project yourself |
| F4 | Version EXP 0.3.41.1 Bar tidy everywhere | **PASS**. Page title, description, header, footer, the version saved in project files, the service worker label and its offline cache name (`shmung-EXP-0.3.41.1-Bar-tidy`). The manifest and the Guide don't print a version. Old code comments that say "EXP 0.3.41 Bar" were left: they record when each change was made |
| Rule | Every input control does exactly what it did | **PASS** (see "Before and after" below) |

## Tests

| test | result |
|---|---|
| i10 Echo's line, refusal in the bar only | PASS |
| i11 Guide says Input bar | PASS |
| i14 refusal wording and screen-reader markup | PASS |
| i12, i13 | not written here (part 2, Fable) |
| Full suite | see "Full suite" below |

**Corrections to existing tests (2):**
- `VERSION` in `tests/run.py` → "EXP 0.3.41.1 Bar tidy" (used by b9).
- i8 looked for the word "permission" in the refusal reason. The new sentence says "microphone" instead, so i8 now looks for "microphone". Nothing else in i8 changed.

## Before and after (self-check, not in the suite)

The same 20-step input sequence was run on `main` (0.3.41 Bar) and on this build, recording at each step: status pill, Enable input label, state and colour class, help line, Echo's line, the bar's problem line, bar open or closed, Monitor, device and channel lists and choices, trim, Start delay / Clear echoes, the delay pill, the toast, stored settings, the project file's Daybreak settings, and **every audio-engine call** (connect, disconnect, every level change, every microphone request with its settings).

Steps: load, Enable input, open bar, change device, channel 1, Monitor on, trim -6, Refresh inputs, Start delay, Test sound, Clear echoes, Stop delay, save project file, disconnect, refused, retry allowed, close bar, disconnect, no microphone support, reload.

**16 of 20 identical. 1,954 audio-engine calls on each, identical.** The 4 that differ differ only in words, exactly as intended:
- load and reload: Echo's idle line (S1);
- refused: Echo's line no longer repeats the reason; the bar's reason has the new wording (F1, C5);
- no microphone support: Echo's line no longer repeats the reason (F1).

(Device ids differ between the two servers because browsers give each site its own ids; they were matched by order before comparing.) The probe script was kept outside the repo.

## What changed

**index.html** (new line numbers)

| where | change |
|---|---|
| 268, 2457, 4731, 6004, 6013 | version label |
| 5456 | status pill: `role="status" aria-live="polite"` |
| 5457 | Input meter box: `role="meter"`, "Input level", 0 to 100, starts at 0 (was a plain box with the label) |
| 5462 | drop-down: `role="group" aria-label="Input set-up"` |
| 5534 | Echo's idle line |
| 5719, 5893, 5962, 5963 | Guide lines |
| 8906 | status pill written only when its words change |
| 9156-9159 | the idle line and refusal sentence, kept in one place each |
| 9166-9171 | refusal reason goes to the bar only; Echo's line restored |
| 9182 | refusal sentence used where the old "Chrome" one was |
| 9198, 9214-9216 | Input meter's screen-reader value, written only inside the meter's existing "only when it visibly changes" step, in steps of 10. No new timers or per-frame work; the meter still does nothing off screen or hidden (i6 and i14 pass). The meter's drawing itself is unchanged |

**sw.js** lines 1 and 5: label and cache name. **tests/run.py**: VERSION, i8 correction, i10, i11, i14. **Docs**: framework-v2.md status, LOG.md R4 and B7, this report, the three review documents (C9).

Not touched: audio, MIDI, Pads, Sequencer, Mixer, Effects, saves, any CSS, manifest, fonts, icons, `netlify.toml`, `preview/`, USAGE.md (the coordinator adds the row on publishing).

## Noticed, not fixed (reported only)

1. **The Guide's "Input won't connect" line** says to allow the microphone in site settings "then tap Refresh inputs in the Input bar". Like the old refusal, it doesn't say to tap Enable input (retry) after that. Not changed beyond adding "in the Input bar"; worth matching to the refusal sentence if you agree with B7.
2. **"This browser cannot open an audio input here. Use HTTPS or localhost."** (the no-microphone-support message) is technical for students. Browser-neutral already, so outside C5; now shown only in the bar.
3. **Echo's Return meter** keeps its "Echo return level" label on a plain box (same screen-reader gap C8 fixed for the Input meter). Echo was kept untouched (F2 spirit); a one-line fix if wanted.
4. **The review documents point ChatGPT at the GitHub Pages address** (now `shmungfroi.github.io/the-shmung-machine/`), which is the backup; the main student link is Netlify. Left as is.
5. **Old test evidence** (`tests/reports/batch-2a/check-evidence/probes.py`, `stopstress.py`) still contains the old repo name. Historical records; not changed.

## Not tested

- A real iPhone or any real phone or tablet.
- Real microphones or audio interfaces (only Chrome's fake microphone). The browser's own refusal was not re-staged; it uses the same code path as the in-page refusal that was tested.
- Safari and Firefox.
- A real screen reader (VoiceOver, NVDA). Only the markup was checked; how each reader speaks a meter or a polite status is not verified.
- Listening. "Same sound" rests on the identical audio-engine calls.
- The live sites. The visual side (part 2) and the independent check are still to come.
