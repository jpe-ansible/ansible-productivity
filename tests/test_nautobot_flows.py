"""The Nautobot flows write nothing unless a run asks for it."""

import re
from pathlib import Path

import yaml

GROUP_VARS = Path(__file__).resolve().parents[1] / "inventory" / "group_vars"
HOMEBOX = yaml.safe_load((GROUP_VARS / "homebox_group.yml").read_text(encoding="utf-8"))
NAUTOBOT = yaml.safe_load((GROUP_VARS / "nautobot_group.yml").read_text(encoding="utf-8"))


def test_every_flow_that_can_write_is_off_by_default():
    assert HOMEBOX["homebox_feed_apply"] is False
    assert NAUTOBOT["nautobot_collection_plan_only"] is True


def test_every_feed_target_uses_https_and_names_its_secret():
    assert HOMEBOX["homebox_feed_targets"]
    for target in HOMEBOX["homebox_feed_targets"]:
        assert target["url"].startswith("https://homebox.{{ ingress_domain }}")
        assert set(target["api_key_secret"]) == {"path", "field"}
        assert re.fullmatch(r"homebox/\w+/rw", target["api_key_secret"]["path"])
        assert re.fullmatch(r"[A-Z][A-Z0-9_]*", target["api_key_secret"]["field"])


def test_price_floor_is_five_dollars():
    assert HOMEBOX["homebox_feed_min_price_cents"] == 500


def test_no_exclude_pattern_skips_a_force_included_prefix():
    for pattern in HOMEBOX["homebox_feed_exclude_asset_tag_patterns"]:
        for prefix in HOMEBOX["homebox_feed_always_include_asset_tag_prefixes"]:
            assert not re.search(pattern, f"{prefix}-X"), f"{pattern} skips {prefix}"
