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


def build() -> dict:
    registry = json.loads(read_text("registry.json"))

    rules = {
        "AGENTS.md": read_text("AGENTS.md"),
    }

    skills = {}
    for skill in registry.get("skills", []):
        if skill.get("status") != "active" or "url" not in skill:
            continue
        entry = {
            "url": skill["url"],
            "handoffs": skill.get("handoffs", []),
            "content": read_text(skill["url"]),
        }
        refs = {}
        for ref_path in skill.get("references", []):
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
            "content": read_text(ref["url"]),
        }

    return {
        "name": registry["name"],
        "version": registry["version"],
        "philosophy": registry["philosophy"],
        "description": "Single-file fallback snapshot of all active AgentControl files for agents that cannot follow relative links.",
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
