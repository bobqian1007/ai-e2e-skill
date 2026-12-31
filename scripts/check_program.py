"""Check the Markdown tables in one delivery program without modifying it."""
import re
import sys
from graphlib import CycleError, TopologicalSorter
from pathlib import Path


def table(text, title, columns):
    heading = "## " + title
    lines = text.splitlines()
    if lines.count(heading) != 1:
        raise ValueError(f"expected one {heading}")
    section = []
    for line in lines[lines.index(heading) + 1:]:
        if line.startswith("#"):
            break
        if line.strip():
            section.append(line.strip())
    rows = {}
    if len(section) < 2:
        raise ValueError(f"{title}: missing header")
    for i, line in enumerate(section):
        cells = [s.strip() for s in line[1:-1].split("|")]
        if not (line.startswith("|") and line.endswith("|") and len(cells) == len(columns)):
            raise ValueError(f"{title}: malformed table row {line}")
        if i == 0:
            if cells != columns:
                raise ValueError(f"{title}: invalid header")
        elif i == 1:
            if not all(re.fullmatch(r":?-{3,}:?", s) for s in cells):
                raise ValueError(f"{title}: invalid separator")
        else:
            key = cells[0]
            if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", key):
                raise ValueError(f"{title}: invalid ID {key!r}")
            if key in rows:
                raise ValueError(f"{title}: duplicate {key}")
            rows[key] = dict(zip(columns, cells))
    return rows


def ids(value):
    return set() if value == "-" else {part.strip() for part in value.split(",")}


def check(path):
    program = (path / "program.md").read_text(encoding="utf-8")
    plan = (path / "slices.md").read_text(encoding="utf-8")
    source = table(program, "Requirements", ["ID", "Source requirement"])
    slices = table(plan, "Slices", [
        "Slice", "Outcome", "Requirements", "Depends on", "Repositories", "Mode",
        "Change ID", "Status", "Acceptance", "Rollback", "Contracts", "Evidence"])
    excluded = table(plan, "Dispositions", ["ID", "Decision", "Reason"])
    if not source or not slices:
        raise ValueError("expected requirements and slices")
    covered = set()
    graph = {}
    for key, row in slices.items():
        if row["Acceptance"] in ("", "-"):
            raise ValueError(f"{key}: missing acceptance criteria")
        covered.update(ids(row["Requirements"]))
        graph[key] = ids(row["Depends on"])
        unknown = graph[key] - slices.keys()
        if unknown:
            raise ValueError(f"{key}: unknown dependencies {sorted(unknown)}")
    for key, row in excluded.items():
        if key in covered or row["Decision"] not in ("deferred", "rejected") or row["Reason"] in ("", "-"):
            raise ValueError(f"{key}: conflicting or invalid disposition")
    covered.update(excluded)
    if covered != source.keys():
        raise ValueError(f"uncovered {sorted(source.keys() - covered)}, unknown {sorted(covered - source.keys())}")
    try:
        TopologicalSorter(graph).prepare()
    except CycleError as error:
        raise ValueError("dependency cycle: " + " -> ".join(error.args[1])) from error


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: check_program.py PROGRAM_DIRECTORY")
    try:
        check(Path(sys.argv[1]))
    except (OSError, ValueError) as error:
        sys.exit(str(error))
