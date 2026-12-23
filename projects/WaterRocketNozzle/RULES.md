# Project Rules & Guardrails

1. **Clarity Gate:** Never guess undefined geometry, operating pressure, or optimization criteria. Ask **one question per turn**, stop, wait for confirmation, and record the locked answer in `PROJECT.md`.
2. **Live Checklist Discipline:** Follow **done one → tick one with proof → next** in `CHECKLIST.md`. Every checked box must cite a concrete file path, screenshot, or logged numeric output.
3. **Cua Driver Isolation:** Run Ansys Workbench/Fluent on a dedicated virtual desktop (e.g., Desktop 2) via background AX actions wherever possible; escalate to foreground only when a control refuses background input.
4. **Evidence-Based Step Gates:** Never advance from CAD → Mesh → Steady Screening → Transient VOF without verifying saved artifacts and passing the quantitative threshold for that stage.
5. **No Silent Drift or Unverified Numbers:** All reported thrust, $C_d$, $y^+$, and GCI values must be read directly from Fluent exports or scripts—never estimated or extrapolated from incomplete runs.
6. **Independent QA Gate:** Keep `[ ] QA sub-agent` unchecked until a fresh QA pass verifies all five accuracy gates and the final report against `DEFINITION_OF_DONE.md` (unless explicitly waived by the user).
