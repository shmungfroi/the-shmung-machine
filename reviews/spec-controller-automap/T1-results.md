# T1 results — Justin's probe run, Chrome 159, macOS, 18 Dec 2026 00:32

Source: `probe-reports/chrome-mac-2026-12-18-report.txt`, saved exactly as pasted. Read by Claude (Fable) in the main chat.

## Push 2

| Thing | Seen |
|---|---|
| Pad lights with Live closed | **Lit through the Live Port** (Justin answered yes). User Port pressed, not answered. No system-exclusive permission was needed. |
| Where playing arrives | Live Port, channel 1, for everything. The User Port carried only its own User-button message and "still here" signals. |
| Bottom-left pad | note 36 (step 13). The other three corners were not captured: step 8 recorded MPK49 pads instead. Ableton's published layout (notes 36 to 99, rows of 8 from the bottom left) is used and goes on the physical checklist. |
| 8 encoders | controllers 71 to 78, relative (small numbers = right, 127 downward = left). Touching one sends notes 0 to 7. |
| Tempo, Swing, Master encoders | controllers 14, 15, 79, relative. Touch notes 10, 9, 8. |
| Play, Record, Metronome, Tap Tempo | controllers 85, 86, 9, 3 (127 on press, 0 on release). |
| Touch strip | pitch bend; touch note 12. |
| User button | controller 59, on both ports. |

Must handle: **notes 0 to 12 from the Push are finger-touch signals, not playing**, and must never sound anything. Active sensing arrives constantly on both ports.

## MPK49 (preset name not given)

| Thing | Seen |
|---|---|
| Keys | channel 1, lowest key note 36, highest note 84 |
| Pads | channel 2 (one on channel 3), with pad pressure. Notes seen: 60, 62, 64, 65, 71, 74, 76, 77, 78. **Only 7 different notes from 12 pads in step 1**, and most hits read between 1 and 38 out of 127. |
| 8 knobs | controllers 22 to 29, left to right, ordinary 0 to 127 |
| Faders | controllers 13 to 19 seen, full range. **Seven, not eight**: one fader sent nothing (likely controller 12, not confirmed). |
| 8 buttons | controllers 32 to 39, one 127 per press |
| Transport | rewind 115, fast forward 116, stop 117, play 118, record 119: already in controller mode, so **no extra browser permission is needed** |
| Other | sends MIDI clock all the time (most of its 5,818 messages) |

Three things the profile has to deal with:

1. **Jittering knobs.** Controller 25 (knob 4) sent values on its own in every one of the 13 steps, wandering across about 7 values (76 to 83). Controllers 22, 26 and 27 did the same more quietly. Mapped as-is, knob 4 would keep nudging whatever it controls, and Learn would grab it instead of the control Justin moved.
2. **The pads can't be fixed in advance.** The notes are not a standard drum layout, five of twelve pads didn't register, and the preset is unknown. A ready-made pad layout would be a guess.
3. **Soft pads.** Hits arriving at 1 to 38 would play the drum pads very quietly.

## What changes in the build because of this

- **Deliberate-move rule** for every knob and fader: a control is ignored until it moves clearly (more than its own wobble), then followed closely, then ignored again once it rests. Learn uses the same rule.
- **MPK49 pads are taught once** ("Teach pads": hit your 16 pads in order, about 30 seconds, saved on the device), instead of a fixed preset layout. This replaces the "one named preset" part of C4 for pads only. Keys, knobs, faders, buttons and transport are still automatic.
- **Full level switch** per controller: every pad hit plays at full strength. Off by default.
- Push touch notes 0 to 12, active sensing and incoming clock are ignored.
- No extra permission is asked for (C4 as approved).
