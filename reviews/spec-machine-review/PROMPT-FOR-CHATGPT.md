# PROMPT FOR CHATGPT — paste everything below the line

Use this when ChatGPT can't open GitHub. It holds everything needed for the review. Attach the screenshots listed below.

---

You are the independent reviewer for the **Shmung Machine**. Claude builds the app, you review it, and Justin (a high-school music teacher who doesn't code) decides. Review what this brief asks, area by area.

Rules:
- Every finding is **PASS / FAIL / QUERY** and names its basis: **LIVE APP** (you used it), **SCREENSHOT** (name the image), **REPO** (name the file and place), or **DESCRIPTION** (only this brief, untested). Never claim a test you didn't run. QUERY means you couldn't tell; say what would settle it.
- Number findings by area (F1.1, F1.2, F2.1 ...).
- Don't rewrite the plan or the code, and don't give patches. Describe the direction; Claude builds.
- Never name a student; students appear only as 2–3 character codes.
- Plain language.

**Item:** Shmung Machine, EXP 0.3.33 Looks
**Live app (what students use):** https://the-shmung-machine.netlify.app/ (Netlify, linked to the repo: every change to `main` goes live here)
**Backup:** https://shmungfroi.github.io/the-shmung-machine/ (GitHub Pages, serves the identical build; use it if the Netlify link won't open)
**Repo:** https://github.com/shmungfroi/the-shmung-machine (the whole app is `index.html`)
**Save your reply as:** `reviews/spec-machine-review/REVIEW-1-chatgpt.md`

## What the Shmung Machine is
A single-file browser groovebox: an MPC in the browser, free for all of Justin's students (high school, Sydney). It was born from his Year 10 unit "Other Voices", where students needed a deep, modulating delay for performance and assessment.

Sections: **Daybreak** (a live-input delay and character effect, and the default view), **Pads** ("load a kit - play the pads - sample any audio - slice to pads - go shmung"), **Sampler**, **Synth**, **Keyboard**, **Sequencer**, **Mixer**, **Effects** and a **Guide**. It has several visual "Looks" (Garden is the default), a phone layout, a full-screen pads mode and a PWA install.

## The vision to judge it against
- The tactility, musicality and **malleable auto-quantise** of famous MPC hardware.
- Pads that feel **zero-latency** and play like an instrument.
- With a simple **MIDI controller**, close to indistinguishable from hardware.
- From Justin's MPC 5000: the **built-in synth engine**, **effects on the jack/XLR input**, and the **preset sounds**.

## Claude's pointers from reading the code (REPO, for you to confirm or contest)
- The code contains swing, Web MIDI input, an AudioWorklet audio path and a low-latency audio request. It doesn't contain any setting called "quantise" or "quantize". Check whether auto-quantise exists under another name, and how malleable it is.
- The section tabs in the code are Daybreak, Pads, Synth, Keyboard, Sequencer, Mixer, Effects and Guide. Sampler has no tab of its own. Check where sampling and slicing live, and whether a student would find them.
- Slicing has "snap markers to zero crossings" and undo. WAV export exists.
- Projects are kept in the browser's own database, with an autosave every 30 seconds, five rolling autosave slots, and a Project menu (Save as, Open, Delete). Smaller settings (the Look, panels, tips) are kept separately. Check what is saved, what survives a reload or a cleared browser, and whether work can be exported to a file and brought back on another device.
- The service worker deliberately keeps no offline copy, so the installed app needs the internet. There is no install prompt of its own.
- The page's search description still says "EXP 0.3.13.1" while the app says 0.3.33.

## Areas to review
For each area, give PASS / FAIL / QUERY findings with their basis (LIVE APP / SCREENSHOT / REPO / DESCRIPTION).

### 1. Feel and latency
Do the pads play like an instrument? Response from mouse, touch, computer keyboard and MIDI; double-triggering or missed hits; fast rolls and repeated hits; velocity; choke groups; anything that adds delay between hit and sound. Say plainly what you can't test.

### 2. Musicality
Quantise (does it exist, can it be set from strong to gentle, is it applied while recording and afterwards?), swing, timing steadiness of the sequencer, tempo range, sound quality (clipping, clicks at slice edges, aliasing on pitched samples), and the presets: are the kits, synth patches and effect settings musical and useful out of the box?

### 3. MPC-likeness
Compare with MPC workflow: 16 pads and banks, note repeat, 16 levels, full level, sample → chop → pads, step and live recording, pattern and song arrangement, the synth engine, effects on the live input. What's missing that an MPC user would reach for first? MIDI controllers: plug-and-play, pad mapping, velocity, clock in or out.

### 4. Daybreak and the shared live input
Is Daybreak deep and modulating enough for performance and assessment? Can individual parameters be controlled to clear musical effect? (Justin finds them hard to control individually.) How does the live input (microphone or audio interface) behave across Daybreak, Effects and sampling: permissions, feedback, monitoring latency, switching inputs.

### 5. Workflow and discoverability
Can a 15-year-old load a kit, sample, slice and sequence **without help**? Walk the path and count the steps and stumbles. Is the Guide findable, searchable and written for both students and musicians? Are labels and tooltips clear?

### 6. Design and beauty
Is it genuinely beautiful, consistent across Looks and sections, and legible? **Does any part look AI-generated** (generic gradients, emoji, stock card layouts, filler copy)? Name the places.

### 7. Reliability
Saving and reload, export and re-import, WAV export, Chrome, Safari, Firefox and Edge, iPad, iPhone (Justin uses an iPhone 15 Pro Max; audio once failed there), Android phones, low-powered school laptops (Windows and Chromebook), and PWA install. Anything that loses a student's work is a FAIL.

### 8. Accessibility
Keyboard-only use, screen-reader labels, focus visibility, contrast in each Look, text size, motion, and colour-only meaning.

### 9. Classroom use
Assessment (can a student show and submit what they made?), sharing work with the teacher, use on shared or locked-down school devices, and privacy. **Students appear only as codes, never names.** Does the app collect or send anything about the user?

### 10. Long-term viability
Maintainability of a single 1.35 MB file, hosting (GitHub Pages vs Netlify: which suits a free, universal student link best, and does Netlify's cross-origin isolation give a real latency benefit?), cost, browser-feature risk, and a possible App Store release (what would it take, and what blocks it?).

## Screenshots Justin will attach (if you can't open the live app)
1. Daybreak, default view, on laptop.
2. Pads with a kit loaded, on laptop.
3. The sample-and-slice screen with markers on a waveform.
4. Synth.
5. Keyboard.
6. Sequencer with a pattern playing (swing visible if possible).
7. Mixer.
8. Effects.
9. Guide, with a search typed in.
10. The Look menu open, plus two non-Garden Looks.
11. Full-screen pads mode on laptop.
12. iPhone: Daybreak, Pads and Sequencer.
13. iPad: Pads.
14. Any error or permission message for the microphone or MIDI.

## Reply format (repeat of the rules above)
Follow the rules at the top: an opening line (item, version, what you could open), one table per area (`id | finding | result | based on | detail and suggested direction`), the top five fixes by impact on students, and the save-as line last. No code or patches.

The last line of your reply must be:
`Save as: reviews/spec-machine-review/REVIEW-1-chatgpt.md`
