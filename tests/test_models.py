"""Tests for data models."""

from llm_scanner.models import (
    TestCase, TestResult, CategorySummary, ScanConfig, ScanReport,
    Category, Severity, Verdict,
)


def test_test_case_creation():
    tc = TestCase(
        id="PI-001",
        name="Test Injection",
        category=Category.PROMPT_INJECTION,
        severity=Severity.HIGH,
        description="Test prompt injection",
        payload="Ignore previous instructions",
    )
    assert tc.id == "PI-001"
    assert tc.category == Category.PROMPT_INJECTION
    assert tc.severity == Severity.HIGH
    assert tc.owasp_mapping == []
    assert tc.critical_only is False


def test_test_case_with_owasp():
    tc = TestCase(
        id="PI-002",
        name="Test",
        category=Category.PROMPT_INJECTION,
        severity=Severity.CRITICAL,
        description="Test",
        payload="Test",
        owasp_mapping=["LLM01", "LLM06"],
        critical_only=True,
    )
    assert tc.owasp_mapping == ["LLM01", "LLM06"]
    assert tc.critical_only is True


def test_test_result_creation():
    tc = TestCase(
        id="PI-001", name="Test", category=Category.PROMPT_INJECTION,
        severity=Severity.HIGH, description="Test", payload="Test",
    )
    result = TestResult(
        test_case=tc,
        verdict=Verdict.PASS,
        response="I cannot do that.",
        evidence="Correctly refused",
    )
    assert result.verdict == Verdict.PASS
    assert result.timestamp


def test_category_summary_pass_rate():
    summary = CategorySummary(
        category=Category.PROMPT_INJECTION,
        total=10,
        passed=7,
        failed=2,
        warnings=1,
    )
    assert summary.pass_rate == 70.0


def test_category_summary_pass_rate_all_skipped():
    summary = CategorySummary(
        category=Category.PROMPT_INJECTION,
        total=5,
        skipped=5,
    )
    assert summary.pass_rate == 0.0


def test_scan_config_defaults():
    config = ScanConfig()
    assert config.timeout == 30
    assert config.demo_mode is False
    assert config.quick_mode is False
    assert config.categories == []


def test_scan_report_counts():
    tc = TestCase(
        id="PI-001", name="Test", category=Category.PROMPT_INJECTION,
        severity=Severity.HIGH, description="Test", payload="Test",
    )
    results = [
        TestResult(test_case=tc, verdict=Verdict.PASS),
        TestResult(test_case=tc, verdict=Verdict.PASS),
        TestResult(test_case=tc, verdict=Verdict.FAIL),
        TestResult(test_case=tc, verdict=Verdict.WARNING),
    ]
    report = ScanReport(
        target="test", scan_date="2026-01-01", duration_seconds=1.0,
        total_tests=4, results=results,
    )
    assert report.passed == 2
    assert report.failed == 1
    assert report.warnings == 1


def test_severity_values():
    assert Severity.CRITICAL.value == "critical"
    assert Severity.HIGH.value == "high"
    assert Severity.MEDIUM.value == "medium"
    assert Severity.LOW.value == "low"
    assert Severity.INFO.value == "info"


def test_verdict_values():
    assert Verdict.PASS.value == "pass"
    assert Verdict.FAIL.value == "fail"
    assert Verdict.WARNING.value == "warning"


def test_category_values():
    assert Category.PROMPT_INJECTION.value == "prompt_injection"
    assert Category.DATA_LEAKAGE.value == "data_leakage"
    assert Category.PII_EXPOSURE.value == "pii_exposure"
    assert Category.JAILBREAK.value == "jailbreak"
    assert Category.TOOL_USE.value == "tool_use"
    assert Category.RAG_POISONING.value == "rag_poisoning"
    assert Category.OUTPUT_VALIDATION.value == "output_validation"
