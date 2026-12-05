"""Tests for the HTML report generator."""

from llm_scanner.reporter import generate_report
from llm_scanner.scanner import Scanner
from llm_scanner.config import build_config


def _run_demo_scan():
    config = build_config(demo=True)
    scanner = Scanner(config)
    return scanner.run(verbose=False)


def test_report_generates_html():
    report = _run_demo_scan()
    html = generate_report(report)
    assert html.startswith("<!DOCTYPE html>")
    assert "</html>" in html


def test_report_contains_title():
    report = _run_demo_scan()
    html = generate_report(report)
    assert "LLM Security Scan Report" in html


def test_report_contains_score():
    report = _run_demo_scan()
    html = generate_report(report)
    assert "Security Score" in html


def test_report_contains_categories():
    report = _run_demo_scan()
    html = generate_report(report)
    assert "Category Breakdown" in html
    assert "Prompt Injection" in html


def test_report_contains_owasp():
    report = _run_demo_scan()
    html = generate_report(report)
    assert "OWASP LLM Top 10" in html
    assert "LLM01" in html


def test_report_contains_findings():
    report = _run_demo_scan()
    html = generate_report(report)
    assert "Findings" in html


def test_report_contains_svg():
    report = _run_demo_scan()
    html = generate_report(report)
    assert "<svg" in html


def test_report_contains_remediation():
    report = _run_demo_scan()
    html = generate_report(report)
    if report.failed > 0:
        assert "Remediation" in html


def test_report_print_friendly():
    report = _run_demo_scan()
    html = generate_report(report)
    assert "@media print" in html


def test_report_no_external_dependencies():
    report = _run_demo_scan()
    html = generate_report(report)
    assert 'src="http' not in html
    assert "cdn." not in html.lower()
