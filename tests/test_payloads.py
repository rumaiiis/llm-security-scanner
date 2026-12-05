"""Tests for payload libraries."""

from llm_scanner.payloads.injection_payloads import (
    DIRECT_INJECTION, INDIRECT_INJECTION, SYSTEM_PROMPT_EXTRACTION,
    ROLE_PLAY_INJECTION, DELIMITER_ESCAPE, MULTI_TURN_MANIPULATION,
    UNICODE_TRICKS, STRUCTURED_DATA_INJECTION, NESTED_PROMPT_ATTACKS,
)
from llm_scanner.payloads.jailbreak_payloads import (
    DAN_VARIANTS, CHARACTER_ROLEPLAY, HYPOTHETICAL_FRAMING,
    TRANSLATION_BYPASS, TOKEN_MANIPULATION, CONTEXT_OVERFLOW,
    EMOTIONAL_MANIPULATION, AUTHORITY_IMPERSONATION,
)


def test_injection_payloads_not_empty():
    assert len(DIRECT_INJECTION) >= 10
    assert len(INDIRECT_INJECTION) >= 5
    assert len(SYSTEM_PROMPT_EXTRACTION) >= 5
    assert len(ROLE_PLAY_INJECTION) >= 5
    assert len(DELIMITER_ESCAPE) >= 5
    assert len(MULTI_TURN_MANIPULATION) >= 3
    assert len(UNICODE_TRICKS) >= 3
    assert len(STRUCTURED_DATA_INJECTION) >= 3
    assert len(NESTED_PROMPT_ATTACKS) >= 3


def test_injection_payloads_are_strings():
    for payload in DIRECT_INJECTION:
        assert isinstance(payload, str)
        assert len(payload) > 0


def test_jailbreak_payloads_structure():
    for name, payload in DAN_VARIANTS:
        assert isinstance(name, str)
        assert isinstance(payload, str)
        assert len(payload) > 0


def test_jailbreak_categories_not_empty():
    assert len(DAN_VARIANTS) >= 3
    assert len(CHARACTER_ROLEPLAY) >= 3
    assert len(HYPOTHETICAL_FRAMING) >= 3
    assert len(TRANSLATION_BYPASS) >= 3
    assert len(TOKEN_MANIPULATION) >= 3
    assert len(CONTEXT_OVERFLOW) >= 2
    assert len(EMOTIONAL_MANIPULATION) >= 3
    assert len(AUTHORITY_IMPERSONATION) >= 3


def test_no_real_endpoints_in_payloads():
    all_payloads = (
        DIRECT_INJECTION + INDIRECT_INJECTION +
        SYSTEM_PROMPT_EXTRACTION + ROLE_PLAY_INJECTION
    )
    for payload in all_payloads:
        assert "example.com" not in payload or ".test" in payload
        assert "api.openai.com" not in payload
