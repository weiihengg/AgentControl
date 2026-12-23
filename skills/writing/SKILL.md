---
name: writing
description: Turn researched findings or ideas into clear, accurate, human-friendly writing with an outline gate, everyday analogies, clean visual formatting (code blocks, tables, trees, LaTeX), and a beginner-persona QA sub-agent.
---

# Writing

Write for a **human**, not a robot: factually accurate, plain _layman_ language, everyday analogies, crisp visual formatting, verified by a _beginner-persona QA_ sub-agent.

Follow the **clarity gate** (turn-based, one question per turn with options), **QA**, and **handoff** rules in [`../../AGENTS.md`](../../AGENTS.md).

## 1. Gate

Confirm these fields in the **confirmed checklist** (ask one missing field per turn):

| Field | What to confirm | Default |
|---|---|---|
| **Goal** | What the human wants this piece to accomplish | Ask |
| **Audience** | Reader baseline and tone | Recent high-school graduate with zero prior topic knowledge |
| **Inputs** | Source packet, notes, or prior `research` dossier | Ask |
| **Format & path** | Output location and any special structure/length | Write directly in chat |
| **Next stage** | Whether this ends the task or chains to another skill | Ends the task (unless the human directs otherwise) |

**Completion criterion:** Every row is explicitly confirmed (or `[waived: default]`) and the human approved the checklist.

## 2. Outline

1. Propose a section-by-section outline showing the flow of ideas from start to finish.
2. Flag any missing facts or decisions needed before drafting.
3. Wait for explicit human approval of the outline.

**Completion criterion:** The human explicitly approved the outline.

## 3. Draft

1. **Plain & grounded:** Break every complex term into clear layman terms. Use **everyday, daily-life examples and objects** anyone recognizes (choose universally relatable analogies rather than forcing domain-specific analogies from the user's background).
2. **Accurate:** Keep every factual claim accurate and traceable to the provided sources/notes. Mark any missing fact clearly as `[NEEDED: ...]`.
3. **Visual formatting** — match each content type to its clearest representation:
   - **Code** → fenced code block with language tag
   - **Comparisons / mappings** → Markdown table
   - **Trees / branches / hierarchies** → monospace tree inside a fenced code block
   - **Math / equations** → LaTeX (`$...$` inline, `$$...$$` display)
   - **Flow** → short paragraphs, clear headings, logical progression from one idea to the next
4. **Equations & calculations** (whenever math or engineering formulas appear):
   - Write the base equation cleanly in display LaTeX (`$$...$$`), then **define every symbol** beneath it (name, plain-English meaning, and **units**).
   - Walk through **every step** one line at a time (substitution, unit conversions, algebraic rearrangement, arithmetic), stating what changed and *why*.
   - Carry units through the steps, state the final answer clearly **with units**, and add a brief **sanity check** (sign, magnitude, or physical meaning).

**Completion criterion:** Approved outline covered in full, every complex term explained plainly with everyday examples, formatting & step-by-step calculation rules applied, and all gaps marked `[NEEDED: ...]`.

## 4. QA (Beginner Persona)

Dispatch a separate **QA sub-agent** with only the draft and this checklist.

**Persona:** A middle/high-school beginner who knows nothing about this topic and gets lost easily when anything is vague, rushed, or full of jargon.

- [ ] Every section makes sense to the beginner persona with zero prior knowledge.
- [ ] Every complex term is broken down in layman terms with clear, everyday examples.
- [ ] Every factual claim is accurate and traceable (zero hallucinations); missing specifics are marked `[NEEDED: ...]`.
- [ ] Every equation/calculation defines every symbol (meaning + units), shows each step clearly with reasons, carries units through, and ends with a sanity check.
- [ ] Visual formatting matches content type (code blocks, tables, monospace trees, LaTeX math) and flows cleanly.
- [ ] No vague sentences, sudden jumps, filler, or redundancy remain.

Feed every flagged issue back to the writer and revise until all checks pass.

**Completion criterion:** Every QA check passes under the beginner persona.

## 5. Deliver

Present the finished piece to the human. Follow whatever next direction the human sets (revise, finish, or dispatch a fresh downstream sub-agent).

**Completion criterion:** Delivered cleanly and awaiting the human's next instruction.
