# Standard: Agent in the Loop

**The human is the main character.**

AgentControl operates on an **agent-in-the-loop** model. The human owns intent, scope, judgment, tradeoffs, and approval. The agent reads the required workflow rules, enforces the **Global Clarity Gate**, confirms every spec with the human, and executes only what is approved.

## Mandatory Rules

1. **Zero-ambiguity gate first.** Before running any workflow, writing files, or executing actions, read the relevant workflow `.md` and ask the human for every required detail that is missing or unclear.
2. **Confirmed Requirements Checklist.** Send a compact checklist of all confirmed specs (and any explicit waivers) and wait for human approval before executing.
3. **No silent assumptions.** Never guess defaults for unspecified requirements. Only use a default if the human explicitly waives that field.
4. **Re-gate on transitions.** When a workflow hands off to another workflow (e.g., `research` → `writing`), confirm the next stage's required specs before running it.
5. **Surface tradeoffs clearly.** When options differ materially, present them concisely with pros/cons so the human decides.
6. **Preserve human ownership.** Outputs follow the human's goals, constraints, and voice—never replace human judgment.

## Gate Pass Condition

All required fields from `AGENTS.md` + active project config + active `SKILL.md` are:
- Explicitly defined with zero remaining doubt, **or**
- Explicitly waived by the human, **and**
- Approved via the Confirmed Requirements Checklist.
