# Development materials

Configure development materials in the control repository. The development skill reads the copy in the worktree that owns the OpenSpec change.

| Material | Location | How to customize |
| --- | --- | --- |
| Technical design template | `knowledge/technology/develop/tech-design.md` | Copy the OpenSpec template for the workspace schema and edit the sections your reviewers need. Keep sections for affected repositories, acceptance checks, rollout, and rollback. |
| Coding rules | `knowledge/technology/develop/coding-rules/**/*.md` | Add Markdown files scoped to repositories, languages, or paths. Files without a scope apply across repositories. The folder's root README explains how to organize the rules. |

If the template is absent, the skill uses an existing `knowledge/technology/templates/tech-design.md` override first, then the OpenSpec template for the change's schema. If the new rules folder contains no project rule files, it reads existing rules under `knowledge/technology/coding-rules/`. Move the full set of workspace rules into the new folder when adopting it. The completed technical design stays at the path resolved by OpenSpec, usually `openspec/changes/<change-id>/tech-design.md`.
