"""Compare, install or restore a local fight-director bundle. Never fetch remotely."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import tempfile
import uuid

from factory.cli import ROOT, ROUTE, evaluate, lint_text, read_skill

NAME = "fight-director"


def inventory(folder):
    if folder.is_symlink() or not folder.is_dir():
        raise ValueError(f"Expected an existing real directory: {folder}")
    hashes = {}
    for item in sorted(folder.rglob("*")):
        if item.is_symlink():
            raise ValueError(f"Unexpected link: {item}")
        if item.is_file():
            hashes[item.relative_to(folder).as_posix()] = hashlib.sha256(item.read_bytes()).hexdigest()
    return hashes


def fingerprint(files):
    return hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()


def validate(folder, cases=None):
    files = inventory(folder)
    path = folder / "SKILL.md"
    entry = path.read_text(encoding="utf-8")
    expected = {"SKILL.md", *("references/" + n for _, n in ROUTE.findall(entry))}
    if "<!-- impact-tools-v1 -->" in entry.splitlines():
        expected.update({"scripts/split_impact_grid.py", "scripts/build_impact_video.py",
                         "scripts/validate_impact_assets.py"})
    # Older bundles linked these modules inline. Keep their backups restorable.
    for name in ("giant-view.md", "force-transfer.md"):
        if f"](references/{name})" in entry:
            expected.add("references/" + name)
    if "](references/production.md)" in entry:
        expected.add("references/production.md")
        expected.update({"templates/project/README.md", "templates/project/cases.md",
                         "templates/project/S001/shot.md", "templates/project/S001/versions.md",
                         "templates/project/S001/review.md"})
    if set(files) != expected or not entry.startswith("---\nname: fight-director\n"):
        raise ValueError("Unexpected identity or module list")
    text = read_skill(path)
    errors = lint_text(text)
    if errors:
        raise ValueError(str(errors))
    if cases is not None and not evaluate(text, cases)["passed"]:
        raise ValueError("Regression checks failed")
    return files


def switch(home, source, cases=None, expected=None):
    dest = home / "skills" / NAME
    old = inventory(dest)
    new = validate(source, cases)
    if expected is not None and fingerprint(new) != expected:
        raise ValueError("Backup checksum mismatch")
    if old == new:
        return {"changed": False, "installed": fingerprint(old)}
    backups = home / "fight-director-backups"
    backups.mkdir(exist_ok=True, mode=0o700)
    backup = backups / uuid.uuid4().hex
    backup.mkdir(mode=0o700)
    record = {"previous": fingerprint(old), "installed": fingerprint(new)}
    (backup / "versions.json").write_text(json.dumps(record), encoding="utf-8")
    with tempfile.TemporaryDirectory(dir=backup) as tmp:
        stage = Path(tmp) / "stage"
        shutil.copytree(source, stage, symlinks=True)
        if validate(stage, cases) != new or inventory(dest) != old:
            raise ValueError("Files changed during staging")
        dest.rename(backup / "previous")
        try:
            stage.rename(dest)
            if inventory(dest) != new:
                raise ValueError("Installed files differ from staged files")
        except BaseException:
            if not stage.exists() and dest.exists():
                dest.rename(backup / "failed")
            (backup / "previous").rename(dest)
            raise
    return dict(record, changed=True, backup=backup.name)


def rollback(home, token):
    if not re.fullmatch("[0-9a-f]{32}", token):
        raise ValueError("Invalid backup ID")
    backup = home / "fight-director-backups" / token
    record = json.loads((backup / "versions.json").read_text(encoding="utf-8"))
    return switch(home, backup / "previous", expected=record["previous"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("status", "apply", "rollback"))
    parser.add_argument("backup", nargs="?")
    args = parser.parse_args()
    if (args.action == "rollback") != bool(args.backup):
        parser.error("Only rollback takes a required backup ID")
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    source = ROOT / "skills" / NAME
    try:
        if args.action == "status":
            old, new = inventory(home / "skills" / NAME), inventory(source)
            result = {"installed": fingerprint(old), "checkout": fingerprint(new),
                      "diff": sorted(k for k in old.keys() | new.keys() if old.get(k) != new.get(k))}
        elif args.action == "apply":
            cases = json.loads((ROOT / "test_cases/fight_director.json").read_text(encoding="utf-8"))
            result = switch(home, source, cases)
        else:
            result = rollback(home, args.backup)
    except (OSError, ValueError, KeyError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
