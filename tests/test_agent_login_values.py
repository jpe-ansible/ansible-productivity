"""Values of the agent logins: the publishers are on, and no group file holds a login of its own."""

from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
VALUES = {
    group: yaml.safe_load((ROOT / f"inventory/group_vars/{group}_group.yml").read_text(encoding="utf-8"))
    for group in ("vikunja", "zammad")
}


def test_the_agent_login_publishers_are_on():
    assert VALUES["vikunja"]["vikunja_token_publish_openbao"] is True
    assert VALUES["zammad"]["zammad_agent_token_publish_openbao"] is True
    assert "zammad_token_publish_openbao" not in VALUES["zammad"]


@pytest.mark.parametrize("group", VALUES)
def test_agent_logins_come_only_from_their_own_leaves(group):
    # The roles read these values themselves; one set here would replace the login they read.
    assert not {
        "vikunja_agent_read_password",
        "vikunja_agent_write_password",
        "vikunja_agent_clerk_password",
        "zammad_agent_write_api_token",
    } & set(VALUES[group])


def test_the_clerk_password_comes_from_the_apps_domain():
    users = {user["username"]: user for user in VALUES["vikunja"]["vikunja_service_users"]}
    assert "bao_apps_secrets.svc_mcp_clerk_password" in users["svc-mcp-clerk"]["password"]
