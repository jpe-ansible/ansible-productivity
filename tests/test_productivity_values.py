"""The converge plays keep the order, isolation and reach the values depend on."""

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SITE = yaml.safe_load((ROOT / "playbooks" / "site.yml").read_text(encoding="utf-8"))
LOADER = yaml.safe_load((ROOT / "inventory" / "load_tofu.yml").read_text(encoding="utf-8"))
VALUES_PLAY = "Read the private values of our services"
GATE_PLAY = "Fail the run if any isolated play recorded a failure"
APPS_PREFIX = "jacobpevans.apps."
ROLE_MODULES = ("ansible.builtin.include_role", "ansible.builtin.import_role")
LOADER_GROUP_KEYS = ("inventory_resolve_container_groups", "inventory_resolve_vm_groups")
NO_PRIVATE_VALUE_ROLES = {"jacobpevans.apps.iconify_api"}


def _play(name):
    (match,) = [play for play in SITE if play["name"] == name]
    return match


def _tasks(tasks):
    """Every task of a play, descending into block, rescue and always."""
    for task in tasks or []:
        yield task
        for section in ("block", "rescue", "always"):
            yield from _tasks(task.get(section))


def _tags(play):
    tags = play.get("tags") or []
    return [tags] if isinstance(tags, str) else list(tags)


def _host_groups(play):
    """The host groups a play names; an imported playbook names none of its own."""
    hosts = play.get("hosts")
    if hosts is None:
        return set()
    entries = [hosts] if isinstance(hosts, str) else list(hosts)
    return {group for entry in entries for group in str(entry).replace(",", ":").split(":")}


def _apps_roles(play):
    return [
        task[module]["name"]
        for task in _tasks(play.get("tasks"))
        for module in ROLE_MODULES
        if str((task.get(module) or {}).get("name", "")).startswith(APPS_PREFIX)
    ]


def _recorded_names(play):
    return {
        (task.get("vars") or {})["_isolated_play_name"]
        for task in _tasks(play.get("tasks"))
        if (task.get("vars") or {}).get("_isolated_play_name")
    }


def test_the_values_play_runs_before_and_covers_every_service_play():
    values_index = SITE.index(_play(VALUES_PLAY))
    services = [(index, play) for index, play in enumerate(SITE) if _apps_roles(play)]
    assert services, "no play includes a role of jacobpevans.apps"
    groups = {"localhost"}
    for index, play in services:
        assert index > values_index, f"{play['name']} runs before the values"
        if any(role not in NO_PRIVATE_VALUE_ROLES for role in _apps_roles(play)):
            groups |= _host_groups(play)
    assert groups <= _host_groups(_play(VALUES_PLAY))
    assert "always" in _tags(_play(VALUES_PLAY))


def test_icons_guest_runs_iconify_api_without_private_values():
    play = _play("Configure the icon server")
    assert _host_groups(play) == {"icons_group"}
    assert _apps_roles(play) == ["jacobpevans.apps.iconify_api"]
    assert "icons_group" not in _host_groups(_play(VALUES_PLAY))
    baseline = next(
        play for play in SITE
        if play.get("ansible.builtin.import_playbook") == "jacobpevans.platform.baseline"
    )
    assert "icons_group" in baseline["vars"]["baseline_hosts"].split(":")


def test_only_the_loader_and_the_baseline_are_imported():
    # The other tests see no play of an imported playbook, so a third import needs its own check.
    imported = [play["ansible.builtin.import_playbook"] for play in SITE if "hosts" not in play]
    assert imported == ["../inventory/load_tofu.yml", "jacobpevans.platform.baseline"]


def test_the_values_play_needs_no_privilege_escalation():
    play = _play(VALUES_PLAY)
    assert "localhost" in _host_groups(play)
    assert play["become"] is False
    # inventory/group_vars/all.yml sets ansible_become, which outranks `become: false`.
    assert play["vars"]["ansible_become"] is False


def test_every_service_play_records_its_failure_and_the_last_play_gates_the_run():
    # The converge plays only; an on-request play runs alone, so its failure may abort the run.
    for play in SITE:
        if _apps_roles(play) and "never" not in _tags(play):
            assert _recorded_names(play), f"{play['name']} is not isolated"
    assert {name for play in SITE for name in _recorded_names(play)} == {
        "nautobot",
        "vikunja",
        "zammad",
        "leantime",
        "homebox",
        "homarr",
        "icons",
        "youtrack",
    }
    assert SITE[-1]["name"] == GATE_PLAY
    assert _tags(_play(GATE_PLAY)) == ["always"]


def test_only_the_plays_of_the_untouched_paths_carry_the_never_tag():
    on_request = {play["name"]: _tags(play) for play in SITE if "never" in _tags(play)}
    assert set(on_request) == {
        "Report the Vikunja project webhooks",
        "Reconcile the Vikunja project webhooks",
        "Send one unsigned delivery to the OpenHands events route",
        "Configure YouTrack Hub settings",
    }
    own_tags = []
    for name, tags in on_request.items():
        assert tags[0] == "never" and len(tags) == 2, name
        own_tags.append(tags[1])
    assert len(own_tags) == len(set(own_tags)), "two on-request plays share a tag"


def test_the_loader_adds_a_group_for_each_host_group_a_play_names():
    added = {
        group
        for play in LOADER
        for task in _tasks(play.get("tasks"))
        for key in LOADER_GROUP_KEYS
        for group in (task.get("vars") or {}).get(key) or {}
    }
    named = {group for play in SITE for group in _host_groups(play)} - {"localhost"}
    assert named, "no play names a host group"
    assert named <= added
