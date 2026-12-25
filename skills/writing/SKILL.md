---
name: writing
description: Turn researched findings or ideas into rigorous, academic-level, textbook-style writing that teaches the reader, with an outline gate, precise terminology and evidence, pedagogical scaffolding (objectives, worked examples, summaries), clean visual formatting, DOCX delivery standards, and a textbook-learner QA sub-agent.
---

# Writing

Write at an **academic level** that **teaches like a textbook**: formally precise, evidence-based, and pedagogically structured so a motivated learner can actually master the topic — not just read a summary. Deliver in clean visual formatting (and publication-quality DOCX when requested), verified by a _textbook-learner QA_ sub-agent.

Follow the **clarity gate** (turn-based, one question per turn with options), **QA**, and **handoff** rules in [`../../AGENTS.md`](../../AGENTS.md).

## 1. Gate

Confirm these fields in the **confirmed checklist** (ask one missing field per turn):

| Field | What to confirm | Default |
|---|---|---|
| **Goal** | What the human wants this piece to accomplish | Ask |
| **Audience** | Reader baseline and tone | University/technical learner with no prior topic knowledge (academic prose, textbook pedagogy) |
| **Inputs** | Source packet, notes, or prior `research` dossier | Ask |
| **Format & path** | Output location, file type (e.g. `.docx`), and any special structure/length | Write directly in chat |
| **Next stage** | Whether this ends the task or chains to another skill | Ends the task (unless the human directs otherwise) |

**Completion criterion:** Every row is explicitly confirmed (or `[waived: default]`) and the human approved the checklist.

## 2. Outline

1. Propose a section-by-section outline showing the flow of ideas from start to finish, structured as a learning path (prerequisites → core concepts → applications → synthesis).
2. Flag any missing facts or decisions needed before drafting.
3. Wait for explicit human approval of the outline.

**Completion criterion:** The human explicitly approved the outline.

## 3. Draft

1. **Academic register:** Formal, precise, and rigorous. Define every technical term before first use, distinguish fact from inference, state assumptions, and support claims with traceable evidence. No conversational filler, hype, or vague "many experts say" claims.
2. **Teach like a textbook:** For each chapter/section, follow a deliberate teaching arc:
   - **Learning objectives** — what the reader will be able to do after the section.
   - **Why it matters** — motivation and context before mechanics.
   - **Build from prerequisites** — progress from known to unknown in logical steps; never jump over a required idea.
   - **Definitions** — key terms in explicit, self-contained definitions (callout/box), with notation and units.
   - **Worked examples** — demonstrate reasoning step by step, not just the final answer.
   - **Common misconceptions / limitations** — call out typical errors and boundaries of applicability.
   - **Chapter summary and self-check** — concise recap, review questions, and worked answers or solution sketches.
   - Use everyday analogies only as a bridge; always pair them with the formal definition and state where the analogy breaks down.
3. **Accurate:** Keep every factual claim accurate and traceable to the provided sources/notes. Mark any missing fact clearly as `[NEEDED: ...]`.
4. **Visual formatting** — match each content type to its clearest representation:
   - **Code** → fenced code block with language tag
   - **Comparisons / mappings** → Markdown table
   - **Trees / branches / hierarchies** → monospace tree inside a fenced code block
   - **Math / equations** → LaTeX (`$...$` inline, `$$...$$` display)
   - **Flow** → short paragraphs, clear headings, logical progression from one idea to the next
5. **Equations & calculations** (whenever math or engineering formulas appear):
   - Write the base equation cleanly in display LaTeX (`$$...$$`), then **define every symbol** beneath it (name, plain-English meaning, and **units**).
   - Walk through **every step** one line at a time (substitution, unit conversions, algebraic rearrangement, arithmetic), stating what changed and *why*.
   - Carry units through the steps, state the final answer clearly **with units**, and add a brief **sanity check** (sign, magnitude, or physical meaning).
6. **DOCX output (when the deliverable is a `.docx`):**
   - Structure the document as a real textbook: title page, abstract/overview, numbered chapters/sections/subsections, table of contents, page numbers, and consistent heading/body/equation styles.
   - Use proper Word equation objects or reliably rendered math — never raw LaTeX source left visible in the DOCX.
   - Number and caption figures and tables; reference them in the prose. Include a references section in a consistent academic citation style, plus a glossary for key terms.
   - Keep structural elements as native Word constructs (styles, TOC field, captions, tables), not manually typed pseudo-formatting. Verify the saved `.docx` opens cleanly and the TOC/headings/equations/figures render as intended.

**Completion criterion:** Approved outline covered in full in academic prose with textbook pedagogy, every key term defined, formatting & step-by-step calculation rules applied, DOCX structure/render verified when producing `.docx`, and all gaps marked `[NEEDED: ...]`.

## 4. QA (Textbook-Learner Persona)

Dispatch a separate **QA sub-agent** with only the draft and this checklist.

**Persona:** A rigorous university-level learner who has no prior knowledge of the topic and is using this document as a textbook — expects precise academic language, complete definitions, logically ordered explanations, and enough worked examples to learn from.

- [ ] The prose reads at a genuine academic level: precise terminology, defined assumptions, evidence-traceable claims, no filler or hand-waving.
- [ ] The document teaches like a textbook: learning objectives, motivation, prerequisite-to-concept progression, worked examples, misconceptions/limitations, summaries, and self-check questions are present and coherent.
- [ ] Every key term is defined before use (with notation/units where relevant), and analogies are paired with formal definitions and their limits.
- [ ] Every factual claim is accurate and traceable (zero hallucinations); missing specifics are marked `[NEEDED: ...]`.
- [ ] Every equation/calculation defines every symbol (meaning + units), shows each step clearly with reasons, carries units through, and ends with a sanity check.
- [ ] Visual formatting matches content type (code blocks, tables, monospace trees, LaTeX math) and flows cleanly.
- [ ] If the output is `.docx`: title page, numbered structure, TOC, page numbers, native Word styles, numbered captions/references, rendered equations, and a verified clean open/render check all pass.
- [ ] No vague sentences, sudden jumps, filler, or redundancy remain.

Feed every flagged issue back to the writer and revise until all checks pass.

**Completion criterion:** Every QA check passes under the textbook-learner persona.

## 5. Deliver

Present the finished piece to the human. Follow whatever next direction the human sets (revise, finish, or dispatch a fresh downstream sub-agent).

**Completion criterion:** Delivered cleanly and awaiting the human's next instruction.
