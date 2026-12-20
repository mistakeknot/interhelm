"""Tests for skill content."""

import yaml
from pathlib import Path


def test_skill_count(skills_dir):
    """Expected number of skills."""
    skills = list(skills_dir.glob("*/SKILL.md"))
    assert len(skills) == 5, (
        f"Expected 5 skills (aleph-diagnostics + 4 shims), found {len(skills)}: {[s.parent.name for s in skills]}"
    )


def test_skill_frontmatter(skills_dir):
    """Each SKILL.md has valid YAML frontmatter with required fields."""
    for skill_md in skills_dir.glob("*/SKILL.md"):
        content = skill_md.read_text()
        assert content.startswith("---"), f"{skill_md}: missing frontmatter"
        parts = content.split("---", 2)
        assert len(parts) >= 3, f"{skill_md}: malformed frontmatter"
        fm = yaml.safe_load(parts[1])
        assert "name" in fm, f"{skill_md}: frontmatter missing 'name'"
        assert "description" in fm, f"{skill_md}: frontmatter missing 'description'"
        assert fm["name"] == skill_md.parent.name, (
            f"{skill_md}: name '{fm['name']}' doesn't match dir '{skill_md.parent.name}'"
        )


def test_agent_count(agents_dir):
    """Expected number of agents."""
    agents = list(agents_dir.rglob("*.md"))
    assert len(agents) == 1, (
        f"Expected 1 agent, found {len(agents)}: {[a.name for a in agents]}"
    )


def test_agent_frontmatter(agents_dir):
    """Each agent .md has valid YAML frontmatter."""
    for agent_md in agents_dir.rglob("*.md"):
        content = agent_md.read_text()
        assert content.startswith("---"), f"{agent_md}: missing frontmatter"
        parts = content.split("---", 2)
        assert len(parts) >= 3, f"{agent_md}: malformed frontmatter"
        fm = yaml.safe_load(parts[1])
        assert "name" in fm, f"{agent_md}: frontmatter missing 'name'"
        assert "description" in fm, f"{agent_md}: frontmatter missing 'description'"
        assert "model" in fm, f"{agent_md}: frontmatter missing 'model'"


def test_aleph_diagnostics_and_shims_contract(skills_dir):
    """aleph-diagnostics stays under budget, resolves refs, and legacy shims redirect cleanly."""
    import re

    ad = skills_dir / "aleph-diagnostics"
    full = ad / "SKILL.md"
    compact = ad / "SKILL-compact.md"
    assert full.is_file() and compact.is_file()
    scaffold = ad / "references" / "scaffold.md"
    assert scaffold.is_file()
    assert (ad / "references" / "maturation-ladder.md").is_file()
    assert (ad / "references" / "smoke-contracts.md").is_file()
    scaffold_txt = scaffold.read_text(encoding="utf-8")
    assert "/control/" in scaffold_txt and "CLAUDE.md" in scaffold_txt
    assert len(full.read_bytes()) <= 6144
    assert len(compact.read_bytes()) <= 2048
    for p in (full, compact):
        txt = p.read_text(encoding="utf-8")
        assert not re.search(r"/(?:home|Users|root)/[A-Za-z0-9._-]+/", txt)
        for target in re.findall(r"\[[^\]]+\]\(([^)#]+)\)", txt):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            assert (p.parent / target).resolve().is_file(), f"Broken link in {p.name}: {target}"
    for shim in ("runtime-diagnostics", "diagnostic-maturation", "smoke-test-design"):
        stext = (skills_dir / shim / "SKILL.md").read_text(encoding="utf-8")
        assert len(stext.encode("utf-8")) <= 2048
        assert "interhelm:aleph-diagnostics" in stext
        assert "deprecated" in stext.lower()
    cuj = (skills_dir / "cuj-verification" / "SKILL.md").read_text(encoding="utf-8")
    assert "Cujgel" in cuj and "deprecated" in cuj.lower()


def _aleph_diagnostics_routing_violations(desc: str) -> list[str]:
    """Validate routing anchors and conciseness for aleph-diagnostics description."""
    violations: list[str] = []
    if len(desc) > 220:
        violations.append(f"description exceeds 220 chars ({len(desc)})")
    lower = desc.lower()
    for anchor in ("runtime diagnostics", "http health", "app-state", "smoke-test"):
        if anchor not in lower:
            violations.append(f"missing routing anchor {anchor!r}")
    return violations


def test_aleph_diagnostics_routing_description_and_planted_inversions(skills_dir):
    """aleph-diagnostics frontmatter keeps HTTP health/app-state routing anchors within 220 chars."""
    content = (skills_dir / "aleph-diagnostics" / "SKILL.md").read_text(encoding="utf-8")
    fm = yaml.safe_load(content.split("---", 2)[1])
    desc = str(fm["description"]).strip()
    assert _aleph_diagnostics_routing_violations(desc) == []

    # Planted-inversion negative controls: dropping HTTP health/app-state anchors or exceeding 220 chars fails.
    dropped_health = desc.replace("HTTP health and app-state endpoints", "endpoints")
    assert dropped_health != desc
    dropped_violations = _aleph_diagnostics_routing_violations(dropped_health)
    assert any("http health" in v for v in dropped_violations)
    assert any("app-state" in v for v in dropped_violations)

    overlong = desc + " " + ("x" * 20)
    assert any("220" in v for v in _aleph_diagnostics_routing_violations(overlong))
