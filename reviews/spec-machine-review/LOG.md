# Decision log — whole-machine review

Newest at the bottom. Justin's words are quoted exactly. Open questions stay open until he answers them; silence is not approval.

| id | date | decision | Justin's words |
|---|---|---|---|
| D1 | 5 Dec 2026 | Specs and briefs are always maintained, as a standing rule (also in CLAUDE.md). | "always maintain specs and briefs" |
| D2 | 6 Dec 2026 | Set up a Claude ⇄ ChatGPT review loop for the Shmung Machine, with this whole-machine review as the first item, covering ten areas. | "Set up a Claude ⇄ ChatGPT review-and-refinement loop for my Shmung Machine" |
| D3 | 6 Dec 2026 | Build the review process from Justin's description, not by copying the Garden's. The Shmung Machine gets its own, simpler process. | "build from the description i think, this is a separate app and needs it's own prcesses. this app is much simpler in some ways i think, assess, review amd feedback." |
| D4 | 6 Dec 2026 | The working branch is `reviews-setup`. | "sur" |

| D5 | 6 Dec 2026 | Justin asked Claude to run the loop end to end, cutting out unnecessary steps for him. Claude set the ChatGPT project's instructions, ran review 1 in ChatGPT, saved the reply and had an Opus agent check every finding against the code. | "i need you to do everything possible so i don't have to do unnecessary button pushing" |
| D6 | 6 Dec 2026 | Review docs pushed to `main` (docs only; all 34 app files confirmed unchanged). | "push docs" |
| R1 | 6 Dec 2026 | REVIEW-1-chatgpt.md saved. REVIEW-1-register.md drafted: 117 rows (2 new findings by Claude, C1 and C2), 7 Must fixes, 8 decisions for Justin. Status: WAITING FOR JUSTIN. | — |
| D7 | 6 Dec 2026 | Answers to the register's decisions: (1) GitHub Pages is the student link; no notice needed for Netlify; (2) build the complete quantise vision (strength %, swing-aware, re-quantise); (3) autosave while playing only if it's guaranteed musical and never interrupts a performance; (4) Claude's recommendation for shared devices (student-code prefix on saves + "download your file at the end" routine); (5) all Looks on phones, which supersedes 16 Nov "phones use the Garden Look only"; (7) MIDI device choice and mapping first, then note repeat; (8) Daybreak stays the default view. Decision 6 (offline) still open. The register itself is not yet approved. | "1 at this point only a few people access shmiung machine, no update notice required,. 2 build the complete vision. 3 only if it's guarannteeed to be musical and not interrupt performances etc. 4 go with rec. 5 have all looks. 6 not sure, an offline copy is possible anyway isn't it, answer before anything else. 7 yes. 8 yes." |
| D8 | 6 Dec 2026 | Register approved. Offline: the "newest when online" middle path (Q6 closed). Netlify becomes the main student link, linked to the repo; GitHub Pages stays as an identical backup (supersedes D7-1, Q1 closed). Batch 1 spec written to BATCH-1-SPEC.md. | "register approved, go middle path and include newest when online, use netlify it seems stabl and useful option, answer before anything else." |
| B1 | 6 Dec 2026 | Batch 1 (B1–B10) built on `batch-1-corrections` by a Claude builder agent, with a regression suite in `tests/` (results in `tests/reports/batch-1/`). B3 shipped as specified (saves while playing), not the fallback: the timing test found no late or dropped hits from saving. Two build choices change how saves are stored, recorded in BATCH-1-SPEC.md "Build notes". Not yet independently checked; nothing pushed to `main`. | — |
| B1-fix | 6 Dec 2026 | Independent check (2b1c6f3): B1–B10 pass, one Must (two tabs lost pad sounds) and four Shoulds introduced by the batch. All fixed on `batch-1-corrections` (corrections only), with regression tests; see BUILD-REPORT.md "Fixes after independent check". Not yet re-checked independently; nothing on `main`. | — |
| R2 | 6 Dec 2026 | Batch 1 built (Opus, self-check) and independently checked (Fable): first check found 1 Must (two tabs lost pad sounds) + 5 Shoulds; all fixed; re-check PASS, suite 27/27. Leftover Could: Cancel wraps in an ~820 px Studio window. B3 at 4× slowdown: 2/1932 missed with autosave on vs 3/1936 off, one miss 0.11 s from a save — reported to Justin for his call on the 'guaranteed' rule. Awaiting Justin's preview and "push". | — |
| D9 | 6 Dec 2026 | Batch 1 (EXP 0.3.34 Corrections) published to `main` after a pre-publish suite run (27/27). Autosave while playing ships as built (Claude's recommendation; Justin approved the batch with "push" and didn't choose the fallback). GitHub Pages confirmed serving 0.3.34. An earlier docs-only merge to main by Justin's account (PR #2, 01:40) was folded in; no app change was lost. Netlify still serves the 12 Nov upload until it's linked (needs Justin's click). | "push" |
| D10 | 6 Dec 2026 | Batch 2 framework approved with all four recommendations: the echo display shows the real echoes; Essentials-first layout; Daybreak only for now; two smaller batches (2a then 2b), each previewed. Claude routes agent models automatically (Fable for design and checks, Opus for engines); the chat model stays wherever Justin leaves it. | "go" |
| B2a-A1 | 6 Dec 2026 | A1 (slow-laptop dropouts) built on `batch-2` by an Opus agent (self-check only). Cause: 0.1 s scheduling queue on a main-thread timer, starved by screen redraws at 4×. Fix: deeper self-adjusting queue, catch-up keeps playable steps, chokes cut on the beat, queued hits cancelled on Stop/tempo change. Acceptance test 0 missed / 0 late (3 runs normal, 3 runs 4×). One audible difference: chokes no longer cut 58–78 ms early. Details in tests/reports/batch-2a/A1-REPORT.md. Next: A2 + A3, then one independent check. Nothing on `main`. | — |

## Open questions

| id | raised | question | status |
|---|---|---|---|
| Q1 | 6 Dec 2026 | Which link is the canonical student link: GitHub Pages (current, free, already sent to students) or Netlify (chosen on 28 Nov for the lowest latency)? Justin: "not sure, whihc is best for the app to be used universally, i've recently been sending out a github link for it." For now the brief names GitHub Pages as the live app and asks the review (area 10) for evidence. Claude's recommendation comes with the register. Update 6 Dec: register Decision 1 recommends GitHub Pages; ChatGPT agrees (F10.4–F10.6). | CLOSED 6 Dec (D8): Netlify main, GitHub Pages backup |

### Evidence for Q1 (6 Dec 2026, from Netlify's own records)
The Netlify site `the-shmung-machine` is still serving a manual drag-and-drop upload from 12 Nov 2026 (EXP 0.3.13.1). It is not linked to the repo, and that upload carried no header rules, so the low-latency settings in `netlify.toml` are not in effect there. GitHub Pages serves the current EXP 0.3.33.

## Findings to report, not fix (noticed during setup)
- The page's search description says "EXP 0.3.13.1" while the app says EXP 0.3.33 Looks.
- `preview/` is a full, identical copy of the app.
- Netlify serves an out-of-date version (see Q1 evidence). Anyone given the Netlify link gets EXP 0.3.13.1.
