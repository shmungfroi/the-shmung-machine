# A5 + A6 — Character offsets and the Repeatable switch: report

Built by: Claude (Opus agent). Every check below is a **self-check** by the builder. No independent check has been run yet (the spec plans one Fable check after A2, A3, A4 and A7).
Branch `batch-2`. Version string not changed (still EXP 0.3.34 Corrections). Nothing on `main`.

## A5 — tweaks move with Character (offsets instead of locks)

**Before:** touching a Transform slider "locked" it. Character then left that slider where it was, the name showed "· Custom", and a "Return N to Character" button undid the locks.

**Now, for students:**
- Moving a Transform control by hand **nudges** it away from where Character puts it. Moving Character afterwards still moves **every** control, and the nudge comes along. For example, set Scatter 20% above Character's value, then turn Character up: Scatter rises with it and stays about 20% above.
- Fragment layer on/off and Allow reverse can't be nudged by an amount, so a hand setting there stays as set until Reset tweaks.
- A nudged control still shows the small dot. Its tooltip now says "Nudged by you — still moves with Character".
- **Reset tweaks** (one plain button at the top of Transform) clears every nudge, so every control goes back to exactly what Character sets. It's greyed out when there's nothing to reset. Undo and Redo work on it.
- "· Custom" and "Return N to Character" are gone.
- If a nudge would push a control past its end, it stops at the end. The nudge is kept, so the control comes back when Character moves the other way.
- With no nudges, every setting is exactly what Character set before this change. The curves themselves weren't touched.

**Old projects:** a project saved with locks opens with the same values, so it sounds the same. Each locked control becomes the nudge that gives its saved value at the project's saved Character. From then on it moves with Character like any other nudge. Fixed along the way: loading an old file no longer carries over the previous project's hand settings.

**Saved and undoable:** nudges and Repeatable go into project files, saves and undo/redo.

## A6 — Repeatable switch

A **Repeatable** tick box sits under "Lock fragments to tempo" in Transform.
- **On:** every start of the delay plays the same fragment sequence for the same input and settings: timing, which bit of sound is grabbed, pitch, reverse, stutter, filter, stereo position and bursts. Switching Repeatable on also starts the sequence again from the top.
- **Off:** works as before, with fresh random choices every time.
- It's saved with the project, and a saved project replays the same fragments after it's opened again.
- Trigger fragment and hand-edit previews stay random and don't shift the repeatable sequence. Changing settings while it runs does change what follows, as you'd expect.
- Cost: a few arithmetic steps per fragment. Nothing per screen frame, and the pad and note path is unchanged.

## Tests (added to tests/run.py, all self-checks)

| test | what it does | result |
|---|---|---|
| a5.character_offsets_move_together_reset_and_undo | Character 30. Nudge Scatter, Pitch variation and Burst, and force Reverse on. Move Character to 70: all 11 number settings move, and each one matches Character's curve plus its nudge. Reset tweaks gives the pure curve. Undo brings the nudges back, and they still follow Character. Redo resets again. | PASS |
| a5.offsets_saved_and_old_locked_project_migrates | Nudges saved in the project file (no locks written) come back on load and still follow Character. A hand-made old-style file with 4 locks opens with exactly its saved values, then those 4 move with Character as nudges. | PASS |
| a6.repeatable_fragments_identical_and_saved | Live (fake) mic input, Character 85, two 5 s runs of the delay each way. Off: the fragment logs differ. On: the logs match event for event (time, stutter loop, pitch, grab length, loop end). The switch is saved in the project file, restored on load, and gives the same fragments again. | PASS |

Full-suite numbers, including A1's timing test, are in RESULTS.md.

## Not tested / limits

- No listening test. The fragment comparison checks the choices made and when they're scheduled, not the recorded audio. Reverse and filter choices come from the same stream, so they match when the logged ones match, but they weren't logged on their own.
- "Same input" was the browser's fake test microphone, not a real instrument. With real playing, the grabbed audio is only identical if the playing is identical. Repeatable fixes the choices, not the input.
- On a very slow machine, a fragment the scheduler arrives too late for is skipped. The ones after it still match, but that run would have one fewer.
- Not checked on phones or in Safari or Firefox.
- The dot and the Reset tweaks button are left plain for the A3/E layout work.

## Suite result

32/32 PASS at `d68c2da`. A1's timing test: 0 missed, 0 late at x1 and x4. See RESULTS.md, including the note on two existing timing tests that fail now and then (also before this change).
