---
name: research
description: Research a topic from the registry. Branches on exploratory (curiosity-driven understanding) and procedural (constraints, parameter tuning, step-by-step execution). Produces a QA-verified, source-by-source dossier ready for a fresh teaching, writing, or planner sub-agent.
---

# Research

Plan first, gather broadly within budget, _prune_ aggressively, write a source-by-source _dossier_, verify with _QA_, and _handoff_ cleanly.

Follow the **clarity gate**, **QA**, and **handoff** rules in [`../../AGENTS.md`](../../AGENTS.md).

## 1. Gate

Confirm these fields in the **confirmed checklist** before searching:

| Field | What to confirm | Default |
|---|---|---|
| **Goal** | End objective this research serves | Ask |
| **Mode** | **Exploratory** (broad/deep understanding, e.g., types & origins of cheese) or **Procedural** (constraints, parameter tuning, step-by-step execution, e.g., FEA workflow) or both | Ask |
| **Questions** | Specific curious questions, sub-directions, or target steps (offer starter prompts when the topic is new to the human) | Ask |
| **Sources** | Any source restrictions (e.g., peer-reviewed only, official docs only) | All sources accepted |
| **Budget** | Time limit (e.g., 15 min) and/or minimum source count target (e.g., 20, 100, 1,000+) | Ask |
| **Output** | Chat reply or file path(s) | Ask |
| **Handoff** | Fresh downstream branch(es): `teaching`, `writing`, `planner`, or `none` | Ask |

**Completion criterion:** Every row is explicitly confirmed (or `[waived: default]`) and the human approved the checklist.

## 2. Plan

1. Split the goal and questions into concrete sub-topics.
2. For **procedural** research, enumerate constraints, inputs, tunable parameters, edge cases, and expected step sequence (`A, B, C, ...`).
3. Map search queries to hit the confirmed **budget**.

**Completion criterion:** Every question maps to at least one planned query cluster.

## 3. Gather and prune

1. Collect relevant sources up to the confirmed **budget** (time and/or count). If tool or runtime limits cap the target, log the exact count reached and the reason.
2. Test every candidate source on three axes: **valid**, **relevant to goal/questions**, and **substantive** (credible, clear, non-redundant).
3. **Prune** junk, filler, duplicates, and off-topic material.
4. Re-plan and run targeted follow-up searches for any sub-topic left thin after pruning.

**Completion criterion:** Every sub-topic has substantive kept sources, the budget is met (or shortfall explicitly logged), and pruned patterns are recorded.

## 4. Dossier

Write two sections (plus section 3 when handing off):

1. **Summary** — Confirmed goal, mode, questions, budget used (time, scanned vs. kept count), and open gaps.
2. **Source-by-source breakdown** — For **every** kept source (`Source A`, `Source B`, ...), write beside it:
   - **Title & URL/DOI**
   - **Findings** — detailed takeaways from reading the source
   - **Why important** — concrete value to the goal or questions
   - **Limitations** — weaknesses, caveats, outdated parts, or why portions are unimportant
   - **How it helps** — specific use for the goal, writing, teaching, or step-by-step plan
3. **Handoff packet** *(if branching)* — Deduplicated synthesis keyed to the goal/questions, unresolved contradictions, and rejected source patterns.

**Completion criterion:** Every kept source carries all five fields; every claim traces to a listed source.

## 5. QA

Dispatch a fresh **QA sub-agent** with only the output and this checklist:

- [ ] Matches confirmed goal, mode, and every question/step target.
- [ ] Budget met (or shortfall transparently logged).
- [ ] Junk, filler, duplicates, and off-topic sources pruned; gaps re-searched.
- [ ] Every kept source has all five **dossier** fields with traceable claims.
- [ ] Handoff packet is clean and self-contained (when branching).

Fix or re-search every failed item before reporting done.

**Completion criterion:** Every QA check passes.

## 6. Handoff

Run the **clarity gate** for the chosen downstream target, then dispatch a **fresh sub-agent** with only the handoff packet and target `SKILL.md`:

- **Teacher** → [`../teaching/SKILL.md`](../teaching/SKILL.md)
- **Writer** → [`../writing/SKILL.md`](../writing/SKILL.md)
- **Planner** → [`../planner/SKILL.md`](../planner/SKILL.md)

**Completion criterion:** Downstream gate passed and fresh sub-agent dispatched with clean context (or `none` confirmed).
