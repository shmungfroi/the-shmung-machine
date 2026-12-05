# Batch 1 independent check — EXP 0.3.34 Corrections

- Branch `batch-1-corrections`, commit checked: `1a39659`. Date: 6 Dec 2026.
- Checked by one Claude agent (model: Claude Fable 5.2) that did not build the batch. Everything below is an **independent check** unless it says otherwise.
- Judged against `reviews/spec-machine-review/BATCH-1-SPEC.md`, items B1–B10. B11 (Netlify) was not in scope.
- Nothing was pushed to `main`. No app file was changed by this check. This report and the screenshots are the only files added.

## The short answer

**Not ready for "push" yet. One Must.**

Nine of the ten items do what the spec says, and Justin's B3 guarantee held in every timing run I made. But the way B3 was built opened one new way to lose work:

> **If the app is open in two tabs (or two windows) on the same computer, saves lose all their pad sounds.** The notes come back; the sounds don't. The live version does not have this problem. Details in Must 1.

Everything else is Shoulds and Coulds for Justin to decide on.

## What I ran

1. **The builder's suite, re-run by me:** `python3 tests/run.py` → **22 of 22 PASS** on `1a39659` (Chrome 158, headless). In that run's 4× slow-computer timing, 1 step was missed with autosave off and 1 with autosave on, neither near a save.
2. **My own probes** (Playwright, written for this check, 60+ separate checks). Where it made sense I also ran a probe against the live version (`main`) to prove the probe can tell the difference.
3. **My own timing comparison** for B3, with my own measuring code, not the builder's.
4. **Read the whole code change** (`git diff origin/main -- index.html sw.js`).
5. **Screenshots** in three Looks on a laptop-sized window and a phone-sized window: `tests/reports/batch-1/check-shots/`.

## Result per item

| item | result | evidence |
|---|---|---|
| **B1** live notes and captures count as a change | **PASS** | Computer keys → synth, on-screen pads, MIDI → synth: each one marked the work as changed, and a space-bar stop saved the notes (2, 3 and 3 notes found in the autosave). The computer-keys and on-screen-pad probes **fail on the live version**, so they do detect the bug. Captured samples already counted as a change before this batch. |
| **B2** opening over unsaved work asks first | **PASS** | 14 of 14 checks. Every open path asks, in the page: Open button, double-click in the list, project file (twice running), and "Restore it". Cancel and the Escape key leave notes, tempo and all 16 sounds exactly as they were, and the work is still treated as unsaved. Cancel is the pre-selected button. Clean work opens with no question. Live-recorded hits alone make it ask. Never two questions at once. No browser pop-up. |
| **B3** autosave while playing, never interrupts | **PASS** on the spec's test, with one side-effect (Must 1) and one flaw (Should 1) | See "B3 timing" below. Space-bar stop → save: confirmed. No sound was ever written while playing; saves made while playing were about 52,000 characters with no audio inside. |
| **B4** failed save is shown in the page | **PASS** | Storage made to fail **while playing**: nothing appears during the performance (4 save attempts), the message appears after stop, the status line reads "Autosave failed: download your project file", and it clears itself when saving works again. Storage blocked completely: "Save as…" shows the message and its button downloads the project file. |
| **B5** student code, ask before replacing, no shared slot | **PASS** | 12 of 12 checks. 1 character, punctuation and blank refused; "xy" becomes "XY"; code remembered in the tab only, empty in a new tab, never put in long-term storage. Same name asks; Escape keeps the old save. No "Save locally / Load local" anywhere, and the new version never writes the old shared slot. **Old saves survive:** I made a quick save, a named save and an autosave in the live version, then switched to this version: all three are listed and open with their notes and all 16 sounds, straight away and again after a new save and a reload. |
| **B6** keep storage, gentle download reminder | **PASS** | 11 of 11 checks. Storage request made once, after the first save. Reminder: not when nothing was made, not in the first minutes, **never while playing**, appears on stop after 10 minutes, "Not now" keeps it away (also after another stop), returns at a quiet moment 15 minutes later, ends once the file is downloaded. |
| **B7** nearest step | **PASS** | A hit 50 ms before the loop restarts lands on step 1 (not step 16). With swing at 68%, hits just before and just after a swung step land on that step. One hit = one step. |
| **B8** hits keep their strength | **PASS** | MIDI strength 1 and 57 → Soft, 58 and 101 → Medium, 102 → Hard, exactly as the build notes say. |
| **B9** one version label | **PASS** | Title, header, footer, page description, downloaded project file and offline cache name all say EXP 0.3.34 Corrections. No other version text is visible anywhere on the page. (The header shows it in capitals because that line is styled in capitals. Old numbers remain only in the change history inside the file, which is correct.) |
| **B10** newest when online, last copy offline | **PASS** in desktop Chrome, with two risks I could not close (Shoulds 5 and 6) | Starting from a browser that has **the live version and its old worker**: the very next load after the deploy shows 0.3.34; the offline copy is ready about 4.5 seconds later; this app's old cache is cleared and another app's cache is kept. Offline after that single visit: the app opens, fonts and icons load, the drum kit loads and plays, and the low-latency audio setting is the same as online. A newer deploy shows on the very next load, and that becomes the offline copy. A pretend future version (0.3.35) with a new worker replaces this one cleanly: **nobody gets stuck on 0.3.34**. |

