# Batch 2 — framework v1 (for Justin's approval)

Date: 6 Dec 2026 · Base: EXP 0.3.34 Corrections (live) · Status: WAITING FOR JUSTIN
Sources: REVIEW-1-register.md (batch 2 list), LOG.md D7–D9, and Justin's new requests (6 Dec, 07:55): "the visual dsisplay "inside the echoes" should work on the basic daybreak fiunction, also the hierarchy of controls from a visual perspective could be simplififed for thosee that enter the machine for the first time and are inexperienced with daw's and effects."

## Aim
Make the Shmung Machine feel like an instrument from the first touch. A first-timer should understand Daybreak at a glance, and an MPC player should find the quantise, MIDI and note repeat they expect.

## What Claude found in the code (for the new requests)
- **"Inside the echoes"** today is mostly a picture of the *settings*, not of the sound. The top lane draws a model of where repeats should fall. The larger bottom lane shows only "fragments", which are switched off in basic Daybreak (Character 0, "Total Dawn"). So on the basic delay the display looks mostly empty and doesn't show your actual echoes.
- The display is drawn 260 pixels tall but squeezed into a 150-pixel box, so it may look flattened. This needs checking on screen.
- **Daybreak's controls** all sit at the same visual level: input setup, the delay controls, Character, Return level, the transform layers and the safety notes. Nothing tells a first-timer which three controls matter first.

## Scope, in build order (corrections before features)
**2a — corrections + Daybreak for first-timers** (one preview, then "push")
1. **Slow-laptop dropouts** (correction, F2.4). On a slow machine the odd hit is missed during screen redraws. Goal: zero misses at 4× slowdown, with and without autosave.
2. **"Inside the echoes" shows the real echoes on basic Daybreak.** In basic mode the display shows the actual sound coming back: each repeat as it happens, fading as it decays. A student can then *see* delay time (the spacing) and feedback (how fast it fades). Fragment lanes appear only when the transform layers are in use.
3. **Simpler control hierarchy for first-timers.** The first view shows only the essentials, large and clear. The rest stays one tap away, nothing is removed, and experienced users keep everything. (See decision 2.)

**2b — the MPC vision** (second preview, then "push")
4. **Quantise, in full**: Off / strength %, swing-aware, applied while recording and re-applied afterwards (D7-2).
5. **MIDI**: choose the controller, ignore virtual "Through" ports, and learn the pad map (D7-7).
6. **Note repeat** (D7-7).
7. **Character made clear**: show what it moves, and respect hand-set values (F4.4).
8. **All Looks on phones** (D7-5), previewed first.

## Decisions for Justin
1. **Echo display:** should it show the real echoes as a moving picture of the sound (recommended), or keep the current settings diagram and add the live sound to it?
2. **First-timer view:** (a) **Essentials first** (recommended): one layout for everyone. Input and Start, then Time, Feedback and Echo level as the big three, with Character beneath. Everything else sits under one "More" fold that remembers whether it's open. (b) A **Simple / Full switch** that students toggle.
3. **Where the simpler hierarchy applies:** Daybreak only in 2a (recommended; it's the first screen), with the same pattern carried to the other sections in a later batch? Or every section now?
4. **Two smaller batches (2a then 2b), each with its own preview** (recommended: faster for you to try, lower usage), or one big batch?

## Test plan
- Builder self-check against this framework once approved (it becomes BATCH-2-SPEC.md), plus the full regression suite (27 tests now, new tests added per item).
- Timing test at normal and 4× slowdown: zero missed or late hits.
- One independent check per batch (Fable), with screenshots of Daybreak in Garden and one other Look, at laptop and phone size.
- Preview link before "push", with a short play-through list for Justin (laptop, iPhone, MIDI keyboard).

## Routing
- 2a design (echo display, hierarchy): Fable builds, because it's new UI and must not look AI-made.
- Dropout fix: Opus.
- 2b engines (quantise, MIDI, note repeat): Opus.
- Independent checks: Fable.
- Each agent is fresh, with a narrow brief.
