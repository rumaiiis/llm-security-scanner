"""Tests for scan configuration."""

import pytest
from llm_scanner.config import build_config, validate_config, SUPPORTED_CATEGORIES


def test_build_config_defaults():
    config = build_config(demo=True)
    assert config.demo_mode is True
    assert config.categories == SUPPORTED_CATEGORIES
    assert config.timeout == 30


def test_build_config_with_categories():
    config = build_config(
        demo=True,
        categories=["prompt_injection", "pii_exposure"],
    )
    assert config.categories == ["prompt_injection", "pii_exposure"]


def test_build_config_invalid_category():
    with pytest.raises(ValueError, match="Unknown category"):
        build_config(demo=True, categories=["fake_category"])


def test_build_config_target():
    config = build_config(
        target="https://api.example.test/v1/chat",
        api_key="test-key-123",
    )
    assert config.target_url == "https://api.example.test/v1/chat"
    assert config.api_key == "test-key-123"


def test_validate_config_demo_mode():
    config = build_config(demo=True)
    errors = validate_config(config)
    assert errors == []


def test_validate_config_missing_target():
    config = build_config()
    errors = validate_config(config)
    assert any("Target URL" in e for e in errors)


def test_validate_config_missing_api_key():
    config = build_config(target="https://api.example.test/v1/chat")
    errors = validate_config(config)
    assert any("API key" in e for e in errors)


def test_validate_config_valid():
    config = build_config(
        target="https://api.example.test/v1/chat",
        api_key="test-key",
    )
    errors = validate_config(config)
    assert errors == []


def test_validate_config_bad_timeout():
    config = build_config(demo=True, timeout=0)
    errors = validate_config(config)
    assert any("Timeout" in e for e in errors)


def test_supported_categories_count():
    assert len(SUPPORTED_CATEGORIES) == 7
