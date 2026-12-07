# Requester contact and resuming delivery

## When a decision is needed

Use the resolved `user-notify-skill` for material unknowns, failed prerequisites that need the user, and required approvals. Report the change or task reference, what is blocked, and the precise decision or information that will unblock it. If setup prevents loading the skill, locate a known readable implementation or fall back to the active task with the missing dependency and question.

Send externally only with explicit authorization for that purpose, recipient, and method. Use the workspace contact guides to verify routing and where replies can be read. Otherwise contact the requester in the active task. If delivery status is uncertain, check it before retrying or switching channels.

## Normal request approval

Use `delivery.md` in the OpenSpec change directory as the resume record. Save the mode, affected repositories, and the exact reviewed artifact paths and versions. Use a Git revision covering the reviewed content or record file digests for uncommitted files. Send links or attach the technical design, test cases, test data, and any applicable evaluation plan using an accessible authorized channel. Request explicit approval of that package to begin implementation and test execution. Record when and where the package was sent and whether it is pending, declined, or approved. For approval, record the response reference and which artifact version and scope it covers.

When resuming, reopen the change and compare current artifacts and scope with the approval record. Formatting-only changes need no renewed approval when equivalence is evident. Changes to scope, engineering decisions, test coverage or data, or execution conditions that affect the review require a revised package and renewed approval. A pending, ambiguous, or declined response leaves the gate closed. Resume approved work after confirming the scope and prerequisites. Reuse known message references and worktree, CI, deployment, and PR identifiers before retrying side effects.

## Verification handoff

Send the requester the technical design, `testing/test-report.md`, applicable evaluation report, and actual PR URL for each repository with a submitted change. Include the tested revision or build, the verdict, and any pending items with their concrete blockers. Include the release risk assessment and release status when applicable, with any blocker tied to the candidate and target. A missing required test result remains blocked. For an inapplicable test workflow, provide the report with the reason. An unavailable PR is a pending item with its publication blocker.

Use the active task by default. If external delivery is authorized for completion, follow the same verified contact route and delivery checks as for decisions, with the handoff in place of a question. Record where and when the handoff was reported so retries can avoid duplicate messages. Keep protected data and credentials in the approved stores and share only accessible references the recipient may receive.
