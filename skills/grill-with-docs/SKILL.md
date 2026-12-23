---
name: grill-with-docs
description: Stress-test a plan, design, or heavy workflow before starting (detailed writing, deep research, 10+ hr CUA, or project init) to remove every ambiguity. Maps decisions as a design tree, asks one question per turn, sharpens fuzzy terms into GLOSSARY.md, and records hard-to-reverse decisions as ADRs.
---

# Grill with Docs

Adapted from Matt Pocock's `grill-with-docs` (`grilling` + `domain-modeling`), aligned with [`../../AGENTS.md`](../../AGENTS.md) (**one question per turn** overrides multi-question rounds).

Walk a **design tree** to empty the **frontier** before launching any heavy or ambiguous workflow, recording resolved language in `GLOSSARY.md` and high-stakes tradeoffs in `docs/adr/`.

## 1. Live Checklist

Copy into chat before starting. Complete **one** unchecked `[ ]` item at a time; tick `[x]` with proof before moving to the next:

- [ ] **Scope & storage** — confirm target topic and where docs live (temp for small tasks, project folder for long/important runs)
- [ ] **Grill design tree** — resolve every open branch one question per turn until the frontier is empty
- [ ] **Docs captured** — resolved terms written inline to `GLOSSARY.md`; qualifying decisions written to `docs/adr/` (created lazily only when needed)
- [ ] **QA sub-agent** — _clarity auditor_ confirms zero unresolved ambiguities or contradictions (unless `[waived: no QA]`)
- [ ] **Handoff** — shared understanding confirmed by human and ready for target workflow (`init-project`, `research`, `writing`, `cua`, or `none`)

## 2. Grill the Design Tree (One Question Per Turn)

1. Map the problem as a **design tree**: each decision branches into downstream decisions that depend on it.
2. Track the **frontier**: decisions whose prerequisites are already settled.
3. **Facts vs. decisions:** Look up facts from the filesystem/tools/web yourself (or dispatch a fresh read-only sub-agent). Bring only **decisions** to the human.
4. Ask **exactly 1 frontier question per turn**, then **STOP and wait**:

```text
❓ **<Short decision title>**: <Concise question + concrete options>

➡️ Recommended: <default option — reply "yes" to accept>
```

5. Each answer reshapes the tree and unlocks dependent questions. Repeat until the **frontier is empty** and the human confirms shared understanding.

**Completion criterion:** Every branch of the design tree is visited, every fact is verified from evidence, and zero decisions remain silently assumed.

## 3. Capture Docs Inline (Lazy Creation)

Create files **lazily** — write `GLOSSARY.md` only when the first canonical term is resolved, and `docs/adr/` only when the first ADR qualifies.

- **Challenge fuzzy terms:** When a word is vague, overloaded, or conflicts with `GLOSSARY.md`, propose a single canonical term and confirm it with concrete edge-case scenarios.
- **`GLOSSARY.md` (terms only):** Record each resolved term inline as it crystallizes. Keep it free of specs, task lists, or implementation details.
- **`docs/adr/NNNN-slug.md` (sparingly):** Create an ADR **only** when all three hold:
  1. **Hard to reverse** (changing later carries meaningful cost)
  2. **Surprising without context** (a future reader will ask *"why this way?"*)
  3. **Real tradeoff** (genuine alternatives existed and one was chosen for specific reasons)

  Keep each ADR short: **Context**, **Decision**, **Alternatives considered**, **Consequences**.

**Completion criterion:** Every resolved canonical term lives in `GLOSSARY.md` (if any), every qualifying tradeoff has an ADR (if any), and zero scratch/spec noise sits in `GLOSSARY.md`.

## 4. QA Sub-Agent

Dispatch a fresh **QA sub-agent** with only the decision summary + any created `GLOSSARY.md` / `docs/adr/` files (unless `[waived: no QA]`):

**Persona:** A _skeptical reviewer_ trying to break the plan with missing edge cases or fuzzy wording.

- [ ] Every open decision in the design tree is explicitly resolved or `[waived: default]`.
- [ ] Every term in `GLOSSARY.md` is crisp, unambiguous, and free of implementation details.
- [ ] Every ADR meets all three criteria (hard to reverse, surprising without context, real tradeoff).
- [ ] Zero contradictions remain between the agreed plan and the written docs.

Resolve every failed check before ticking `[x]`.

**Completion criterion:** Every QA check is green under the _skeptical reviewer_ persona.

## 5. Handoff

Present a compact summary of the locked understanding and created doc paths. Do **not** start the downstream heavy workflow until the human explicitly approves and passes that skill's gate.

**Completion criterion:** Shared understanding approved by the human; handoff ready.

## Source

- Adapted from [`mattpocock/skills` — `grill-with-docs`](https://github.com/mattpocock/skills) (`grilling` + `domain-modeling`).
