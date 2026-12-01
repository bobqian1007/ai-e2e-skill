# Testing materials

Add a row for each component or a `Default` row for shared sources. Use the component names from requirements, technical design, or the repository inventory. Link to a local runbook, repository path, or approved hosted source and its access instructions. Leave unused cells blank.

| Component | Case library and lookup | Fixtures and test data | Test target and health check | Runner, tools, or API |
| --- | --- | --- | --- | --- |
| | | | | |

For a case library, document how to search or save cases and reference stable IDs. For fixtures, document the version, access, setup, and cleanup. For a test target, include the environment, test identity, dependencies, and health check. For a runner, include the working directory and the commands or API operations the workflow should use.

For example, a payments component can link to a hosted case suite for cases and a repository runbook for sandbox fixtures and the smoke-test command. Shared fixtures can live in a `Default` row and apply wherever a component has no fixture entry.

See [verification source lookup](../verification.md) for lookup order and legacy sources.
