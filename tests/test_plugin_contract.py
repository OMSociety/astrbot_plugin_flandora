"""Contract tests for the adapter, plugin metadata, and translations."""

import json
from pathlib import Path

import pytest

from adapter_config import (
    ADAPTER_DESCRIPTION,
    ADAPTER_DISPLAY_NAME,
    ADAPTER_I18N_RESOURCES,
    ADAPTER_ID,
    CONFIG_METADATA,
    DEFAULT_CONFIG,
)

ROOT = Path(__file__).resolve().parents[1]


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def test_adapter_identity_and_reverse_ws_defaults():
    assert ADAPTER_ID == "flandora"
    assert ADAPTER_DISPLAY_NAME == "微信个人号"
    assert ADAPTER_DESCRIPTION
    assert DEFAULT_CONFIG == {
        "id": ADAPTER_ID,
        "ws_reverse_host": "127.0.0.1",
        "ws_reverse_port": 7999,
        "ws_reverse_token": "",
    }


def test_config_metadata_documents_every_adapter_field():
    adapter_fields = {"ws_reverse_host", "ws_reverse_port", "ws_reverse_token"}
    assert set(CONFIG_METADATA) == adapter_fields
    assert CONFIG_METADATA["ws_reverse_token"]["secret"] is True
    for field in adapter_fields:
        assert CONFIG_METADATA[field]["description"]
        assert CONFIG_METADATA[field]["hint"]


def test_adapter_i18n_covers_the_same_fields():
    field_sets = {locale: set(resources) for locale, resources in ADAPTER_I18N_RESOURCES.items()}
    assert field_sets == {
        "zh-CN": {"ws_reverse_host", "ws_reverse_port", "ws_reverse_token"},
        "en-US": {"ws_reverse_host", "ws_reverse_port", "ws_reverse_token"},
    }
    for resources in ADAPTER_I18N_RESOURCES.values():
        for values in resources.values():
            assert values["description"]
            assert values["hint"]


def test_metadata_is_minimal_and_logo_exists():
    yaml = pytest.importorskip("yaml")
    metadata = yaml.safe_load((ROOT / "metadata.yaml").read_text(encoding="utf-8"))

    assert metadata["name"] == "flandora"
    assert metadata["version"] == "1.0.0"
    assert metadata["author"] == "OMSociety"
    assert metadata["category"] == "platform_adapter"
    assert metadata["repo"] == "https://github.com/OMSociety/astrbot_plugin_flandora"
    assert "views" not in metadata
    assert not (ROOT / "_conf_schema.json").exists()
    assert (ROOT / "logo.png").is_file()


def test_locales_expose_the_same_metadata():
    zh = load_json(ROOT / ".astrbot-plugin" / "i18n" / "zh-CN.json")
    en = load_json(ROOT / ".astrbot-plugin" / "i18n" / "en-US.json")

    assert set(zh) == set(en) == {"metadata"}
    assert set(zh["metadata"]) == set(en["metadata"])
    assert all(zh["metadata"].values())
    assert all(en["metadata"].values())
