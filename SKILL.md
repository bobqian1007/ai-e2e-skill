---
name: ai-e2e-skill
description: Run an OpenSpec delivery request end to end in an AI coding workspace. Use for autonomous planning, implementation, verification, and requester handoff, with a pre-implementation approval checkpoint for normal requests.
---

# Deliver an OpenSpec change

## Operations

- `init` sets up delivery prerequisites in the current control workspace. Follow [workspace initialization](references/setup.md#initialize-the-workspace), report what was created or reused and any blockers, then finish. OpenSpec change creation and per-change artifact setup belong to delivery.
- `check` inspects prerequisites in the current control workspace. Follow [workspace readiness](references/setup.md#check-workspace-readiness), report ready and blocked items, then finish.
- `run` is the default for a delivery request. Accept the request or change ID and any requested scope. Run the applicable stages below in order, reusing current OpenSpec artifacts, approval, and execution evidence. Continue within scope until delivery is complete or a prerequisite or decision blocks further progress.

## Run

1. Check the control workspace and initialize missing authorized prerequisites using [workspace setup](references/setup.md). Read the workspace's `AGENTS.md` and existing delivery rules. Use [requester contact](references/handoff.md) for material uncertainty or blockers at any stage, including setup.
2. Before allocating a change, follow [program routing](references/program.md) for new requests, existing programs and linked slices. Return to program planning if scope grows during review. For ordinary requests or a ready slice dispatched by an approved program, continue below.
3. Search the current control checkout and registered control worktrees for the requested or unambiguous active change before creating a new one. Derive one kebab-case ID for a new request. Preserve an existing change's mode, control worktree, and completed evidence. Use an explicit simple or normal choice if supplied. Otherwise choose simple for a clearly bounded, low-risk change with clear acceptance criteria and no cross-repository contracts, schema migration, or rollout decision. Default to normal when the scope warrants review or classification is uncertain. Record the choice and reason in `delivery.md` in the OpenSpec change directory.
4. Use the workspace's dedicated control worktree convention and record its exact base revision. Run `openspec context --json` and confirm it resolves the owning control worktree before writing. Use `openspec new change <id> --schema develop-driven` for a new change, or the workspace's compatible development schema. For an existing change, read `openspec status --change <id> --json` and preserve its schema and artifacts. Route an incompatible existing schema through requester contact. Run the development skill's environment check in that worktree with `--change <id>`.
5. Drive planning with the OpenSpec CLI. Use `status --json` for the dependency order and `instructions <artifact> --change <id> --json` for guidance and output paths. Read the dependencies, project requirements, and affected primary checkouts. Create missing artifacts required for apply and their dependencies, including the technical design and tasks. Follow the development skill's planning and scope review. Use this skill's orchestration flow for the CLI phases. The standalone OpenSpec proposal skill has its own planning-only boundary.
6. Invoke verification planning once the requirements are ready. Initialize both artifact directories per `verification-skill`, draft `testing/test-cases.md` from the requirements, and finish `testing/test-datas.md` once the technical design is ready. Have verification select any necessary evaluation and prepare its plan. Record an explicit rationale in the planning artifacts when deterministic cases or data are inapplicable. Complete this phase with a reviewable design, case and data coverage, affected repository mapping, and an OpenSpec validation result. Verification planning can inspect prerequisites and fixtures. Implementation and execution start after the gate below.

## Review gate

Recheck the mode against the reviewed scope. If a simple mode was inferred and the scope now requires normal review, record the change and use the normal gate. If the requester explicitly chose simple and the discovered scope exceeds that choice, ask them how to proceed.

- **Simple.** Review the technical design, cases, data, and affected repository scope against the requirements. Record the review and continue when workspace rules and existing authorization permit an agent-reviewed simple change. If a material issue or a separate required approval is outstanding, use requester contact and pause the affected work.
- **Normal.** Send the requester the technical design, test cases, and test data, plus the evaluation plan when applicable. Follow [requester contact](references/handoff.md) to bind the reply to the reviewed package, record the decision, and resume. Wait for explicit approval before creating child development worktrees, editing implementation, triggering delivery, or executing tests or evaluation. While waiting, continue independent planning and read-only preparation. If material changes affect the reviewed design, cases, data, evaluation plan, or repository scope, get renewed approval before affected work resumes.

## Apply, verify, and hand off

1. Read `openspec instructions apply --change <id> --json` and use `develop-skill` for the approved child worktree mapping, test-first implementation, and applicable authorized dev/test delivery. Update OpenSpec tasks against actual evidence. A newly affected repository returns the work to design review.
2. Use `verification-skill` to check readiness and execute selected testing and evaluation against the confirmed revision and environment. Record the reports, including failed and blocked checks. Try documented, authorized recovery for recoverable failures. Use requester contact when material uncertainty or an unresolved failure needs the user. Preserve evidence and continue independent work.
3. Create or update the requested pull requests through the workspace's authorized publishing workflow. Reuse PRs for the recorded branch and target. Record each actual URL or the concrete publication blocker. Never substitute a guessed URL or imply merge. Follow the workspace's OpenSpec archive criteria. Preserve accessible artifact links if archiving moves them.
4. Notify the requester after verification with the technical design, test report, PR URLs, and actual verdict. Include the evaluation report if it applies and identify any outstanding blockers. Follow [requester contact](references/handoff.md) for the handoff and resuming incomplete work.
