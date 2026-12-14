"""Contract tests for the adapter, plugin metadata, and translations."""

import json
import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock

import yaml

from adapter_config import (
    ADAPTER_I18N_RESOURCES,
    ADAPTER_ID,
    CONFIG_METADATA,
    DEFAULT_CONFIG,
    register_onebot_alias,
)

ROOT = Path(__file__).resolve().parents[1]


def test_onebot_alias_does_not_overwrite_another_adapter(monkeypatch):
    aliases = {}
    onebot = object()
    logger = Mock()
    monkeypatch.setitem(sys.modules, "astrbot.api", SimpleNamespace(logger=logger))
    monkeypatch.setitem(
        sys.modules,
        "astrbot.core.star.filter.platform_adapter_type",
        SimpleNamespace(
            ADAPTER_NAME_2_TYPE=aliases, PlatformAdapterType=SimpleNamespace(AIOCQHTTP=onebot)
        ),
    )
    register_onebot_alias()
    assert aliases[ADAPTER_ID] is onebot
    other = aliases[ADAPTER_ID] = object()
    register_onebot_alias()
    assert aliases[ADAPTER_ID] is other
    logger.warning.assert_called_once()


def test_localized_fields_match_adapter_and_plugin_metadata():
    fields = DEFAULT_CONFIG.keys() - {"id"}
    assert CONFIG_METADATA.keys() == fields
    assert CONFIG_METADATA["ws_reverse_token"]["secret"] is True
    metadata = yaml.safe_load((ROOT / "metadata.yaml").read_text(encoding="utf-8"))
    paths = {p.stem: p for p in (ROOT / ".astrbot-plugin" / "i18n").glob("*.json")}
    assert paths.keys() == ADAPTER_I18N_RESOURCES.keys()
    for locale, translations in ADAPTER_I18N_RESOURCES.items():
        assert translations.keys() == fields
        for key, labels in translations.items():
            for label in ("description", "hint"):
                assert labels[label].strip()
                if locale == "zh-CN":
                    assert labels[label] == CONFIG_METADATA[key][label]
        localized = json.loads(paths[locale].read_text(encoding="utf-8"))["metadata"]
        assert localized.keys() == {"display_name", "short_desc", "desc"}
        assert all(value.strip() for value in localized.values())
        if locale == "zh-CN":
            assert localized == {key: metadata[key] for key in localized}
