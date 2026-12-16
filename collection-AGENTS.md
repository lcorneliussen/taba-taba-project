# You are in a worktree collection

This directory is one **taba collection** — a worktree collection: several repos checked
out side by side for **one task**, plus `harness/`, which carries the tooling
and the instructions.

They are git **worktrees**, not clones. Each hangs off a shared bare owner in
the workspace root, so a fetch there serves every collection at once, and most
sit *detached at their repo's development tip* until your first commit creates
a branch.

```text
<workspace-root>/            every collection lives here; not a git repo
  .bare/<repo>.git           shared owners — the worktrees hang off these
  <other-collection>/        a COLLECTION SIBLING: someone else's task
  <this-collection>/         the COLLECTION ROOT — you are here
    AGENTS.md                this file (linked from harness/collection-AGENTS.md)
    SCOPE.md                 what THIS collection is for — read it next
    harness/                 tools, instructions, skills
    <repo>/                  REPO SIBLINGS: worktrees in scope for this task
    HANDOFF.md               only on a fresh collection — /taba-start, then gone
```

Four words, because two of them get confused: the **workspace root** holds
everything; a **collection root** is one task; its **repo siblings** are the
worktrees inside it; its **collection siblings** are the neighbouring
collections — other tasks, not your working set.

## Public and private audiences

Before publishing any issue, PR, reply, commit or artifact, follow
`harness/instructions/publication-privacy.md`. Keep private project identities,
adoption relationships and delivery links out of public upstream records. This
also applies to delegated agents and to explanations of a privacy cleanup.

## Read in this order

1. **`SCOPE.md`** — the task, the repos that belong to it, what is
   deliberately out. An older collection still calls it `WTC-SCOPE.md`;
   `mv WTC-SCOPE.md SCOPE.md` renames it. If neither exists, the collection
   has not been started yet: run `/taba-start`.
2. **`harness/AGENTS.md`** if this harness has one — the domain rules for your
   project. Then each sibling's own `AGENTS.md`: branch policy and commit
   restrictions are per repo.
3. **`harness/instructions/`** — geometry, branch policy, secrets, skills.

## One writer per issue or pull request

Every writer checks linked work and live owners first. Reserve each open
issue or PR you change separately, including a PR without an issue. Reads
need no claim. Even a short edit must wait for the current writer to
release that item. The branch owner and assignees stay in place.
Claims grant no authority. Stop on conflict or uncertainty.
Expiry never authorizes taking a branch or stopping a session. Take over
only with explicit authority and confirmation the previous writer stopped.

If the target's default branch ships both `tools/ci/work_claim.py` and
`.github/workflows/work-claim.yml`, use a clean, verified checkout of that
branch outside the PR. Set `TRUSTED_ROOT` to its absolute path. From there
run `python3 -I "$TRUSTED_ROOT/tools/ci/work_claim.py" OWNER/REPO NUMBER`.
Append the following operations for that same item.

- Preview `claim` for implementation or `edit` for a short metadata change.
  For PRs, assigned or in-progress items, add `--checked-owner` only after
  ruling out competing writes to that item. Add `--apply` to acquire.
  An authorized takeover uses `take-over --lease EXPIRED_ID --checked-owner --apply`.
- Keep the returned ID with its repository and number in this session.
  Check `status --lease ID` immediately before each write to that item.
  Use `renew --lease ID --apply` before expiry and `release --lease ID --apply`
  on completion, handoff or stop. On failure stop and verify the record.

Only when either file is absent, keep one advisory comment per item.
Start with `Claim:` and give a public-safe session alias, scope, state and
UTC expiry. Omit private names, hostnames, paths and credentials. Recheck
for competing claims before each write. Edit the same comment to renew
on real transitions and end it with `State: released.` when finished.

## Coordinator role

When the user asks “you are a coordinator; get going” or otherwise explicitly
assigns coordination, use `taba-coordinate` and read
`harness/roles/coordinator.md`. That role works for any agent client; clients
without skill discovery read the same Markdown directly. The collection's
`SCOPE.md` supplies the current objective, authority, holds and continuation
pointers. A role invocation does not revive completed tasks or grant new merge,
release or retirement authority. Other sessions remain ordinary task sessions.

## Planner role

