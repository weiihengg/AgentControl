---
name: cua
description: Run long (10+ hour) continuous Computer-Using Agent workflows via `cua-driver` MCP with a main orchestrator, fresh worker sub-agents, user-chosen local backup folder, evidence-based step gates, stall watchdogs, generous screenshots, alternate-approach retries, and user-defined QA.
---

# CUA (Long-Run MCP Workflow)

Drive **10+ hour continuous GUI/desktop/browser runs** without losing context, drifting, or flooding the main agent.

- **Main agent (Orchestrator):** Owns `plan.md`, `state.md`, `log.md`, and `[ ]` → `[x]` gates. Never runs long raw click/screenshot loops itself.
- **Worker sub-agent(s):** Fresh context per step (or bounded slice). Drives `cua-driver` MCP, saves screenshots and outputs to disk, returns a compact packet.

Follow the **clarity gate**, **QA**, and **handoff** rules in [`../../AGENTS.md`](../../AGENTS.md).

## 1. Gate

Confirm these fields in the **confirmed checklist** before launching any worker:

| Field | What to confirm | Default |
|---|---|---|
| **Goal** | End objective the 10+ hour run must achieve | Ask |
| **Steps & gates** | Ordered `Step 1..N` with **binary, evidence-based pass criteria** (`[ ]`) | Ask |
| **Project folder** | Local folder path where `plan.md`, `state.md`, `log.md`, `screenshots/`, and `artifacts/` live | Ask (never assume silently) |
| **Heartbeat** | Watchdog cadence checking progress toward the current gate (not a hard deadline) | Every `15 min` or `~15–20` UI actions |
| **Retry cap** | Max distinct approaches when stuck on one blocker before logging `BLOCKED` | `3` distinct approaches |
| **QA cadence & depth** | When QA runs (`none`, `final only`, `major gates`, `every step`) and depth (`light`, `standard`, `strict`) | Ask (user decides) |
| **Desktop & indicators** | **Desktop 2** (second OS desktop/workspace) — never a virtual display — with the CUA **agent synthetic mouse** (never the user's physical mouse) and visible agent cursor + status pill | Required: Desktop 2, agent mouse, `agent_cursor` + status pill **ON** |
| **Stop boundaries** | Actions requiring pause/escalation (CAPTCHA/2FA, payments, irreversible deletes, external sends, login walls) | Pause & escalate on all |
| **Run budget** | Target runtime or stop condition (e.g., 10+ hours, max hours, or all gates `[x]`) | Ask |

**Completion criterion:** Every row is explicitly confirmed (or `[waived: default]`) and the human approved the checklist.

## 2. Initialize Project Folder & Driver

1. Create the user-chosen folder structure:

```text
<project-folder>/
├── plan.md        # Goal, stop boundaries, QA setting, ordered Step 1..N gates ([ ] / [x])
├── state.md       # Tiny rolling resume card: current step, last verified state, active app/window, next exact action, blockers
├── log.md         # Append-only checkpoint log (timestamp, step, outcome, evidence path)
├── screenshots/   # Timestamped screenshots on success, milestones, AND errors/stucks
└── artifacts/     # Real task outputs, exports, and downloaded files
```

2. Confirm `cua-driver` MCP health before dispatching workers (e.g., `health_report`, `list_apps` / `list_windows`; verify exact tool names against the connected MCP server).
3. **Use Desktop 2 — never a virtual display before any app actions:**
   - Switch to **Desktop 2** (the second OS desktop/workspace: macOS Space 2, Windows virtual desktop 2, or Linux workspace 2) and launch target apps there.
   - **Hard rules:**
     - **Never use a virtual display** (no `agent_display`, no Xvfb/headless display, no separate virtual session).
     - **Never move the user's physical mouse** or click with the host pointer. All pointer movement/clicks must go through the CUA driver's **synthetic agent mouse**.
     - If Desktop 2 cannot be confirmed, **stop and ask the human** rather than acting on the user's primary desktop (Desktop 1).
4. **Enable visible working indicators:** Keep `cua-driver`'s synthetic **agent cursor overlay (virtual mouse) and session status pill ON** throughout the run — enable and show the full visual status of the virtual mouse and session (ensure `agent_cursor` is not disabled/`null` in config; call `set_agent_cursor_enabled(true)` if exposed by your MCP version) so the human can immediately see the agent moving, clicking, and actively working.

**Completion criterion:** Folder files exist with all gates `[ ]`, `cua-driver` MCP responds cleanly, **Desktop 2** is active (no virtual display), the **CUA agent mouse** (never the user's physical mouse) is the only pointer in use, and the agent cursor + status pill are confirmed ON and visible.

## 3. Orchestrator Loop (Main Agent)

Repeat until all gates are `[x]` or stop budget / hard boundary is hit:

1. Pick the **first unchecked `[ ]` gate** in `plan.md`.
2. Dispatch a **fresh Worker sub-agent** with only:
   - The current step, its exact gate pass criteria, and stop boundaries
   - `<project-folder>` paths + the relevant tail of `state.md`
   - Confirmed heartbeat cadence and retry cap
3. When the worker returns its **compact packet** (`status`, `actions_summary`, `evidence_paths`, `live_screen_summary`, `blockers`):
   - Update `state.md` and append one entry to `log.md`.
   - If the gate's pass criteria are met (and scheduled QA passes), tick `[x]` in `plan.md`.
   - **Major gate reset:** After ticking a major gate `[x]` (or whenever main context gets heavy), verify `plan.md` + `state.md` are current and continue from a **fresh orchestrator context** reading only those files.

**Completion criterion:** Orchestrator stays lean (no raw screenshot flooding) and `plan.md` + `state.md` always reflect disk reality.

## 4. Worker Execution Rules (`cua-driver` MCP)

Inside each worker's clean context window:

1. **Observe → Act → Verify** every meaningful action:
   - Prefer **accessibility tree / element indices** (`get_window_state`, `get_accessibility_tree`) before raw pixel coordinates — faster and less flaky.
   - **Fallback when accessibility is unavailable or incomplete:** switch to **screen recording / visual capture** (screenshots + pixel-coordinate actions) to observe and drive the app. Never stall or guess when the accessibility tree is missing, empty, or does not reflect the visible UI.
   - When using pixel clicks, always use a **fresh `capture_id`** from the latest observation; never reuse a stale `capture_id`.
   - Operate inside **Desktop 2** only (never a virtual display); use the **CUA synthetic agent mouse only** (never the user's physical mouse) and keep the **agent cursor overlay and status pill ON** so progress is always visible. Only call `bring_to_front` inside Desktop 2 when needed (never steal focus on the user's Desktop 1).
   - Confirm every key action actually changed the screen state before moving on.
2. **Screenshots liberally:** Save timestamped PNGs to `<project-folder>/screenshots/` — **on success, on key milestones, AND on errors/stucks** (e.g., `step01-milestone-login.png`, `step01-pass.png`, `step02-stuck-try1.png`). Keep raw images on disk and return only file paths + short observations in the packet.
3. **Heartbeat watchdog (15 min / ~15–20 actions — NOT a deadline):**
   - Ask: *Did I make measurable progress toward the current gate?*
   - **Yes** → append checkpoint to `log.md` and continue (do not rush or skip checks).
   - **No / stuck** → take a screenshot → diagnose → **plan an alternate approach** (never repeat the identical failing click) → retry up to the confirmed retry cap.
   - Still stuck after cap → save final error screenshot, mark `BLOCKED` in the packet, and stop the worker cleanly.
4. **Hard stop triggers:** Immediately screenshot, log, and halt on CAPTCHA/2FA, payments, irreversible deletes, external sends/posts, or missing credentials. Never bypass or guess.

**Completion criterion:** Worker returns a compact, evidence-linked packet with status `PASS`, `BLOCKED`, or `ESCALATE`.

## 5. QA (User-Defined)

Run QA **only** at the cadence and depth confirmed in Section 1:

- **`none`:** Skip separate QA; rely on the worker's evidence paths and gate criteria.
- **When scheduled (`final only`, `major gates`, or `every step`):** Dispatch a fresh **QA sub-agent** with only:
  - The gate pass criteria from `plan.md`
  - Saved files in `screenshots/` and `artifacts/`
  - The confirmed depth (`light` checklist / `standard` evidence audit / `strict` full-artifact review)
- Fix every failed check before ticking `[x]`.

**Completion criterion:** Scheduled QA passes (or `none` confirmed).

## 6. Recovery & Final Summary

- **Context loss / crash / restart:** Read `plan.md` + `state.md` (+ tail of `log.md`), capture one fresh live screenshot via `cua-driver` to verify actual screen state, then resume at the **first unchecked `[ ]` gate**. Never redo `[x]` work unless evidence is missing or broken.
- **Completion or escalation:** Write `<project-folder>/summary.md` listing:
  - Completed gates `[x]` and evidence paths
  - Any `BLOCKED` / `ESCALATE` items with screenshots and exact human action needed
  - Key outputs in `artifacts/` and total run duration

**Completion criterion:** `summary.md` exists and the final status is reported to the human.

## References

- [`cua-driver` MCP](https://github.com/trycua/cua/tree/main/libs/cua-driver) — cross-platform background GUI automation over MCP (`stdio`).
