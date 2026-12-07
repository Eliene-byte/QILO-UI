#!/usr/bin/env python3
"""Validate the QILO design skill against the Agent Skills specification.

Checks frontmatter rules (name/description/optional fields), directory layout,
reference-path integrity, script syntax, and size budgets for progressive
disclosure. Run from anywhere:

  python3 scripts/validate_skill.py
  python3 scripts/validate_skill.py --root ../qilo-design --json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REQUIRED_FIELDS = ("name", "description")
OPTIONAL_FIELDS = ("license", "compatibility", "metadata", "allowed-tools")
DESCRIPTION_MAX = 1024
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SKILL_BODY_MAX_LINES = 500
ALLOWED_DIRS = {"references", "scripts", "assets", "examples", "evals", "agents"}


def parse_frontmatter(text: str) -> tuple[dict, str, list[str]]:
    errors: list[str] = []
    if not text.startswith("---"):
        return {}, text, ["SKILL.md must start with YAML frontmatter (---)"]
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}, text, ["unterminated frontmatter block"]
    block, body = parts[1], parts[2]
    data: dict = {}
    current_key = None
    for raw_line in block.splitlines():
        if not raw_line.strip() or raw_line.strip().startswith("#"):
            continue
        if raw_line.startswith((" ", "\t")):
            if current_key is None:
                errors.append(f"indented line without parent key: {raw_line!r}")
            continue
        if ":" not in raw_line:
            errors.append(f"invalid frontmatter line: {raw_line!r}")
            continue
        key, value = raw_line.split(":", 1)
        key = key.strip()
        value = value.strip()
        current_key = key
        if value.startswith(("'", '"')) and value.endswith(("'", '"')) and len(value) >= 2:
            value = value[1:-1]
        data[key] = value
    return data, body.lstrip("\n"), errors


def validate(root: Path) -> dict:
    errors: list[str] = []
    warnings: list[str] = []
    info: dict = {}

    skill_path = root / "SKILL.md"
    if not skill_path.exists():
        return {"ok": False, "errors": ["SKILL.md not found"], "warnings": [], "info": {}}

    text = skill_path.read_text(encoding="utf-8")
    meta, body, fm_errors = parse_frontmatter(text)
    errors.extend(fm_errors)

    unknown = [key for key in meta if key not in REQUIRED_FIELDS + OPTIONAL_FIELDS]
    if unknown:
        warnings.append(f"unknown frontmatter fields (ignored by compliant clients): {', '.join(unknown)}")

    for field in REQUIRED_FIELDS:
        if field not in meta or not str(meta[field]).strip():
            errors.append(f"missing required field: {field}")

    name = meta.get("name", "")
    if name:
        if not NAME_RE.match(name):
            errors.append(f"name {name!r} must be lowercase alphanumeric with single hyphens")
        if len(name) > 64:
            errors.append("name exceeds 64 characters")
        if name != root.name:
            errors.append(f"name {name!r} must match directory name {root.name!r}")

    description = meta.get("description", "")
    if description:
        if len(description) > DESCRIPTION_MAX:
            errors.append(f"description exceeds {DESCRIPTION_MAX} characters ({len(description)})")
        if len(description) < 120:
            warnings.append("description is short; include what + when + keywords")
        has_when = any(word in description.lower() for word in ("use for", "use when", "quando", "para "))
        if not has_when:
            warnings.append("description should state when to use the skill")

    compatibility = meta.get("compatibility", "")
    if compatibility and len(compatibility) > 500:
        errors.append("compatibility exceeds 500 characters")

    body_lines = len(body.splitlines())
    info["body_lines"] = body_lines
    info["body_words"] = len(body.split())
    if body_lines > SKILL_BODY_MAX_LINES:
        warnings.append(f"SKILL.md body has {body_lines} lines (spec recommends ≤ {SKILL_BODY_MAX_LINES})")
    if info["body_words"] > 5000:
        warnings.append(f"SKILL.md body has ~{info['body_words']} words (spec recommends < 5000 tokens)")

    # reference integrity
    referenced = set(re.findall(r"(?:references|scripts|assets|examples|evals)/[\w./-]+", body))
    for ref in sorted(referenced):
        ref_path = root / ref
        if not ref_path.exists():
            errors.append(f"referenced path does not exist: {ref}")
    info["references_checked"] = len(referenced)

    # nested reference chains (spec: one level deep)
    for ref_dir in ("references",):
        for md in (root / ref_dir).glob("*.md") if (root / ref_dir).exists() else []:
            content = md.read_text(encoding="utf-8")
            for nested in re.findall(r"(?:references|assets|examples)/[\w./-]+", content):
                if not (root / nested).exists():
                    errors.append(f"{md.name} references missing path: {nested}")

    # scripts compile
    scripts_dir = root / "scripts"
    if scripts_dir.exists():
        import py_compile
        for script in sorted(scripts_dir.glob("*.py")):
            try:
                py_compile.compile(str(script), doraise=True, cfile=str(script) + "c.tmp")
            except py_compile.PyCompileError as exc:
                errors.append(f"script does not compile: {script.name}: {exc.msg}")
            finally:
                tmp = Path(str(script) + "c.tmp")
                if tmp.exists():
                    tmp.unlink()
        info["scripts"] = [s.name for s in sorted(scripts_dir.glob("*.py"))]

    # unexpected top-level entries
    for entry in root.iterdir():
        if entry.is_dir() and entry.name not in ALLOWED_DIRS and not entry.name.startswith("."):
            warnings.append(f"unexpected directory: {entry.name} (spec convention: {', '.join(sorted(ALLOWED_DIRS))})")
        if entry.is_file() and entry.name not in ("SKILL.md", "README.md", "LICENSE", "CHANGELOG.md") and entry.suffix in (".md",):
            warnings.append(f"stray markdown at skill root: {entry.name} (move into references/)")

    # size budget
    total_bytes = sum(p.stat().st_size for p in root.rglob("*") if p.is_file())
    info["total_kb"] = round(total_bytes / 1024, 1)
    if total_bytes > 1024 * 1024:
        warnings.append(f"skill is {info['total_kb']} KB; keep skills lean (< 1 MB)")

    return {"ok": not errors, "errors": errors, "warnings": warnings, "info": info}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate the QILO design skill")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    report = validate(root)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"QILO skill validation · {root.name}")
        print(f"  ok: {report['ok']}")
        for key, value in report["info"].items():
            print(f"  {key}: {value}")
        for warning in report["warnings"]:
            print(f"  WARN  {warning}")
        for error in report["errors"]:
            print(f"  ERROR {error}")
        print("  result:", "PASS" if report["ok"] else "FAIL")
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