## B3 timing: Justin's guarantee

Each run: a loop playing every 16th note on pad 1 at 120 BPM, a fake MIDI player hitting pads every 0.64 s with Live Record on, autosave forced to every 2 seconds (15 times more often than real life) against identical runs with autosave off. "Late" means a hit was handed to the audio engine after its time.

| computer speed | autosave | runs | steps played / expected | late | saves while playing |
|---|---|---|---|---|---|
| normal | off | 2 | 642 / 642 | 0 | 0 |
| normal | **on** | 2 | **642 / 642** | **0** | 38 |
| 4× slower | off | 3 | 963 / 967 (4 missed) | 0 | 0 |
| 4× slower | **on** | 3 | **968 / 968** | **0** | 43 |

- Hits scheduled in the 0.3 s after a save had the same safety margin as all other hits (4×: median 75 ms after a save, 70 ms elsewhere; the lowest margins were never the ones after a save).
- The longest single pause a save caused: 1–4 ms at normal speed, 6 ms at 4×. Pauses of 100–150 ms happen at 4× **with autosave off** too.
- **My judgement:** saving did not cause a late or missed hit in any run. The misses at 4× belong to the slow computer, with or without saving, as the builder said.
- Honest limits: I also tried a busier 4-bar pattern at 140 BPM (8 runs at 4× slower, 1 at normal speed). No hit was late in any of them and no sound was written, but my step counter was not reliable for that pattern, so I make no "missed steps" claim from it. In one of those runs a 160 ms pause overlapped a save; pauses of 123–155 ms also happened with autosave off, and the save's own part was at most 12 ms. All of this is measured from the audio clock, not listened to.

## Regression checks

| check | result | evidence |
|---|---|---|
| No new browser pop-ups | **PASS** | In the code: `prompt` 1 → 0 (Save as… is now in the page), `confirm` 1 → 1 (the Delete button, unchanged), `alert` 0. None appeared in any probe. |
| Nothing new in front of a pad's sound | **PASS** | Read from the code: the new work (nearest step, strength, "changed" mark) runs after the sound has started, and only when Live Record is on and the loop is playing. Timing figures above agree. |
| `preview/` unchanged | **PASS** | 0 lines different from `main`. |
| Every version string the same | **PASS** | See B9. |
| No network calls or analytics added | **PASS** | `fetch`, `XMLHttpRequest`, `sendBeacon`, `WebSocket` in `index.html`: 0 before, 0 after. Web addresses in the file: 194 before, 194 after. The offline worker only fetches the app's own files. |
| Students never asked for names | **PASS** | The box asks for "Student code" and says "Never your name". No "your name" request anywhere on the page. (A 3-letter name such as SAM would be accepted as a code: Could 3.) |
| Old saves still open after the upgrade | **PASS** | See B5. |
| Saves keep their sounds | **FAIL with two tabs open** | Must 1. |
| `main` untouched by the build | **PASS** | `main` gained one merge since the branch started (review documents only). `index.html` and `sw.js` on `main` are unchanged. |

## Design

Screenshots: `tests/reports/batch-1/check-shots/` (Garden, Studio and Sky on a 1366 × 768 laptop window; Garden on a 390 × 844 phone window. Phones always wear Garden, so there is no second Look to show there).

