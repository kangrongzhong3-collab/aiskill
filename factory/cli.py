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

PART = re.compile(r"^<!-- module: ([a-z0-9_-]+\.md) -->$", re.M)


def size_warnings(text: str) -> list[str]:
    if len(text) > 30000:
        return [f"Combined length {len(text)} chars; review module selection"]
    return []


# Conservative checks for explicit unconditional directives in a single beat.
CONFLICTS = {
    "forced-dolly": r"(?:所有|每个|全部)镜头(?:都|一律)?(?:必须|强制|始终)(?:使用|采用)?滑动变焦",
    "camera": r"(?:固定机位|固定镜头|机位不动).{0,12}?(?:镜头|相机|机位|摄影机)(?:同时|必须|持续)?(?:前移|后移|后退|横移|跟拍|环绕)",
    "position": r"(?:人物原地不动|双脚固定|锁定人物站位).{0,10}?人物(?:同时|必须)?(?:向前走|滑步|向摄影机靠近)",
    "speed-lines": r"(?:禁用|禁止|不使用)速度线.{0,8}?(?:必须|强制|同时)(?:添加|使用|绘制)速度线",
    "impact": r"(?:接触点|命中点)(?:必须|始终)清晰.{0,10}?(?<![不禁勿])(?:强光|特效)(?:完全|彻底)遮住(?:接触点|命中点)",
    "silence": r"(?:完全静音|全程静音|无任何声音).{0,10}?(?:必须|同时|始终)?(?<![不禁勿])(?<!禁止)(?:保留|加入|播放)(?:环境声|音效|配乐|对白)",
}


def conflicts(text: str) -> list[str]:
    errors = []
    for number, line in enumerate(text.splitlines(), 1):
        for beat in re.split(r"[。！？；]|随后|下一镜|之后|再切|改为|切至|然后|或改用", line):
            if re.search(r"反例|错误示例|避免|不得|严禁|禁止写|不要写", beat):
                continue
            for key, pattern in CONFLICTS.items():
                if re.search(pattern, beat):
                    errors.append(f"fight-director line {number}: {key}")
    return errors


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
    parts = PART.split(text)
    for label, body in zip(["SKILL.md", *parts[1::2]], parts[::2]):
        if len(body) > 30000:
            errors.append(f"{label} exceeds 30000 chars")
    if name and name.group(1).strip("'\"") == "fight-director":
        errors.extend(conflicts(text))
    if not text[m.end():].strip():
        errors.append("Skill instructions are empty")
    return errors


# Only explicit, local reference entries in a skill's route list are bundled.
ROUTE = re.compile(r"^- \[([^\]\n]+)\]\(references/([a-z0-9][a-z0-9_-]*\.md)\)$", re.M)


def read_skill(path: Path) -> str:
    """Build a standalone snapshot for tests and single-file experiments."""
    entry = path.read_text(encoding="utf-8")
    refs = path.parent / "references"
    modules = {}
    for title, name in ROUTE.findall(entry):
        target = refs / name
        if refs.is_symlink() or target.is_symlink() or name in modules:
            raise ValueError(f"Unsafe or duplicate reference: {name}")
        content = target.read_text(encoding="utf-8").strip()
        if not content:
            raise ValueError(f"Empty reference: {name}")
        modules[name] = f"<!-- module: {name} -->\n## {title}\n\n{content}"
    if not modules:
        return entry
    summary = ROUTE.sub(r"- \1（见下文）", entry)
    return summary.rstrip() + "\n\n" + "\n\n".join(modules.values()) + "\n"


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
        for line in case.get("required_lines", []):
            if line not in text.splitlines():
                missing.append(line)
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
            text = read_skill(args.skill)
            errors = lint_text(text)
            print(json.dumps({"passed": not errors, "errors": errors, "warnings": size_warnings(text)}, ensure_ascii=False, indent=2))
            return int(bool(errors))
        elif args.command == "evaluate":
            text = read_skill(args.skill)
            data = json.loads(args.cases.read_text(encoding="utf-8"))
            report = evaluate(text, data)
            print(json.dumps(report, ensure_ascii=False, indent=2))
            return 0 if report["passed"] else 1
    except (OSError, ValueError, json.JSONDecodeError) as err:
        print(f"error: {err}", file=sys.stderr); return 2
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
