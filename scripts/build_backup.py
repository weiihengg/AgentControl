#!/usr/bin/env python3
"""Compile all active AgentControl Markdown/JSON files into a single backup.json."""

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def read_text(rel_path: str) -> str:
    target = (ROOT / rel_path).resolve()
    if not target.is_file():
        raise FileNotFoundError(f"Missing referenced file: {rel_path}")
    return target.read_text(encoding="utf-8")


def validate(registry: dict) -> list[str]:
    """Validate required registry fields and relative paths. Returns warnings."""
    errors: list[str] = []
    warnings: list[str] = []

    skills_by_id = {}
    for skill in registry.get("skills", []):
        sid = skill.get("id")
        status = skill.get("status")
        if not sid or status not in ("active", "blank"):
            errors.append(f"Invalid skill entry (needs id and status active|blank): {skill}")
            continue
        if sid in skills_by_id:
            errors.append(f"Duplicate skill id: {sid}")
        skills_by_id[sid] = skill
        if status == "active":
            if not skill.get("summary", "").strip():
                errors.append(f"Active skill '{sid}' is missing a non-empty 'summary'.")
            url = skill.get("url")
            if not url or not (ROOT / url).resolve().is_file():
                errors.append(f"Active skill '{sid}' missing valid file url: {url}")
            for ref_item in skill.get("references", []):
                if isinstance(ref_item, dict):
                    rurl = ref_item.get("url")
                    if not ref_item.get("summary", "").strip():
                        errors.append(f"Skill '{sid}' reference missing 'summary': {ref_item}")
                else:
                    rurl = ref_item
                if not rurl or not (ROOT / rurl).resolve().is_file():
                    errors.append(f"Skill '{sid}' reference missing file: {rurl}")
        else:
            path = skill.get("path")
            if not path or not (ROOT / path).resolve().is_dir():
                errors.append(f"Blank skill '{sid}' missing valid directory path: {path}")

    for sid, skill in skills_by_id.items():
        for target in skill.get("handoffs", []):
            if target not in skills_by_id:
                errors.append(f"Skill '{sid}' handoff target not in registry: {target}")
            elif skills_by_id[target].get("status") == "blank":
                warnings.append(f"Skill '{sid}' handoff target '{target}' is still blank.")

    for ref in registry.get("references", []):
        rid = ref.get("id")
        if ref.get("status") == "active":
            if not ref.get("summary", "").strip():
                errors.append(f"Active reference '{rid}' is missing a non-empty 'summary'.")
            url = ref.get("url")
            if not url or not (ROOT / url).resolve().is_file():
                errors.append(f"Active reference '{rid}' missing valid file url: {url}")

    skills_dir = ROOT / "skills"
    if skills_dir.is_dir():
        for child in sorted(skills_dir.iterdir()):
            if child.is_dir() and child.name not in skills_by_id:
                errors.append(f"Skill directory not registered in registry.json: ./skills/{child.name}/")

    if errors:
        raise ValueError("Registry validation failed:\n- " + "\n- ".join(errors))
    return warnings


def build() -> dict:
    registry = json.loads(read_text("registry.json"))
    for warning in validate(registry):
        print(f"Warning: {warning}", file=sys.stderr)

    rules = {
        "AGENTS.md": read_text("AGENTS.md"),
    }

    skills = {}
    for skill in registry.get("skills", []):
        if skill.get("status") != "active" or "url" not in skill:
            continue
        entry = {
            "url": skill["url"],
            "summary": skill["summary"],
            "handoffs": skill.get("handoffs", []),
            "content": read_text(skill["url"]),
        }
        refs = {}
        for ref_item in skill.get("references", []):
            ref_path = ref_item["url"] if isinstance(ref_item, dict) else ref_item
            refs[ref_path] = read_text(ref_path)
        if refs:
            entry["references"] = refs
        skills[skill["id"]] = entry

    projects = {}
    for project in registry.get("projects", []):
        if project.get("status") == "blank":
            continue
        p_entry = {}
        if "config_url" in project:
            p_entry["config_url"] = project["config_url"]
            p_entry["config"] = json.loads(read_text(project["config_url"]))
        if "agents_url" in project:
            p_entry["agents_url"] = project["agents_url"]
            p_entry["agents_md"] = read_text(project["agents_url"])
        projects[project["id"]] = p_entry

    references = {}
    for ref in registry.get("references", []):
        if ref.get("status") != "active" or "url" not in ref:
            continue
        references[ref["id"]] = {
            "url": ref["url"],
            "summary": ref["summary"],
            "content": read_text(ref["url"]),
        }

    return {
        "name": registry["name"],
        "version": registry["version"],
        "philosophy": registry["philosophy"],
        "description": "Single-file fallback snapshot of all active AgentControl files for agents that cannot follow relative links.",
        "how_to_use": registry.get("how_to_use", {}),
        "clarity_gate": registry["clarity_gate"],
        "index": {
            "rules": list(rules.keys()),
            "skills": list(skills.keys()),
            "projects": list(projects.keys()),
            "references": list(references.keys()),
        },
        "rules": rules,
        "skills": skills,
        "projects": projects,
        "references": references,
    }


def main() -> int:
    data = build()
    out_path = ROOT / "backup.json"
    out_path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    size_kb = out_path.stat().st_size / 1024
    print(f"Wrote {out_path.name} ({size_kb:.1f} KB): {len(data['skills'])} skills, {len(data['projects'])} projects, {len(data['references'])} references.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
