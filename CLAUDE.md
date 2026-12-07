# Shmung Machine — rules for every Claude session

The Shmung Machine is Justin's single-file browser groovebox (`index.html`): an MPC in the browser, free for all his students. Justin directs the build. He doesn't code and doesn't want code explained. Give him plain-language steps, PASS/FAIL results and the decisions he needs to make.

Start every session by reading this file, `REVIEWS.md`, `USAGE.md` (build and usage log: size new work from it, add a row when a batch is published), and the `LOG.md` of any review folder you touch.

## The rules

1. **Push to `main` only when Justin says "push".** Nothing reaches `main` (and so the live app) without that word, typed by him, for that change.
2. **Push work in progress to a side branch at every milestone.** Sessions can vanish; unpushed work is lost work.
3. **Framework and approval before builds.** Any multi-step build starts with a short framework (aim, scope, numbered decisions, test plan) sent for approval. Build nothing until he says go.
4. **"Don't change anything else" means report, don't fix.** Anything else you notice goes in your report or a register. It is not changed.
5. **Silence is not approval.** An unanswered question stays open in the relevant `LOG.md` until he answers it.
6. **Preview before visual changes.** Show him what a visual change will look like (the `preview/` copy, a screenshot or a mock-up) before it goes live.
7. **Student-facing design must not look AI-generated.** It must be genuinely beautiful and look made by a person with taste.
8. **Specs and briefs are always maintained** (Justin, 5 Dec 2026: "always maintain specs and briefs"). When a decision changes the app, update the framework, brief and log in the same step. A step isn't done until its docs are.

## Also standing

- **Students appear only as codes** (2–3 characters, e.g. XY), never names, in the repo, the reviews or chat.
- **Corrections before features.** Fixes from an approved register are built first, then features. After that, one independent check by an agent that didn't build them, then Justin's "push".
- **Honest reporting.** Say which models, agents and checks were actually used, label each check "self-check" or "independent check", and name what wasn't run.

## The review loop

`REVIEWS.md` is the queue. Each review lives in `reviews/spec-<name>/`. ChatGPT reviews; Claude checks every finding against the code and writes the register; Justin approves. Full workflow:

1. Justin types "next review" in ChatGPT and pastes the reply here with "ChatGPT review".
2. Save it as `REVIEW-n-chatgpt.md` in that folder, exactly as pasted.
3. Check every finding against the code, and the live app where you can.
4. Write `REVIEW-n-register.md`: one row per finding, verdict **Accept / Accept in part / Already addressed / Contested**, each with evidence and a **Must / Should / Could** priority.
5. Update `LOG.md` and `REVIEWS.md` (status → WAITING FOR JUSTIN), push the side branch, and bring Justin the register for approval.
6. Fixes are built only after he approves the register.

Review files may go to `main` on Justin's "push docs". That push carries review files only, never app files, and you confirm afterwards that every app file is unchanged.
