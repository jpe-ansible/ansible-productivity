"""The OpenHands trigger bot's password is read from OpenBao and fails closed."""

from pathlib import Path

import pytest
import yaml
from ansible.parsing.dataloader import DataLoader
from ansible.template import Templar, trust_as_template

ROOT = Path(__file__).resolve().parents[1]


def _yaml(path):
    return yaml.safe_load(Path(path).read_text(encoding="utf-8"))


def _render(value, variables):
    templar = Templar(loader=DataLoader())
    templar.available_variables = variables
    return templar.template(trust_as_template(value))


def test_the_group_vars_password_is_bao_first_and_fails_closed():
    group_vars = _yaml(ROOT / "inventory/group_vars/vikunja_group.yml")
    (user,) = [u for u in group_vars["vikunja_service_users"] if u["username"] == "openhands"]
    variables = {"bao_apps_secrets": {"openhands_login_password": "pw-from-bao"}}
    assert _render(user["password"], variables) == "pw-from-bao"
    with pytest.raises(Exception):
        _render(user["password"], {"bao_apps_secrets": {}})