**They belong.** The boxes use the app's own recovery-bar look: the Look's panel colour, a thin gold rule on the left, the Look's own font, the app's own button styles. Wording is calm and plain. Nothing reads as AI-generated. Three things look unfinished:

- **Phone:** in the save box, Save sits beside the fields and Cancel drops alone to the next line (`phone-garden-1-save-box.png`). Should 3.
- **Phone:** the typing fields measure 12 px. The build meant them to be 16 px so an iPhone doesn't zoom in when you tap them; that rule isn't taking effect. Should 2.
- When a code is refused, the hint line changes its words but looks the same, so it's easy to miss why Save did nothing (`laptop-garden-2-save-box-code-refused-close.png`). Could 2.

## Found: Must / Should / Could

### Must
1. **Two tabs open → saves lose all their sounds.** Steps: open the app in two tabs. Tab A: load a kit, save. Tab B: load a kit, save. Tab A: save again. Reload and open either of A's saves: notes are there, **0 of 16 pads have sound**, and the message wrongly says "a sound recorded just before it wasn't saved yet". Same steps on the live version: both saves open with all 16 sounds. Cause: sounds are now stored once and "unused" ones are tidied away after each save, but each tab only knows its own list of saves, so each tab tidies away the other's sounds. The builder listed this as note 7 ("could be missing"); in my test it was every sound, every time. With a kit the student can reload it; with their own recorded samples it's gone for good. Not fixed, as instructed.

### Should
1. **"Save as…" while the loop is playing, after recording or loading a new sound, says "Save failed: download your project file instead"** and makes no save. The status line also says "Autosave failed" until the next stop. Nothing is actually wrong and the work is saved at the next stop, but the student is told their save failed.
2. **iPhone zoom:** phone typing fields are 12 px, not the intended 16 px (see Design). Needs a look on a real iPhone.
3. **Phone save box:** Cancel wraps to its own line.
4. **Two names for one button.** The messages, the reminder and the Guide say "Download project file"; the button in the Project menu is still called "Save project file". A student told to "download your project file" has to guess.
5. **If the web host ever redirects the address a student uses** (for example `/index.html` to `/`), the page fails to open while the new offline worker is in charge. The plain address works. I could not check what Netlify does (this session cannot reach it).
6. **The Netlify link is still serving the 12 Nov upload** (LOG, Q1). I could only test the hand-over from today's `main`. Once Netlify is linked (B11), open it once on a device that has used the Netlify link before and confirm it shows 0.3.34.

### Could
1. When online but the host answers with an error page, the student sees the error, not the offline copy; on a very slow connection the app waits for the network. Both match the spec's wording ("falls back only when offline").
2. Make the refused-code hint stand out.
3. A 3-letter first name passes as a code (typing "justin" saves as "JUS"). The box does say "Never your name".
4. Autosaves and "Restore it" are still shared by everyone on a shared computer (older behaviour; they carry no student code).
5. Opening `preview/` clears the app's offline copy (and any other app's cache on that address), because the preview still carries the old worker. One online load brings the app back, but without fonts offline. Affects whoever opens previews, not students. Goes away when `preview/` is next mirrored.
6. A sound recorded while the loop is running is only stored once you press stop (no worse than the live version, where nothing was saved while playing).
7. On a slow computer the odd step is missed with or without saving (builder's note 1: the grid redraw). For batch 2.
8. Firefox may show its own permission prompt for "keep storage".

## What I could not test

- **A real iPhone or iPad**, Safari, and the installed app offline. Phone results are a phone-sized Chrome window.
- **A real MIDI keyboard** (a fake device sent real MIDI messages) and **listening**: timing was measured, not heard.
- **A real school laptop.** The 4× slowdown is Chrome's simulation, on a 2-core test machine.
- **Firefox and Edge.**
- **The Netlify and GitHub Pages sites themselves** (blocked from this session), so nothing about redirects, headers or deploy previews on the real hosts. B11 not checked.
- **A genuinely full disk.** Storage failure was simulated.
- **Long sessions** (hours) and very long loops.
- My probe scripts were run from this session's scratch space and are not in the repo. They can be added to `tests/` if wanted.
