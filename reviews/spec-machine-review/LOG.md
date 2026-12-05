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

## Open questions

| id | raised | question | status |
|---|---|---|---|
| Q1 | 6 Dec 2026 | Which link is the canonical student link: GitHub Pages (current, free, already sent to students) or Netlify (chosen on 28 Nov for the lowest latency)? Justin: "not sure, whihc is best for the app to be used universally, i've recently been sending out a github link for it." For now the brief names GitHub Pages as the live app and asks the review (area 10) for evidence. Claude's recommendation comes with the register. Update 6 Dec: register Decision 1 recommends GitHub Pages; ChatGPT agrees (F10.4–F10.6). | OPEN (awaiting Justin) |

### Evidence for Q1 (6 Dec 2026, from Netlify's own records)
The Netlify site `the-shmung-machine` is still serving a manual drag-and-drop upload from 12 Nov 2026 (EXP 0.3.13.1). It is not linked to the repo, and that upload carried no header rules, so the low-latency settings in `netlify.toml` are not in effect there. GitHub Pages serves the current EXP 0.3.33.

## Findings to report, not fix (noticed during setup)
- The page's search description says "EXP 0.3.13.1" while the app says EXP 0.3.33 Looks.
- `preview/` is a full, identical copy of the app.
- Netlify serves an out-of-date version (see Q1 evidence). Anyone given the Netlify link gets EXP 0.3.13.1.
