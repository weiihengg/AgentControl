---
name: init-project
description: Initialize a local folder as a persistent project database for a research or long-term project. Use when starting a multi-phase project, setting up a local workspace folder, or locking rules, Definition of Done, and quality standards before execution.
---

# Init Project

Turn a human-chosen local folder into a self-contained **project database** that survives context resets and holds the project to explicit standards.

Follow the **clarity gate** (one question per turn), **sequential checklist**, and **QA sub-agent** rules in [`../../AGENTS.md`](../../AGENTS.md).

## 1. Live Checklist

Copy into chat before starting. Complete **one** unchecked `[ ]` item at a time; tick `[x]` with proof before moving to the next:

- [ ] **Gate** — every field confirmed (or `[waived: default]`) and checklist approved
- [ ] **Scaffold** — folder tree and four core files created
- [ ] **Seed** — confirmed goal, non-goals, rules, DoD, and quality bar written; supplied inputs placed in `inputs/`
- [ ] **QA sub-agent** — _cold-start teammate_ checks green (unless `[waived: no QA]`)
- [ ] **Handoff** — folder path, summary, and first unchecked task reported

## 2. Gate

Ask **one question per turn** using the starter prompts below where helpful.

| Field | Confirm | Default |
|---|---|---|
| **Folder path** | Exact local path for the database | Ask |
| **Goal & non-goals** | Primary objective and explicit _out-of-scope_ boundary | Ask |
| **Inputs & sources** | Existing files/links for `inputs/`, plus source rules (e.g., official docs / peer-reviewed only) | All credible sources |
| **Deliverables & next stage** | Target files in `outputs/` and downstream skill (`research`, `writing`, `cua`, `planner`, or `none`) | Ask |
| **Rules & standards** | Style, citations, naming, safety limits, budget, or hard constraints | `AGENTS.md` |
| **Definition of Done** | Binary, checkable outcome separating **must-have** from **nice-to-have** | Ask |
| **Quality standard & QA** | Rejection triggers, QA _persona_, depth (`light` / `standard` / `strict`), and cadence | Fresh QA at major gates |
| **Git tracking** | `git init` (+ `.gitignore`) or plain folder | Plain folder |

**Starter prompts (one per turn):**
- **Rules & standards:** *"What hard rules must this project follow (sources, citation/naming style, budget/time limit, or boundaries)?"*
- **Definition of Done:** *"What exact file(s) or observable state proves this is done — and which items are must-have vs. nice-to-have?"*
- **Quality standard:** *"What would make you immediately reject an output, and how strict should QA be (light checklist, standard evidence check, or strict full audit)?"*

**Completion criterion:** Every row above is explicitly confirmed or `[waived: default]`, and the human approved the checklist.

## 3. Scaffold & Seed

Create only the folders this project uses (add `screenshots/`, `data/`, etc. only when a downstream skill needs them):

```text
<project-folder>/
├── README.md        # Goal, non-goals, source rules, rules & standards, DoD, quality bar
├── checklist.md     # Ordered [ ] tasks ending with [ ] QA sub-agent and [ ] Handoff
├── state.md         # Rolling resume card: phase, last verified state, next action, blockers
├── log.md           # Append-only log: date, change, reason, evidence path
├── inputs/          # Raw user materials (read-only ground truth)
├── notes/           # Dossiers, source breakdowns, working drafts
└── outputs/         # Final QA-verified deliverables
```

If git tracking is confirmed, run `git init` and write a minimal `.gitignore` (secrets, `.env`, OS clutter, large temp files). Populate all four core files with the confirmed values (`state.md` starts at `Initialized` with `Blockers: None`; `log.md` records initialization).

**Completion criterion:** Every folder and core file exists, every confirmed field is written in full, and zero `TBC` placeholders remain.

## 4. QA Sub-Agent

Dispatch a fresh **QA sub-agent** with only `<project-folder>/` (`README.md`, `checklist.md`, `state.md`, `log.md`) and this checklist (unless `[waived: no QA]`):

**Persona:** A _cold-start teammate_ joining with zero chat history.

- [ ] `README.md` alone makes the goal, non-goals, and rules clear.
- [ ] Every Definition of Done item names a checkable artifact or observable state (must-have vs. nice-to-have split).
- [ ] Quality bar, rejection triggers, and QA depth/persona/cadence are explicit.
- [ ] `checklist.md` covers every confirmed deliverable and includes `[ ] QA sub-agent`.
- [ ] `state.md` and `log.md` accurately support immediate resume after a context reset.
- [ ] Only requested files exist (zero secrets or stray clutter; `.gitignore` present if git-initialized).

Resolve every failed check before ticking `[x]`.

**Completion criterion:** Every check above is green under the _cold-start teammate_ persona.

## 5. Handoff

Report `<project-folder>`, a concise summary of created files, and the first unchecked `[ ]` task (or dispatch the confirmed downstream skill as a fresh sub-agent after passing its gate).

**Completion criterion:** Handoff delivered; awaiting the human's next direction.
