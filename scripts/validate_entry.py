#!/usr/bin/env python3
"""Lightweight structural validator for capability entries.

Checks eight section headings, required frontmatter keys, and non-empty evidence rows.
Does NOT judge evidence truth, source tier correctness, or assign scores.
"""
import pathlib
import re
import sys

REQUIRED_FRONTMATTER = [
    "id", "title", "license", "axis", "roles", "status",
    "evidence_window", "review_date", "next_review",
]
REQUIRED_SECTIONS = [
    "1. 绑定的具体工作任务",
    "2. 对应韧性约束与适用边界",
    "3. 证据表",
    "4. 为什么 AI agent 当前难以低成本替代",
    "5. 练习路径",
    "6. 雇主可验证的作品集产出物",
    "7. 复核与状态",
]


def validate(path: pathlib.Path) -> list[str]:
    errors = []
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        errors.append("missing frontmatter")
        return errors
    end = text.find("\n---\n", 4)
    if end == -1:
        errors.append("unclosed frontmatter")
        return errors
    front = text[4:end]
    body = text[end + 5:]
    for key in REQUIRED_FRONTMATTER:
        if not re.search(rf"^{key}:", front, re.M):
            errors.append(f"missing frontmatter key: {key}")
    for heading in REQUIRED_SECTIONS:
        if not re.search(rf"^##\s+{re.escape(heading)}\s*$", body, re.M):
            errors.append(f"missing section: {heading}")
    evidence_section = re.search(
        r"^##\s+3\. 证据表\s*$(.*?)(?=^##\s|\Z)", body, re.M | re.S
    )
    if evidence_section:
        rows = [l for l in evidence_section.group(1).splitlines() if l.startswith("| E")]
        if not rows:
            errors.append("evidence table has no E-rows")
        for row in rows:
            cells = [c.strip() for c in row.strip("|").split("|")]
            if len(cells) < 7 or not any(cells[1]) or cells[1] == "":
                errors.append("evidence row lacks source link")
    return errors


def main() -> int:
    targets = sorted(pathlib.Path("capabilities").glob("*.md"))
    targets = [p for p in targets if p.name != "README.md"]
    if len(sys.argv) > 1:
        targets = [pathlib.Path(a) for a in sys.argv[1:]]
    failed = False
    for p in targets:
        errs = validate(p)
        if errs:
            failed = True
            print(f"FAIL {p}: " + "; ".join(errs))
        else:
            print(f"OK   {p}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
