---
name: learning
version: 1.0.0
description: Study workflow suite for class preparation, post-class quizzing, schedule tracking, learner profiling, and last-minute exam sprints.
references:
  - ../../references/agent-in-the-loop.md
  - ./references/learner-profile.md
  - ./references/schedule-sync.md
  - ./references/preclass-brief.md
  - ./references/postclass-quiz.md
  - ./references/last-minute.md
---

# Learning Skill Suite

Migrated from the repository's `Learning/` workflows. This skill routes to the specific study procedure matching the human's current goal. Always ask the human to confirm focus, module, and pace before generating long study packs.

## Sub-Workflows (Load On Demand)

| Need | Reference |
|---|---|
| First-time setup, updating profile, or logging knowledge gaps | [`references/learner-profile.md`](./references/learner-profile.md) |
| Setting up or updating a class timetable / modules | [`references/schedule-sync.md`](./references/schedule-sync.md) |
| Preparing for an upcoming class | [`references/preclass-brief.md`](./references/preclass-brief.md) |
| Active quizzing / drilling after attending a class | [`references/postclass-quiz.md`](./references/postclass-quiz.md) |
| Exam compression sprint when behind in a module | [`references/last-minute.md`](./references/last-minute.md) |

## Agent-in-the-Loop Rule

- Load only the single reference file needed for the current study session (progressive disclosure).
- Check in with the learner on difficulty, time available, and exam/class priorities.
