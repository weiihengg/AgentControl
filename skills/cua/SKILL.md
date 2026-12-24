---
name: cua
description: Run long (10+ hour) continuous Computer-Using Agent workflows via the latest `cua-driver` MCP with a mandatory version/tool preflight, main orchestrator, fresh worker sub-agents, overnight one-shot autonomy, user-chosen local backup folder, evidence-based step gates, stall watchdogs, generous screenshots/recording, alternate-approach retries, and user-defined QA.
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
| **Driver version & tool plan** | Installed `cua-driver` is the **latest release**, and the step plan uses only tools the latest version actually advertises (not stale names from memory/old docs). If outdated: stop and ask human to approve update first | Required: latest release + live tool plan |
| **Run mode (overnight / one-shot)** | Overnight/long runs execute **one-shot from first gate to final gate** with no mid-run pauses, check-ins, or approval requests; stop only on hard stop triggers, retry-cap `BLOCKED`, or missing human-only input | Overnight = one-shot autonomous |
| **Project folder** | Local folder path where `plan.md`, `state.md`, `log.md`, `screenshots/`, and `artifacts/` live | Ask (never assume silently) |
| **Heartbeat** | Internal watchdog cadence checking progress toward the current gate (not a deadline and never a pause point) | Every `15 min` or `~15–20` UI actions |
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

2. **Latest-version & tool preflight (mandatory before writing the step plan):**
   - Check installed vs latest: `cua-driver --version`, `cua-driver check-update --json --no-cache`, `cua-driver status`, `cua-driver doctor`.
   - If `update_available` is true, **stop and ask the human** to approve `cua-driver update --apply`. Never silently install/upgrade; never start planning or work on an outdated driver.
   - After an approved update, re-verify binary + daemon (`cua-driver --version`, `doctor`), then build the plan **only from the latest driver's advertised surface**: MCP `tools/list`, `describe <tool>`, and `get_guide({topic})`. Never assume tool names or arguments from older versions or from this file alone.
   - Surface to expect and use where advertised by the latest driver: packed MCP tools (`apps`, `computer`, `browser`, `recording`); `run_steps` (batch up to 64 known actions + one observation); `run_script` (QuickJS loops/branches/retries); `get_window_state` (`query`, `max_elements`, `max_depth`, `since:"latest"`, `screenshot_out_file`); `get_desktop_state`; `zoom`; `verify_state`; `get_guide`; `start_session` / `end_session`; cursor controls (`set_agent_cursor_enabled`, `set_agent_cursor_theme`, `set_agent_cursor_motion`); recording (`start_recording`, `get_recording_state`, `stop_recording`). Use legacy individual tools only if the connected server actually advertises them.
   - Confirm MCP health before dispatching workers (`tools/list` responds, `get_guide`/`doctor` clean, `list_apps` / `list_windows` where advertised).
3. **Use Desktop 2 — never a virtual display before any app actions:**
   - Switch to **Desktop 2** (the second OS desktop/workspace: macOS Space 2, Windows virtual desktop 2, or Linux workspace 2) and launch target apps there.
   - **Hard rules:**
     - **Never use a virtual display** (no `agent_display`, no Xvfb/headless display, no separate virtual session).
     - **Never move the user's physical mouse** or click with the host pointer. All pointer movement/clicks must go through the CUA driver's **synthetic agent mouse**.
     - **Never use `move_cursor` with `scope:"desktop"` or `delivery_mode:"foreground"`** (real OS pointer). If the driver hints/refuses because foreground input is required, stop and escalate to the human.
     - If Desktop 2 cannot be confirmed, **stop and ask the human** rather than acting on the user's primary desktop (Desktop 1).
4. **Enable visible working indicators:** Keep `cua-driver`'s synthetic **agent cursor overlay (virtual mouse) and session status pill/badge ON** throughout the run — enable and show the full visual status of the virtual mouse and session (call `set_agent_cursor_enabled(true)` if exposed; verify cursor theme/motion/visibility via `set_agent_cursor_theme` / `set_agent_cursor_motion` / `get_agent_cursor_state` where advertised) so the human can immediately see the agent moving, clicking, and actively working.

