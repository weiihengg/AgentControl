# AgentControl

HTTP-distributed rules, skills, and project configurations for AI agents (**agent-in-the-loop**).

## Start here

Read [`./registry.json`](./registry.json) and [`./AGENTS.md`](./AGENTS.md). Every workflow begins at the **clarity gate** defined in `AGENTS.md`, verifies completion with a **QA sub-agent**, and dispatches downstream stages as **fresh sub-agents**.

## Endpoints

| Path | Format | Role |
|---|---|---|
| `./registry.json` | JSON | Discovery manifest |
| `./backup.json` | JSON | Single-file compiled fallback (auto-built on push to `main`) |
| `./AGENTS.md` | Markdown | Entry sequence, clarity gate, QA, handoffs, maintenance |
| `./index.html` | HTML | Agent-only index (no human UI) |
| `./skills/{id}/SKILL.md` | Markdown | Reusable workflow & Definition of Done |
| `./projects/{id}/project.json` | JSON | Project configuration |
| `./projects/{id}/AGENTS.md` | Markdown | Project rules |
| `./references/{file}` | Markdown | Shared standards |

Live Pages URL: `https://weiihengg.github.io/AgentControl/`
