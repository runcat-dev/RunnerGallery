#!/usr/bin/env python3
"""Assemble the GitHub Pages site into `_site/`, including each runner's
downloadable zip and release date.

A runner's zip is generated rather than committed so that `metadata.json`
and `frames/` stay the only source of truth. Every zip holds the runner's
`metadata.json` byte for byte, followed by `frames/<name>-frame-N.png` in
frame order, and is built deterministically: the same inputs always produce
the same bytes.

The published manifest pairs each runner with its `releasedDate`, the moment
its `metadata.json` landed on `main`. RunCat Neo announces runners by that
date, so it is derived from the first-parent history instead of being written
by hand: a contributor's own commit can be weeks older than its merge. Moving
a byte-identical `preview.png` to another runner name is a rename and keeps
the original date. Incomplete history would make old runners look new, so it
fails the build unless `--preview` is given.

Frames are taken from the git index, the same list `validate_runners.py`
checks, so an untracked file in a local checkout never reaches a zip. Run
`validate_runners.py` first; this script trusts its inputs.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import zipfile
from datetime import datetime, timezone
from pathlib import Path

OUTPUT_DIRECTORY = "_site"
STATIC_FILES = ("index.html", "script.js", "style.css", "i18n.js", "images/og_thumbnail.png")
MANIFEST_PATH = "runners/manifest.json"
FIXED_TIMESTAMP = (1980, 1, 1, 0, 0, 0)
REGULAR_FILE_ATTRIBUTES = 0o100644 << 16
COMMIT_MARKER = "commit:"
RUNNER_FILE_RE = re.compile(r"runners/([^/]+)/(metadata\.json|preview\.png)")


def git_output(root: Path, *arguments: str) -> str:
    return subprocess.run(
        ["git", "-C", str(root), *arguments],
        check=True,
        stdout=subprocess.PIPE,
    ).stdout.decode("utf-8")


def runner_file(path: str) -> tuple[str | None, str | None]:
    match = RUNNER_FILE_RE.fullmatch(path)
    return (match.group(1), match.group(2)) if match else (None, None)


def commit_changes(root: Path) -> list[tuple[int, list[tuple[str, str, str]]]]:
    """List the (status, old path, new path) changes of each commit, oldest first."""
    output = git_output(
        root,
        "-c",
        "log.showRoot=true",
        "log",
        "--first-parent",
        "--diff-merges=first-parent",
        "--reverse",
        "-M100%",
        "--name-status",
        "-z",
        f"--format={COMMIT_MARKER}%ct",
        "HEAD",
        "--",
        "runners/",
    )
    commits: list[tuple[int, list[tuple[str, str, str]]]] = []
    tokens = iter(output.split("\0"))
    for raw in tokens:
        token = raw.lstrip("\n")
        if not token:
            continue
        if token.startswith(COMMIT_MARKER):
            commits.append((int(token.removeprefix(COMMIT_MARKER)), []))
            continue
        old_path = next(tokens)
        new_path = next(tokens) if token.startswith("R") else old_path
        commits[-1][1].append((token[0], old_path, new_path))
    return commits


def released_timestamps(root: Path) -> dict[str, int]:
    released: dict[str, int] = {}
    for timestamp, changes in commit_changes(root):
        added: set[str] = set()
        removed: set[str] = set()
        renamed: dict[str, str] = {}
        for status, old_path, new_path in changes:
            old_name, old_file = runner_file(old_path)
            new_name, new_file = runner_file(new_path)
            if status in "DR" and old_name and old_file == "metadata.json":
                removed.add(old_name)
            if status in "AR" and new_name and new_file == "metadata.json":
                added.add(new_name)
            if status == "R" and old_name and new_name and old_file == new_file == "preview.png":
                renamed[new_name] = old_name
        previous = released.copy()
        for name in removed:
            released.pop(name, None)
        for name in added:
            old_name = renamed.get(name)
            released[name] = previous.get(old_name, timestamp) if old_name in removed else timestamp
    return released


def build_manifest(root: Path, names: list[str], is_preview: bool) -> dict[str, list[dict[str, str]]]:
    is_shallow = git_output(root, "rev-parse", "--is-shallow-repository").strip() == "true"
    if is_shallow and not is_preview:
        raise SystemExit("Release dates need the full git history. Run `git fetch --unshallow`, or pass `--preview`.")
    released = released_timestamps(root)
    undated = [name for name in names if name not in released]
    if undated and not is_preview:
        listed = ", ".join(f"`{name}`" for name in undated)
        raise SystemExit(f"No release date found for {listed}. Commit the runner first, or pass `--preview`.")
    now = int(datetime.now(timezone.utc).timestamp())
    return {
        "runners": [
            {"id": name, "releasedDate": format_timestamp(released.get(name, now))}
            for name in names
        ]
    }


def format_timestamp(timestamp: int) -> str:
    return datetime.fromtimestamp(timestamp, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def tracked_frame_paths(root: Path, name: str) -> list[Path]:
    output = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z", "--", f"runners/{name}/frames"],
        check=True,
        stdout=subprocess.PIPE,
    ).stdout
    frame_re = re.compile(rf"runners/{re.escape(name)}/frames/{re.escape(name)}-frame-(0|[1-9][0-9]*)\.png")
    frames: dict[int, Path] = {}
    for raw in output.split(b"\0"):
        if not raw:
            continue
        path = raw.decode("utf-8")
        match = frame_re.fullmatch(path)
        if match is None:
            raise SystemExit(f"`{path}` is not a frame file. Run validate_runners.py first.")
        frames[int(match.group(1))] = root / path
    return [frames[index] for index in sorted(frames)]


def add_entry(archive: zipfile.ZipFile, name: str, data: bytes) -> None:
    entry = zipfile.ZipInfo(name, date_time=FIXED_TIMESTAMP)
    entry.compress_type = zipfile.ZIP_DEFLATED
    entry.external_attr = REGULAR_FILE_ATTRIBUTES
    archive.writestr(entry, data)


def build_runner_zip(root: Path, name: str, destination: Path) -> None:
    with zipfile.ZipFile(destination, "w") as archive:
        add_entry(archive, "metadata.json", (root / "runners" / name / "metadata.json").read_bytes())
        for frame in tracked_frame_paths(root, name):
            add_entry(archive, f"frames/{frame.name}", frame.read_bytes())


def build_site(root: Path, is_preview: bool) -> list[str]:
    names = json.loads((root / MANIFEST_PATH).read_text(encoding="utf-8"))["runners"]
    manifest = build_manifest(root, names, is_preview)

    output = root / OUTPUT_DIRECTORY
    if output.exists():
        shutil.rmtree(output)
    output.mkdir()

    for filename in STATIC_FILES:
        destination = output / filename
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(root / filename, destination)

    (output / "runners").mkdir()
    (output / MANIFEST_PATH).write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    for name in names:
        source = root / "runners" / name
        destination = output / "runners" / name
        destination.mkdir()
        shutil.copy2(source / "metadata.json", destination / "metadata.json")
        shutil.copy2(source / "preview.png", destination / "preview.png")
        build_runner_zip(root, name, destination / f"{name}.zip")
    return names


def main() -> None:
    parser = argparse.ArgumentParser(description="Build the gallery site into `_site/`.")
    parser.add_argument(
        "--preview",
        action="store_true",
        help="allow incomplete history and date unreleased runners now; never use this to deploy",
    )
    arguments = parser.parse_args()

    root = Path(__file__).resolve().parents[2]
    names = build_site(root, arguments.preview)
    print(f"Built {len(names)} runners into {root / OUTPUT_DIRECTORY}")


if __name__ == "__main__":
    main()
