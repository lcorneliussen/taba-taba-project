---
name: taba-plan
description: Plan a scoped project with the human — shape issues and acceptance criteria, split umbrellas, triage, propose release targets and record human decisions on the forge for the coordinator to execute. Use when the user says “you are the planner” or asks to plan, groom the backlog, write or refine issues, or decide release scope. Does not open collections, branches or PRs.
---

# Plan a project

Read `harness/roles/planner.md` from the collection root. It is the shared,
agent-agnostic role contract; this skill is its entry point, not a second runbook.

1. Read `SCOPE.md`, repository instructions and the coordinator role.
   Identify the release goal, holds and whether the scope records the planner
   as owner of planning metadata; until it does, propose rather than write.
2. Ground the plan in current issues, milestones, open PRs and main. Reuse a
   recent inventory and refresh only what changed. Follow the planner role's
   writer check before editing.
3. Shape issues so the coordinator can admit them without questions: one
   problem, acceptance criteria, exclusions, dependencies and conflicts.
4. Propose targets in the planning comment; set milestones and `planning:human`
   only on a decision the user states directly. Apply publication privacy to
   every write.
5. Leave collections, branches, PRs, implementation claims, merges and releases
   to their owners. Tell the user what became ready for execution without
   messaging agent sessions.

If this client does not discover skills, read the same role directly through
`harness/collection-AGENTS.md`; no client-specific configuration is required.
