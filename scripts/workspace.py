"""Check the AI coding workspace and prepare shared skill directories."""

import argparse
import json
from pathlib import Path
import subprocess


MARKERS = (
    "AGENTS.md",
    "knowledge/index.md",
    "repositories/index.md",
    "knowledge/technology/multi-repo-change-workflow.md",
)
DIRECTORIES = (
    "runtime",
    "knowledge/technology/coding-rules",
    "knowledge/technology/templates",
    "knowledge/technology/user-notify",
)


def git_path(directory, *arguments):
    result = subprocess.run(
        ["git", "rev-parse", "--path-format=absolute", *arguments],
        cwd=directory,
        text=True,
        capture_output=True,
        check=True,
    )
    return Path(result.stdout.strip()).resolve()


def check_workspace(directory, initialize):
    control = git_path(directory, "--show-toplevel")
    primary = git_path(control, "--git-common-dir").parent
    for root in dict.fromkeys((control, primary)):
        missing = [marker for marker in MARKERS if not (root / marker).is_file()]
        if missing:
            raise ValueError(f"{root} is missing workspace files: {', '.join(missing)}")

    if initialize:
        directories = [control / name for name in DIRECTORIES]
        for path in directories:
            if not path.resolve().is_relative_to(control):
                raise ValueError(f"Workspace directory resolves outside the control worktree: {path}")
            for part in (path, *path.parents):
                if part == control:
                    break
                if (part.exists() or part.is_symlink()) and not part.is_dir():
                    raise ValueError(f"Workspace directory path is blocked: {part}")

        for path in directories:
            path.mkdir(parents=True, exist_ok=True)

    return {"control": str(control), "primary": str(primary)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--initialize", action="store_true", help="Create missing local directories.")
    args = parser.parse_args()
    try:
        workspace = check_workspace(Path.cwd(), args.initialize)
    except subprocess.CalledProcessError as error:
        parser.exit(1, f"Could not resolve the control checkout with Git. {error.stderr.strip()}\n")
    except (OSError, ValueError, RuntimeError) as error:
        parser.exit(1, f"Workspace check failed: {error}\n")
    print(json.dumps(workspace))


if __name__ == "__main__":
    main()
