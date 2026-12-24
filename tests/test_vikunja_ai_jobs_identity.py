"""The Vikunja group enables the publication of the AI Jobs token."""

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def _yaml(path: Path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def test_the_vikunja_group_enables_ai_jobs_token_publication():
    group_vars = _yaml(ROOT / "inventory/group_vars/vikunja_group.yml")
    assert group_vars["vikunja_ai_jobs_publish_openbao"] is True
