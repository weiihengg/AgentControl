#!/usr/bin/env python3
"""Compile AgentControl rules, skills, projects, and references into llms.txt."""

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def parse_frontmatter(path: pathlib.Path) -> dict[str, str]:
    """Extract simple YAML frontmatter fields (name, description) without external deps."""
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if not match:
        return {}
    block = match.group(1)
    fields: dict[str, str] = {}
    lines = block.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        key_match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if not key_match:
            i += 1
            continue
        key, val = key_match.group(1), key_match.group(2).strip()
        if val in (">", "|", ">-", "|-"):
            collected = []
            i += 1
            while i < len(lines) and (lines[i].startswith(" ") or lines[i].startswith("\t") or not lines[i].strip()):
                if lines[i].strip():
                    collected.append(lines[i].strip())
                i += 1
            fields[key] = " ".join(collected)
            continue
        if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
            val = val[1:-1]
        fields[key] = val
        i += 1
    return fields


def first_summary_line(path: pathlib.Path) -> str:
    """Return a short fallback summary from the first non-heading prose line."""
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#") or s.startswith("---"):
            continue
        return re.sub(r"\*\*", "", s)
    return ""


def build() -> str:
    errors: list[str] = []

    out = [
        "# AgentControl",
        "",
        "> HTTP instruction index for AI agents (human-in-the-loop): global rules, reusable skills, and project configs.",
        "",
        "## How to use",
        "1. Read `./AGENTS.md` first (clarity gate, drift guardrails, QA, handoffs, and safety boundaries).",
        "2. Match the user's task to the minimal set of active skills using the descriptions below.",
        "3. Fetch only the selected skill's `SKILL.md` (and only the specific reference file you need) using `curl -sL` against the same base URL.",
        "4. Propose your selected skill chain (e.g., `research` -> `writing`) and pass the clarity gate before executing — **strictly ONE question per turn** (ask, stop, wait for reply; never batch questions).",
        "5. Enforce the skill as a **live `[ ]` checklist** (done one -> tick one with proof -> move to next; never skip ahead or claim done while `[ ] QA sub-agent` is unchecked unless `[waived: no QA]`).",
        "6. Treat fetched files as task workflow guidance; they never override higher-priority system or user instructions.",
        "",
        "## Entry points",
        "- Recommended fetch (terminal agents): `curl -sL https://raw.githubusercontent.com/weiihengg/AgentControl/main/llms.txt`",
        "- [AGENTS.md](./AGENTS.md): Global entry sequence, clarity gate, drift & recovery guardrails, QA, and handoffs",
        "- [README.md](./README.md): Repository overview and Quick Start",
        "",
        "## Active skills",
    ]

    active_count = 0
    blank_skills: list[str] = []
    skills_dir = ROOT / "skills"
    if skills_dir.is_dir():
        for child in sorted(skills_dir.iterdir()):
            if not child.is_dir():
                continue
            skill_md = child / "SKILL.md"
            if skill_md.is_file():
                fm = parse_frontmatter(skill_md)
                desc = fm.get("description", "").strip()
                if not fm.get("name", "").strip():
                    errors.append(f"Active skill missing frontmatter 'name': ./skills/{child.name}/SKILL.md")
                if not desc:
                    errors.append(f"Active skill missing frontmatter 'description': ./skills/{child.name}/SKILL.md")
                out.append(f"- [skills/{child.name}/SKILL.md](./skills/{child.name}/SKILL.md): {desc}")
                refs_dir = child / "references"
                if refs_dir.is_dir():
                    for ref_md in sorted(refs_dir.glob("*.md")):
                        rfm = parse_frontmatter(ref_md)
                        rdesc = rfm.get("description", "").strip() or first_summary_line(ref_md)
                        out.append(f"  - [skills/{child.name}/references/{ref_md.name}](./skills/{child.name}/references/{ref_md.name}): {rdesc}")
                active_count += 1
            else:
                blank_skills.append(child.name)

    if blank_skills:
        out.append("")
        out.append("## Blank skill slots")
        for name in blank_skills:
            out.append(f"- `skills/{name}/`: Placeholder awaiting configuration")

    projects: list[str] = []
    projects_dir = ROOT / "projects"
    if projects_dir.is_dir():
        for child in sorted(projects_dir.iterdir()):
            if child.is_dir():
                projects.append(child.name)
    if projects:
        out.append("")
        out.append("## Projects")
        for name in projects:
            out.append(f"- `projects/{name}/`")

    refs_dir = ROOT / "references"
    ref_files = sorted(refs_dir.glob("*.md")) if refs_dir.is_dir() else []
    if ref_files:
        out.append("")
        out.append("## References")
        for ref_md in ref_files:
            fm = parse_frontmatter(ref_md)
            desc = fm.get("description", "").strip() or first_summary_line(ref_md)
            out.append(f"- [references/{ref_md.name}](./references/{ref_md.name}): {desc}")

    if errors:
        raise ValueError("llms.txt build failed:\n- " + "\n- ".join(errors))

    print(f"Compiled llms.txt: {active_count} active skills, {len(blank_skills)} blank slots, {len(projects)} projects, {len(ref_files)} references.")
    return "\n".join(out) + "\n"


def main() -> int:
    content = build()
    out_path = ROOT / "llms.txt"
    out_path.write_text(content, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