When the user asks “you are the planner” or otherwise assigns planning, use
`taba-plan` and read `harness/roles/planner.md`. The planner shapes issues,
triages and records release targets and human decisions on the forge; the
coordinator executes accepted work. The planner opens no collections, branches
or PRs.

## Stay in this collection

Your working set is this collection root: `harness/` and the repo siblings
beside it. The collection siblings — every other directory under the workspace
root — are **other people's tasks**, even when they are your own from
yesterday. Crossing into one is a major barrier: read-only reference is fine,
acting there is not, unless the user **explicitly** names that collection and
asks you to act in it.

Do not "also fix" a collection sibling for convenience. The `.bare/` owners and
`$TABA_CONFIG_ROOT` are shared infrastructure, not another collection — reading
and fetching there is normal. Tools that span collections (`--all` sweeps,
`retire <other>`, a new branch-off) run only when the user asked for that
explicitly. Full rule: `harness/instructions/collection-context.md`.

## Skills, config, secrets — the short version

- **Skills** are the procedures for recurring collection actions —
  `/taba-status`, `/taba-open`, `/taba-catch-up`, `/taba-pr`, `/taba-add-repo`,
  `/taba-retire`, and `/taba-start` on a fresh one. Generic procedures ship
  with the CLI; harness overrides, if any, live in `harness/skills/`. `taba skills render`
  exposes them at this root. Prefer a skill when one exists.
- **MCP servers** are declared once in `harness/.mcp-servers.yml` and
  rendered into `.mcp.json`, `.cursor/mcp.json` and `.codex/config.toml` at
  this root by `taba mcp render`. The rendered files name credentials and never
  hold one; the values come from the collection env.
- **Config** is `.env.collection` (generated: ports, `$TABA_CONFIG_ROOT`) plus
  `.env.collection.local` (yours, never regenerated, dies with the
  collection). herdr panes and mise load both, so a tool run from a pane
  already has them.
- **Toolchain PATH** is injected for agent shells that never ran `mise
  activate`. Do not spend turns on `mise trust`, `mise exec`, or prepending
  `mise where ruby` — a PreToolUse hook and `.envrc` prepend sibling bins;
  herdr passes the cached path for those surfaces so `/usr/bin/env ruby` cannot fall
  through to macOS system Ruby. If `ruby -v` still shows 2.6, once:
  `eval "$(taba agent-env)"`. Grok project hooks need `/hooks-trust`
  the first time you open a collection.
- **Secrets** are never in git and never committed. One canonical copy lives
  in the control root at `$TABA_CONFIG_ROOT/<repo>/<repo-relative-path>` and is
  **symlinked** into the worktrees by `taba secrets link`, so a
  rotated credential is current everywhere at once.

Details in `harness/instructions/` — secrets.md, hooks-and-env.md, skills.md.

## Follow the work this session owns

After opening or advancing a review-ready PR, use `/taba-follow` on relevant
status/check/review updates and when resuming this task. Carry owned work
through review, main builds and required delivery steps, preparing human
checkpoints before actions that still need authorization. Reuse fresh status
snapshots instead of repeatedly querying every PR. `/taba-catch-up` brings
outside changes in; `/taba-follow` carries this session's work to its outcome.
A status-only request remains read-only. Procedure and resumption limits:
the `taba-follow` skill.

## A draft PR is not ready until it has been reviewed

`/taba-local-review` bundles the diff and runs a separate headless review.
The summary it posts is what `taba review ready` reads before undrafting.
Contract: `harness/review/README.md`.

## Widening the scope is a decision

Needing another repo, another system, another service is normal — doing it
silently is not. Bring the repo in with `taba add-repo` and write
down in `SCOPE.md` why it is here. A collection whose scope file no longer
describes it has stopped being one task.

## Nothing durable lives in this folder

`SCOPE.md`, `HANDOFF.md`, `.env.collection.local` are local and disposable
— `taba retire` deletes the whole directory when the work lands, and that must
cost nothing. Durable state goes to **git and the forge**: commits and branches
in the repo siblings, PRs, and the issue that the branch name points at.

---
Source: `harness/collection-AGENTS.md` — edit it there, not through the link.
(It is named for its destination rather than called `AGENTS.md` in the harness:
a file by that name would be read as instructions for the folder it sits in,
and "you are in a worktree collection" is the wrong thing to tell someone
editing the harness.)
