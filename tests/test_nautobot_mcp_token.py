"""The Nautobot MCP token is published by inventory and can never write."""

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_inventory_enables_the_nautobot_mcp_token_publisher():
    group_vars = yaml.safe_load((ROOT / "inventory/group_vars/nautobot_group.yml").read_text(encoding="utf-8"))
    assert group_vars["nautobot_mcp_token_publish_openbao"] is True
