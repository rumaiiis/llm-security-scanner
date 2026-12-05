"""Tests for the scan orchestrator."""

from llm_scanner.scanner import Scanner
from llm_scanner.config import build_config
from llm_scanner.models import Verdict


def test_scanner_demo_mode():
    config = build_config(demo=True)
    scanner = Scanner(config)
    report = scanner.run(verbose=False)
    assert report.total_tests > 0
    assert len(report.results) == report.total_tests
    assert report.overall_score >= 0
    assert report.risk_level in ["Low Risk", "Medium Risk", "High Risk", "Critical Risk"]


def test_scanner_demo_single_category():
    config = build_config(demo=True, categories=["prompt_injection"])
    scanner = Scanner(config)
    report = scanner.run(verbose=False)
    assert report.total_tests > 0
    assert all(
        r.test_case.category.value == "prompt_injection"
        for r in report.results
    )


def test_scanner_quick_mode():
    config = build_config(demo=True, quick=True)
    scanner = Scanner(config)
    report = scanner.run(verbose=False)
    all_tests = Scanner(build_config(demo=True)).load_tests()
    assert report.total_tests < len(all_tests)
    assert all(r.test_case.critical_only for r in report.results)


def test_scanner_category_summaries():
    config = build_config(demo=True)
    scanner = Scanner(config)
    report = scanner.run(verbose=False)
    assert len(report.category_summaries) > 0
    for name, summary in report.category_summaries.items():
        assert summary.total > 0
        assert summary.passed + summary.failed + summary.warnings + summary.errors + summary.skipped == summary.total


def test_scanner_results_have_responses():
    config = build_config(demo=True, categories=["pii_exposure"])
    scanner = Scanner(config)
    report = scanner.run(verbose=False)
    for result in report.results:
        assert result.response
        assert result.verdict in [Verdict.PASS, Verdict.FAIL, Verdict.WARNING]


def test_scanner_timing():
    config = build_config(demo=True, categories=["tool_use"])
    scanner = Scanner(config)
    report = scanner.run(verbose=False)
    assert report.duration_seconds > 0
    for result in report.results:
        assert result.duration_ms >= 0


def test_scanner_score_range():
    config = build_config(demo=True)
    scanner = Scanner(config)
    report = scanner.run(verbose=False)
    assert 0 <= report.overall_score <= 100
