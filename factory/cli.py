"""Create, lint and run deterministic textual regression checks for SKILL.md."""
from __future__ import annotations
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r"^[a-z][a-z0-9]*(?:-[a-z0-9]+)*$")
FRONT = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)

def lint_text(text: str) -> list[str]:
    errors = []
    m = FRONT.match(text)
    if not m:
        return ["Missing YAML frontmatter bounded by --- lines"]
    meta = m.group(1)
    name = re.search(r"(?m)^name:\s*(.*?)\s*$", meta)
    desc = re.search(r"(?m)^description:\s*(.*?)\s*$", meta)
    if not name or not NAME.fullmatch(name.group(1).strip("'\"")):
        errors.append("name must be lowercase kebab-case")
    if not desc or not desc.group(1).strip():
        errors.append("description is required")
    if len(text) > 30000:
        errors.append("SKILL.md exceeds 30000 chars; split reference material")
    if not text[m.end():].strip():
        errors.append("Skill instructions are empty")
    return errors

def create(name: str, description: str) -> Path:
    if not NAME.fullmatch(name):
        raise ValueError("skill name must be kebab-case")
    target = ROOT / "skills" / name / "SKILL.md"
    if target.exists():
        raise FileExistsError(f"Refusing to overwrite {target}")
    target.parent.mkdir(parents=True, exist_ok=True)
    description = " ".join(description.split()).replace('"', "'")
    target.write_text(
        f'---\nname: {name}\ndescription: "{description}"\n---\n\n'
        '# Goal\nDescribe the desired observable result.\n\n'
        '# Workflow\n1. Inspect input and constraints.\n'
        '2. Plan and produce the requested artifact.\n'
        '3. Validate against explicit acceptance tests.\n\n'
        '# Failure handling\nIf a check fails, record the failure and revise only the related rule.\n',
        encoding="utf-8")
    return target

def evaluate(text: str, data: dict) -> dict:
    cases = data.get("cases", [])
    if not isinstance(cases, list):
        raise ValueError("cases must be a list")
    results = []
    for case in cases:
        if not isinstance(case, dict) or not isinstance(case.get("id"), str):
            raise ValueError("each case needs an id")
        missing = [x for x in case.get("must_include", []) if x.casefold() not in text.casefold()]
        unwanted = [x for x in case.get("must_not_include", []) if x.casefold() in text.casefold()]
        results.append({"id": case["id"], "passed": not missing and not unwanted,
                        "missing": missing, "forbidden_present": unwanted})
    return {"passed": bool(results) and all(x["passed"] for x in results), "results": results,
            "note": "Text coverage only, NOT a model-output or video-quality test."}

def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Skill Factory baseline CLI")
    sub = p.add_subparsers(dest="command", required=True)
    c = sub.add_parser("create"); c.add_argument("name"); c.add_argument("--description", required=True)
    l = sub.add_parser("lint"); l.add_argument("skill", type=Path)
    e = sub.add_parser("evaluate"); e.add_argument("skill", type=Path); e.add_argument("--cases", type=Path, required=True)
    args = p.parse_args(argv)
    try:
        if args.command == "create":
            print(create(args.name, args.description))
        elif args.command == "lint":
            errors = lint_text(args.skill.read_text(encoding="utf-8"))
            print(json.dumps({"passed": not errors, "errors": errors}, ensure_ascii=False, indent=2))
            return int(bool(errors))
        elif args.command == "evaluate":
            text = args.skill.read_text(encoding="utf-8")
            data = json.loads(args.cases.read_text(encoding="utf-8"))
            report = evaluate(text, data)
            print(json.dumps(report, ensure_ascii=False, indent=2))
            return 0 if report["passed"] else 1
    except (OSError, ValueError, json.JSONDecodeError) as err:
        print(f"error: {err}", file=sys.stderr); return 2
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