**Completion criterion:** Folder files exist with all gates `[ ]`; installed driver is the latest release; the step plan uses only live-advertised tools; `cua-driver` MCP responds cleanly; **Desktop 2** is active (no virtual display); the **CUA agent mouse** (never the user's physical mouse) is the only pointer in use; and the agent cursor + status pill/badge are confirmed ON and visible.

## 3. Orchestrator Loop (Main Agent)

**Overnight / one-shot rule:** Once the human approves the checklist, an overnight/long run executes **one-shot from start to finish**. The orchestrator chains every gate and worker handoff automatically without pausing for human check-ins, progress summaries, or per-gate approval. It stops the run only on a confirmed **hard stop trigger**, **`BLOCKED` after retry cap**, or genuinely **missing human-only input** (credentials/2FA). Worker returns and major-gate resets are internal transitions, not run endings.

Repeat until all gates are `[x]` or stop budget / hard boundary is hit:

1. Pick the **first unchecked `[ ]` gate** in `plan.md`.
2. Dispatch a **fresh Worker sub-agent** with only:
   - The current step, its exact gate pass criteria, and stop boundaries
   - `<project-folder>` paths + the relevant tail of `state.md`
   - Confirmed heartbeat cadence and retry cap
3. When the worker returns its **compact packet** (`status`, `actions_summary`, `evidence_paths`, `live_screen_summary`, `blockers`):
   - Update `state.md` and append one entry to `log.md`.
   - If the gate's pass criteria are met (and scheduled QA passes), tick `[x]` in `plan.md`.
   - **Major gate reset:** After ticking a major gate `[x]` (or whenever main context gets heavy), verify `plan.md` + `state.md` are current and continue from a **fresh orchestrator context** reading only those files — do not end the run.
   - If the worker returned `BLOCKED`, apply the retry/alternate ladder; only stop the run when the retry cap or a hard boundary is reached.

**Completion criterion:** Orchestrator stays lean (no raw screenshot flooding), `plan.md` + `state.md` always reflect disk reality, and a confirmed overnight/one-shot run reaches the final gate in one continuous run without self-pausing halfway.

## 4. Worker Execution Rules (`cua-driver` MCP)

Inside each worker's clean context window:

0. **Use the current API:** Read `get_guide` topics / `describe <tool>` before unfamiliar tools. Follow the latest driver's advertised schemas (packed tools, `run_steps`, `run_script`, `verify_state`, `since:"latest"`, snapshot tokens). Never fall back to outdated tool names unless the server advertises them.
1. **Observe → Act → Verify** every meaningful action:
   - Prefer **targeted accessibility observation** (`get_window_state({pid, window_id, query})`, bounded with `query`/`max_elements`/`max_depth`) over full trees or raw pixel coordinates. For re-reads use `since:"latest"`; act with `element_token` `<snapshot_id>:N` rows from the latest snapshot only — never invent indices or reuse stale tokens.
   - **Batch known actions:** Use `run_steps({steps, observe:{}})` for fixed sequences (fill fields → click → observe) instead of one call per action; it stops at the first failure. Use `run_script` for loops, branches, or retries that need logic between actions. Verify at checkpoints with `verify_state` or one fresh `get_window_state`.
   - **Fallback when accessibility is unavailable or incomplete:** switch to **screen recording / visual capture** — fresh `get_window_state` screenshots (`screenshot_out_file`) or `get_desktop_state` for full display, `zoom` for small targets, then pixel-coordinate actions from that fresh image. Never stall or guess when the tree is missing, empty, or does not reflect the visible UI; never reuse a stale capture/`capture_id`.
   - Operate inside **Desktop 2** only (never a virtual display); use the **CUA synthetic agent mouse only** (never the user's physical mouse) and keep the **agent cursor overlay and status pill ON** so progress is always visible. Do not precede a pixel click with `move_cursor` at the same point. Never use `scope:"desktop"` or `delivery_mode:"foreground"` unless the human explicitly authorized visible physical control; a refusal/hint naming foreground is an escalation point, not a retry. Only call `bring_to_front` inside Desktop 2 when needed (never steal focus on the user's Desktop 1).
   - Confirm every key action actually changed the screen state before moving on. Read action facts: `unverifiable` or `suspected_noop` → reobserve before retrying; never auto-replay partial/unknown actions.
   - Use one explicit `session` label across a multi-call run; call `end_session` when the worker finishes and recording is stopped.
2. **Screenshots / recording liberally:** Save timestamped PNGs to `<project-folder>/screenshots/` — **on success, on key milestones, AND on errors/stucks** (e.g., `step01-milestone-login.png`, `step01-pass.png`, `step02-stuck-try1.png`), using `screenshot_out_file` or `get_desktop_state`. When trajectory recording is part of the confirmed scope, keep `start_recording` / `get_recording_state` / `stop_recording` on one persistent MCP connection, choose an unused `output_dir`, and inspect the resulting turn files/video before claiming evidence. Keep raw images on disk and return only file paths + short observations in the packet.
3. **Heartbeat watchdog (15 min / ~15–20 actions — internal only, NOT a deadline or pause point):**
   - Ask: *Did I make measurable progress toward the current gate?*
   - **Yes** → append checkpoint to `log.md` and continue immediately (do not rush or skip checks; do not stop to report).
   - **No / stuck** → take a screenshot → diagnose → **plan an alternate approach** (never repeat the identical failing click) → retry up to the confirmed retry cap.
   - Still stuck after cap → save final error screenshot, mark `BLOCKED` in the packet, and stop the worker cleanly for the orchestrator ladder.
4. **Hard stop triggers:** Immediately screenshot, log, and halt only on CAPTCHA/2FA, payments, irreversible deletes, external sends/posts, or missing credentials. Never bypass or guess. A worker never stops merely to ask for a progress check-in; it hands work back only via the packet or a hard-stop escalation.

**Completion criterion:** Worker returns a compact, evidence-linked packet with status `PASS`, `BLOCKED`, or `ESCALATE`, using latest-version tools and (for overnight runs) without voluntarily pausing the overall run.

## 5. QA (User-Defined)

Run QA **only** at the cadence and depth confirmed in Section 1:

- **`none`:** Skip separate QA; rely on the worker's evidence paths and gate criteria.
- **When scheduled (`final only`, `major gates`, or `every step`):** Dispatch a fresh **QA sub-agent** with only:
  - The gate pass criteria from `plan.md`
  - Saved files in `screenshots/` and `artifacts/`
  - The confirmed depth (`light` checklist / `standard` evidence audit / `strict` full-artifact review)
- Fix every failed check and re-run the gate **inside the same run** before ticking `[x]`.

**Completion criterion:** Scheduled QA passes (or `none` confirmed).

## 6. Recovery & Final Summary

- **Context loss / crash / restart:** Read `plan.md` + `state.md` (+ tail of `log.md`), capture one fresh live screenshot via `cua-driver` to verify actual screen state, then resume automatically at the **first unchecked `[ ]` gate**. Never redo `[x]` work unless evidence is missing or broken. In an overnight/one-shot run, resume without waiting for a human check-in.
- **Completion or escalation:** Write `<project-folder>/summary.md` listing:
  - Completed gates `[x]` and evidence paths
  - Any `BLOCKED` / `ESCALATE` items with screenshots and exact human action needed
  - Key outputs in `artifacts/` and total run duration

**Completion criterion:** `summary.md` exists and the final status is reported to the human.

## References

- [`cua-driver` MCP](https://github.com/trycua/cua/tree/main/libs/cua-driver) — cross-platform background GUI automation over MCP (`stdio`).
- Bundled `cua-driver` skill docs: `WORKFLOW.md` (observe/act/verify, batching, scripts), `RUNTIME.md` (sessions, transport, cursor/authorization), `RECORDING.md` (trajectory/video lifecycle), `BROWSER.md` (page automation).
