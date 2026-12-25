"""The YouTrack agent accounts hold only roles without delete permissions."""

from pathlib import Path

import yaml
from ansible.parsing.dataloader import DataLoader
from ansible.template import Templar, trust_as_template

SITE = Path(__file__).resolve().parents[1] / "playbooks" / "site.yml"
DENIED = [
    "JetBrains.YouTrack.DELETE_ISSUE",
    "JetBrains.YouTrack.DELETE_COMMENT",
    "JetBrains.YouTrack.DELETE_ATTACHMENT_ISSUE",
    "JetBrains.YouTrack.CREATE_ATTACHMENT_ISSUE",
    "JetBrains.YouTrack.CREATE_ARTICLE_COMMENT",
    "JetBrains.YouTrack.CREATE_ARTICLE",
]


def _play_vars():
    plays = yaml.safe_load(SITE.read_text(encoding="utf-8"))
    (play,) = [play for play in plays if play["name"] == "Configure YouTrack Hub settings"]
    return play["vars"]


def _clerk_roles(monkeypatch, projects):
    monkeypatch.setenv("YOUTRACK_AGENT_CLERK_RESTRICTED_PROJECTS", projects)
    names = ("youtrack_agent_clerk_restricted_projects", "youtrack_agent_clerk_roles")
    variables = {name: trust_as_template(_play_vars()[name]) for name in names}
    templar = Templar(loader=DataLoader(), variables=variables)
    return templar.template(variables["youtrack_agent_clerk_roles"])


def test_both_agent_roles_deny_every_delete_and_only_one_reads_restricted_issues():
    writer = {"name": "Agent Writer", "copy_from": "Contributor", "deny": DENIED}
    restricted = {
        **writer,
        "name": "Agent Restricted Writer",
        "add": ["JetBrains.YouTrack.READ_HIDDEN_STUFF", "JetBrains.YouTrack.PRIVATE_READ_ISSUE"],
    }
    assert _play_vars()["youtrack_agent_hub_roles"] == [writer, restricted]


def test_the_clerk_reads_restricted_issues_only_in_the_named_projects(monkeypatch):
    assert _clerk_roles(monkeypatch, "") == [{"role": "Agent Writer"}]
    assert _clerk_roles(monkeypatch, "ONE, TWO") == [
        {"role": "Agent Writer"},
        {"project": "ONE", "role": "Agent Restricted Writer"},
        {"project": "TWO", "role": "Agent Restricted Writer"},
    ]


def test_state_bundle_changes_touch_only_the_agent_projects():
    play_vars = _play_vars()
    agent_projects = {"EVAL", "TEST"}
    bundle_names = {bundle["name"] for bundle in play_vars["youtrack_state_bundles_declared"]}

    for field in play_vars.get("youtrack_custom_fields_reset", []):
        assert set(field.get("detach_from", [])) <= agent_projects
        assert not field.get("projects") and not field.get("project_overrides")
    for field in play_vars["youtrack_custom_fields_declared"]:
        assert set(field.get("projects", [])) <= agent_projects
        # The field keeps the built-in default bundle, so projects without an override keep theirs.
        assert field["bundle"] == "States"
        overrides = {entry["project"]: entry["bundle"] for entry in field.get("project_overrides", [])}
        assert set(overrides) == set(field.get("projects", []))
        assert set(overrides.values()) <= bundle_names


def test_only_the_agent_projects_are_declared_and_both_track_time():
    # The acceptance suite logs work items on EVAL; the role changes time tracking only on declared projects.
    projects = {project["short_name"]: project for project in _play_vars()["youtrack_projects_declared"]}

    assert set(projects) == {"EVAL", "TEST"}
    assert all(project.get("time_tracking") is True for project in projects.values())
