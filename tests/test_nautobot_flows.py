"""The Nautobot flows write nothing unless a run asks for it."""

from pathlib import Path
import re

import yaml

GROUP_VARS = Path(__file__).resolve().parents[1] / "inventory" / "group_vars"
HOMEBOX = yaml.safe_load((GROUP_VARS / "homebox_group.yml").read_text(encoding="utf-8"))
NAUTOBOT = yaml.safe_load((GROUP_VARS / "nautobot_group.yml").read_text(encoding="utf-8"))


def test_every_flow_that_can_write_is_off_by_default():
    assert HOMEBOX["homebox_feed_apply"] is False
    assert NAUTOBOT["nautobot_collection_plan_only"] is True


def test_no_exclude_pattern_skips_a_force_included_prefix():
    for pattern in HOMEBOX["homebox_feed_exclude_asset_tag_patterns"]:
        for prefix in HOMEBOX["homebox_feed_always_include_asset_tag_prefixes"]:
            assert not re.search(pattern, f"{prefix}-X"), f"{pattern} skips {prefix}"
