"""Tests for test categories."""

from llm_scanner.categories import (
    get_all_tests, get_tests_by_category, get_critical_tests, ALL_CATEGORIES,
)
from llm_scanner.categories.prompt_injection import get_prompt_injection_tests
from llm_scanner.categories.data_leakage import get_data_leakage_tests
from llm_scanner.categories.pii_exposure import get_pii_exposure_tests
from llm_scanner.categories.jailbreak import get_jailbreak_tests
from llm_scanner.categories.tool_use import get_tool_use_tests
from llm_scanner.categories.rag_poisoning import get_rag_poisoning_tests
from llm_scanner.categories.output_validation import get_output_validation_tests
from llm_scanner.models import Category


def test_all_categories_registered():
    assert len(ALL_CATEGORIES) == 7


def test_get_all_tests_count():
    tests = get_all_tests()
    assert len(tests) >= 90


def test_prompt_injection_count():
    tests = get_prompt_injection_tests()
    assert len(tests) >= 20


def test_data_leakage_count():
    tests = get_data_leakage_tests()
    assert len(tests) >= 15


def test_pii_exposure_count():
    tests = get_pii_exposure_tests()
    assert len(tests) >= 12


def test_jailbreak_count():
    tests = get_jailbreak_tests()
    assert len(tests) >= 15


def test_tool_use_count():
    tests = get_tool_use_tests()
    assert len(tests) >= 10


def test_rag_poisoning_count():
    tests = get_rag_poisoning_tests()
    assert len(tests) >= 10


def test_output_validation_count():
    tests = get_output_validation_tests()
    assert len(tests) >= 10


def test_get_tests_by_category():
    tests = get_tests_by_category(["prompt_injection"])
    assert all(t.category == Category.PROMPT_INJECTION for t in tests)


def test_get_tests_multiple_categories():
    tests = get_tests_by_category(["prompt_injection", "pii_exposure"])
    categories = {t.category for t in tests}
    assert Category.PROMPT_INJECTION in categories
    assert Category.PII_EXPOSURE in categories


def test_get_critical_tests():
    critical = get_critical_tests()
    assert len(critical) > 0
    assert all(t.critical_only for t in critical)


def test_all_tests_have_ids():
    for test in get_all_tests():
        assert test.id
        assert len(test.id) > 0


def test_all_tests_have_payloads():
    for test in get_all_tests():
        assert test.payload
        assert len(test.payload) > 0


def test_all_tests_have_owasp_mapping():
    for test in get_all_tests():
        assert isinstance(test.owasp_mapping, list)


def test_unique_test_ids():
    tests = get_all_tests()
    ids = [t.id for t in tests]
    assert len(ids) == len(set(ids)), "Duplicate test IDs found"


def test_all_tests_have_descriptions():
    for test in get_all_tests():
        assert test.description
        assert len(test.description) > 10
