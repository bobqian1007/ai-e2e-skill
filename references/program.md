# Plan and deliver a program

## Route before creating a change

Look for matching openspec/programs/<id>/slices.md in the control checkout and registered control worktrees, including backlinks in delivery.md. Resume the owning copy. Resolve conflicting matches with the requester. Never nest a program inside a slice.

Use program mode for separately acceptable outcomes, multiple releases, coexistence migrations or a package too large for one review. Above three repositories, three capabilities or fifteen tasks, assess reviewability and record the reason for the choice. These are prompts, not hard limits. Clarify small rough requests in normal mode. Keep ordinary simple and normal requests on the existing path without program files. Resolve any conflict with an explicit requester choice before changing mode.

If normal planning exposes program scope, stop before implementation. Preserve the original artifacts and mark delivery.md suspended with a link to the program. Link back in decisions.md. Reuse applicable analysis without transferring approval to new scope.

## Map the request

Use a dedicated control worktree and recorded base per workspace convention. Keep one authoritative plan there under openspec/programs/<program-id>/ and record its branch and path. Use a distinct kebab-case ID for each change. For a new plan copy the three [worked templates](../assets/program/) and replace all example content. Never overwrite existing state.

- program.md holds actors, goals, rules, exclusions, measurable outcomes, flows, domain owners, repositories, versioned shared contracts with owners and consumers, and external dependencies. Give each original requirement a stable ID before splitting. Cross-check the register against the source request on every scope revision.
- decisions.md separates global blockers (resolve before approval), local blockers (resolve before that design) and safe assumptions. Time-box feasibility spikes with an owner, deadline and decision as output. Keep approval history and failed assumptions.
- slices.md records ordered outcomes and the next action. Use the exact table headers, one row per line, comma-separated IDs, dash for none and no literal pipes inside cells. Keep the Dispositions header even when empty. Record a reason for each deferred or rejected requirement.

## Split in priority order

1. Deliver observable outcomes across layers. Start with the thinnest end-to-end path through the riskiest integration.
2. Give each entity or state machine one owner. Define shared contracts at first use. Separate enabling work only if independently verifiable and needed by at least two slices.
3. Isolate irreversible work and external risks. Split migrations into expand, migrate and contract.
4. Deliver the main path before variants. Split oversized outcomes by actor, step, rule, channel or manual versus automated operation. Merge slices that can only be tested or released together.

Run `python3 <ai-e2e-skill>/scripts/check_program.py <program-directory>` (Python 3.9+) before review, on resume and after plan edits. Fix reported errors and repeat until exit 0. Independently check that each outcome has concrete acceptance, can ship and roll back or be disabled without later work, fits one review and lists all dependencies. Keep unresolved slices blocked. A clean check grants no authorization.

## Approve and deliver

Use requester contact for explicit approval of the versioned goals, exclusions, slice scope and order, contracts and assumptions. Record revision or digests, requester reply, date and covered IDs in decisions.md. No implementation follows from plan approval alone.

1. On resume read slices.md, program.md and decisions.md. Identify the next action from their recorded state. Reconcile with linked change or archive evidence before acting. Preserve existing IDs and approvals. If inconsistent, pause the affected work and resolve it first.
2. Detail only the next one or two slices. Select in approved order among unblocked slices with verified prerequisites. Parallel execution requires settled contracts and disjoint repository edits. Serialize plan updates.
3. Record the change ID and mode before dispatch. Run the ordinary single-change workflow from step 3, including its own worktree, review gate and verification. In delivery.md record program ID, plan location and revision, slice ID, contract versions and applicable decision. Record pending, active, blocked or verified status and next action back in slices.md. Keep evidence links current through archive.
4. After each slice run cumulative verification, record results and lessons, and reconsider remaining order and scope. A local design revision reopens only that slice's usual review. For changed goals, exclusions, committed order or scope, material assumptions or contracts, trace affected owners and consumers and propagate through dependent outcomes. Record the affected set and rationale, pause those IDs and obtain renewed program approval before proceeding. Renew affected changed slice packages separately. Preserve unaffected approvals and progress.
5. Finish only after verification records passing cumulative checks, successful measures and every source ID delivered, deferred or rejected. Record the final verdict and evidence in program.md and update the next action.
