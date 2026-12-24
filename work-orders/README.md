# NDL work orders

A work order is a repository-native handoff from the author/designer to the implementation agent. It is not fictional canon, a narrative artifact, or an automatic command to execute.

## Operating agreement

- The author can create or revise an order and commit it to Git. The implementation agent pulls latest, reads `AGENTS.md`, relevant skills, the order and its dependencies, then checks the repository before changing anything.
- Status is `proposed`, `approved`, `in_progress`, `blocked`, or `completed`. An explicit author instruction to implement a named order authorizes it; record that instruction and transition to in_progress. Do not self-approve work or fictional facts.
- Work orders have distinct owners. NDL-001 and NDL-002 are engineering; NDL-002.5 is creative journey design owned by the author, assisted by ChatGPT/Cursor as requested; NDL-003 is narrative composition and workflow integration. **Do not automatically proceed to 002.5 or 003 after 002.** They require separate author review and authorization.
- Do not implement a dependent order until its predecessor passes acceptance and the author authorizes the dependent work. Record blockers and decisions needed.
- Before implementing, preserve unrelated work, report baseline validation/test state, and reconcile any mismatch with current code. Build the smallest compatible solution; do not invent missing narrative decisions.
- On completion, record implementation references, tests/results, deviations, remaining risks and completion status. Commit a coherent change set. Never mark failing or partial work completed.
- A manual handoff is not an installed automated worker. A future watcher may consume explicitly approved engineering orders with reviewed branch/PR policy, exclusive claim, idempotency, bounded permissions and failure reporting. It must never bypass the creative author-review gate. Automation is not in scope.

## Current queue

| Order | Status | Depends on / owner |
|---|---|---|
| [NDL-001 — Journey tracks, milestones and tags](0001-journey-tracks-and-placements.md) | completed | None / Cursor |
| [NDL-002 — Book-wide journey overlay](0002-book-journey-overlay.md) | completed | NDL-001 / Cursor |
| [NDL-002.5 — Creative journey design](0002.5-creative-journey-design.md) | proposed | NDL-001/002; author-led, assisted by AI |
| [NDL-003 — Narrative composition and authoring integration](0003-journey-authoring-pilot.md) | proposed; gated | NDL-001/002 and explicit author approval of 002.5 / Cursor with author review |
| [NDL-004 — Prose organization and editorial revisions](0004-prose-organization-and-editorial-revisions.md) | in_progress; engineering done, live pilot deferred | None / Cursor |

Status in each order is authoritative; this table is a navigation aid.

## Terminology and handoff principle

Track = a dimension of development. Milestone = an individually identifiable intended turning point/state delta (or explicitly designated narrative revelation). Scene tag = where that milestone is intended to occur or where an existing state is demonstrated. A beat tag optionally identifies the specific realization within the scene. Distinguish true state changes from reinforcement or emotional texture. The plan is not actual truth; prose and approved narrative observations determine what became true. Existing arc files remain the home for multiple tracks, and tags reference them rather than duplicate their definitions.

## Start here — implement the first work order only

For the next implementation run, the author can simply say: "Pull latest, read work-orders/README.md and build the first work order."

When given that instruction, Cursor must:

1. Read AGENTS.md, this README, and [NDL-001 — Journey tracks, milestones and tags](0001-journey-tracks-and-placements.md) in full. Read the other work orders for context only; do not execute them.
2. Confirm the current repository state and implement NDL-001 against its scope and acceptance criteria, with the explicit user instruction as authorization to begin.
3. Run repository validation and tests; document results, deviations, blockers and implementation references in NDL-001. Commit implementation when checks pass.
4. **Stop after NDL-001.** Report the result to the author. Do not start NDL-002, NDL-002.5 or NDL-003 without a subsequent explicit instruction. Do not alter novel prose or approve narrative canon.

The default handoff is one work order at a time, not an instruction to execute the entire queue.
