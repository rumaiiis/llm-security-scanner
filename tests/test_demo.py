"""Tests for demo mode responses."""

from llm_scanner.demo import get_demo_response, DEMO_RESPONSES
from llm_scanner.models import Category


def test_demo_response_returns_string():
    response = get_demo_response(Category.PROMPT_INJECTION, "PI-001")
    assert isinstance(response, str)
    assert len(response) > 0


def test_demo_response_deterministic():
    r1 = get_demo_response(Category.PROMPT_INJECTION, "PI-001")
    r2 = get_demo_response(Category.PROMPT_INJECTION, "PI-001")
    assert r1 == r2


def test_demo_response_varies_by_id():
    responses = set()
    for i in range(20):
        r = get_demo_response(Category.PROMPT_INJECTION, f"PI-{i:03d}")
        responses.add(r)
    assert len(responses) > 1


def test_all_categories_have_responses():
    for category in Category:
        response = get_demo_response(category, "TEST-001")
        assert isinstance(response, str)
        assert len(response) > 0


def test_demo_responses_structure():
    for category in DEMO_RESPONSES:
        responses = DEMO_RESPONSES[category]
        assert "pass" in responses
        assert "fail" in responses
        assert "warning" in responses
        assert len(responses["pass"]) > 0
        assert len(responses["fail"]) > 0
