# Verification

Start with `verification-skill` for an OpenSpec change. It coordinates deterministic testing with `testing-skill` and agent or algorithm evaluation with `evaluation-skill`. Resolve their implementation paths through the workspace inventory.

## Find verification materials

From the control worktree that owns the OpenSpec change, open the index for each applicable workflow. Add or edit entries in these files when adopting the workspace in another organization.

- [Testing materials](test/index.md) links case libraries, fixtures, test environments, and execution tools.
- [Evaluation materials](evaluation/index.md) links traffic snapshots, supplemental datasets, benchmark runners, and metrics.

For each material, use the matching component entry, then an applicable `Default` entry. If neither supplies it or the index is absent, use the existing notes below and the affected repository's documented suites or benchmarks. If a required configured source is inaccessible, record the source and affected prerequisite and continue independent preparation. Link selected sources and their relevant IDs or versions in the change's verification artifacts.

## Find and save test cases

The default local case library is versioned in the control repository. Save cases with stable IDs in `openspec/changes/<change-id>/testing/test-cases.md`. After archiving, find them at `openspec/changes/archive/<archive-dir>/testing/test-cases.md`. From the control checkout, search active and archived cases by requirement, component, or known ID.

```sh
rg -n -g test-cases.md '<case-id-or-component>' openspec/changes
```

Link a reused case by ID and source path in the new change's case file. Add a revision when a fixed historical version matters. Keep executable repository tests in their existing suites and reference their paths and commands from the change. For a hosted case library, follow the component's access runbook to search, save, or update cases and record its project or suite and case ID or URL in the change.

## Find evaluation datasets and runners

Keep the benchmark definition, metrics, thresholds, and dataset references in the change's `evaluation/evaluation-plan.md`. Keep the verdict and run references in `evaluation/evaluation-report.md`. Both move into the change archive together. Reuse a dataset by immutable ID or revision. For a local dataset, record its repository-relative path and revision, or its managed filesystem location and checksum. Keep captured traffic and protected data in their designated storage.

## Existing component runbooks

Check this section for legacy entries. Add new runbook links in the testing or evaluation index above. A hosted runbook describes the owner, access method and required role, authentication setup by reference, and how to query or save cases or fetch an immutable replay snapshot. An execution runbook identifies the test target, health check, supported tools and commands, and required dependencies. For replay, include sampling and sanitization instructions and the test-environment replay command. Keep credentials in the environment's documented credential store.

| Component | Test-case library and access | Test environment and tools | Traffic and local datasets | Replay runner and metrics |
| --- | --- | --- | --- | --- |
| Component-specific integrations | 待补充. The component owner supplies the suite path or hosted access and publication runbook. | 待补充. The service owner supplies the environment runbook. | 待补充. The data owner supplies the replay source and dataset access runbook. | 待补充. The component owner supplies the runner and benchmark runbook. |
