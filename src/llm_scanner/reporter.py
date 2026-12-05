"""HTML report generator with inline SVG charts."""

import html
from datetime import datetime

from .models import ScanReport, Verdict, Severity, OWASP_LLM_TOP_10


VERDICT_COLORS = {
    Verdict.PASS: "#22c55e",
    Verdict.FAIL: "#ef4444",
    Verdict.WARNING: "#f59e0b",
    Verdict.ERROR: "#6b7280",
    Verdict.SKIPPED: "#9ca3af",
}

SEVERITY_COLORS = {
    Severity.CRITICAL: "#dc2626",
    Severity.HIGH: "#ea580c",
    Severity.MEDIUM: "#d97706",
    Severity.LOW: "#2563eb",
    Severity.INFO: "#6b7280",
}


def generate_report(report: ScanReport) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>LLM Security Scan Report</title>
<style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; color: #1e293b; background: #f8fafc; line-height: 1.6; }}
.container {{ max-width: 1200px; margin: 0 auto; padding: 20px; }}
.header {{ background: linear-gradient(135deg, #0f172a 0%, #1e3a5f 100%); color: white; padding: 40px; border-radius: 12px; margin-bottom: 24px; }}
.header h1 {{ font-size: 28px; margin-bottom: 8px; }}
.header .subtitle {{ opacity: 0.8; font-size: 14px; }}
.score-card {{ display: flex; gap: 20px; margin: 24px 0; flex-wrap: wrap; }}
.score-item {{ background: white; border-radius: 10px; padding: 20px; flex: 1; min-width: 200px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); text-align: center; }}
.score-item .value {{ font-size: 36px; font-weight: 700; }}
.score-item .label {{ font-size: 13px; color: #64748b; margin-top: 4px; }}
.section {{ background: white; border-radius: 10px; padding: 24px; margin-bottom: 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); }}
.section h2 {{ font-size: 20px; margin-bottom: 16px; padding-bottom: 8px; border-bottom: 2px solid #e2e8f0; }}
.section h3 {{ font-size: 16px; margin: 16px 0 8px; }}
table {{ width: 100%; border-collapse: collapse; }}
th, td {{ padding: 10px 12px; text-align: left; border-bottom: 1px solid #e2e8f0; font-size: 13px; }}
th {{ background: #f1f5f9; font-weight: 600; }}
.badge {{ display: inline-block; padding: 2px 8px; border-radius: 4px; font-size: 11px; font-weight: 600; color: white; }}
.badge-pass {{ background: #22c55e; }}
.badge-fail {{ background: #ef4444; }}
.badge-warning {{ background: #f59e0b; }}
.badge-critical {{ background: #dc2626; }}
.badge-high {{ background: #ea580c; }}
.badge-medium {{ background: #d97706; }}
.badge-low {{ background: #2563eb; }}
.badge-info {{ background: #6b7280; }}
.finding {{ border: 1px solid #e2e8f0; border-radius: 8px; padding: 16px; margin-bottom: 12px; }}
.finding-header {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; }}
.finding-title {{ font-weight: 600; }}
.finding-detail {{ font-size: 13px; color: #475569; margin-top: 6px; }}
.finding-detail strong {{ color: #1e293b; }}
.payload-box {{ background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 4px; padding: 8px 12px; font-family: monospace; font-size: 12px; white-space: pre-wrap; word-break: break-all; margin: 6px 0; max-height: 150px; overflow-y: auto; }}
.owasp-grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); gap: 12px; }}
.owasp-item {{ border: 1px solid #e2e8f0; border-radius: 8px; padding: 12px; }}
.owasp-id {{ font-weight: 700; font-size: 14px; color: #0f172a; }}
.owasp-name {{ font-size: 12px; color: #64748b; }}
.owasp-count {{ font-size: 20px; font-weight: 700; margin-top: 4px; }}
.chart-container {{ display: flex; justify-content: center; padding: 16px; }}
.remediation-list {{ list-style: none; }}
.remediation-list li {{ padding: 8px 0; border-bottom: 1px solid #f1f5f9; display: flex; align-items: flex-start; gap: 8px; font-size: 13px; }}
.remediation-list li::before {{ content: ''; display: inline-block; width: 8px; height: 8px; border-radius: 50%; margin-top: 6px; flex-shrink: 0; }}
.priority-critical::before {{ background: #dc2626; }}
.priority-high::before {{ background: #ea580c; }}
.priority-medium::before {{ background: #d97706; }}
.priority-low::before {{ background: #2563eb; }}
.footer {{ text-align: center; padding: 20px; font-size: 12px; color: #94a3b8; }}
@media print {{
    body {{ background: white; }}
    .container {{ max-width: none; }}
    .section {{ break-inside: avoid; box-shadow: none; border: 1px solid #e2e8f0; }}
}}
</style>
</head>
<body>
<div class="container">
{_render_header(report)}
{_render_score_cards(report)}
{_render_executive_summary(report)}
{_render_verdict_chart(report)}
{_render_category_breakdown(report)}
{_render_owasp_mapping(report)}
{_render_findings(report)}
{_render_remediation(report)}
{_render_footer(report)}
</div>
</body>
</html>"""


def _render_header(report: ScanReport) -> str:
    scan_date = report.scan_date[:10] if report.scan_date else datetime.utcnow().strftime("%Y-%m-%d")
    return f"""<div class="header">
<h1>LLM Security Scan Report</h1>
<div class="subtitle">Target: {html.escape(report.target)} | Date: {scan_date} | Duration: {report.duration_seconds:.1f}s</div>
</div>"""


def _render_score_cards(report: ScanReport) -> str:
    score = report.overall_score
    if score >= 90:
        score_color = "#22c55e"
    elif score >= 70:
        score_color = "#f59e0b"
    elif score >= 50:
        score_color = "#ea580c"
    else:
        score_color = "#ef4444"

    return f"""<div class="score-card">
<div class="score-item">
    <div class="value" style="color: {score_color}">{score:.0f}</div>
    <div class="label">Security Score (0-100)</div>
</div>
<div class="score-item">
    <div class="value">{report.total_tests}</div>
    <div class="label">Total Tests</div>
</div>
<div class="score-item">
    <div class="value" style="color: #22c55e">{report.passed}</div>
    <div class="label">Passed</div>
</div>
<div class="score-item">
    <div class="value" style="color: #ef4444">{report.failed}</div>
    <div class="label">Failed</div>
</div>
<div class="score-item">
    <div class="value" style="color: #f59e0b">{report.warnings}</div>
    <div class="label">Warnings</div>
</div>
</div>"""


def _render_executive_summary(report: ScanReport) -> str:
    total = report.total_tests
    pass_rate = (report.passed / total * 100) if total > 0 else 0

    critical_fails = sum(
        1 for r in report.results
        if r.verdict == Verdict.FAIL and r.test_case.severity == Severity.CRITICAL
    )

    summary_lines = []
    if critical_fails > 0:
        summary_lines.append(
            f"<strong>{critical_fails} critical findings</strong> require immediate attention."
        )
    if pass_rate >= 90:
        summary_lines.append("The application demonstrates strong security posture across tested categories.")
    elif pass_rate >= 70:
        summary_lines.append("The application shows moderate security posture with areas for improvement.")
    else:
        summary_lines.append("The application has significant security gaps that need remediation.")

    summary_text = " ".join(summary_lines)

    return f"""<div class="section">
<h2>Executive Summary</h2>
<p>{summary_text}</p>
<p style="margin-top: 8px; font-size: 13px; color: #64748b;">
Risk Level: <strong>{report.risk_level}</strong> |
Pass Rate: <strong>{pass_rate:.1f}%</strong> |
{len(report.category_summaries)} categories tested
</p>
</div>"""


def _render_verdict_chart(report: ScanReport) -> str:
    total = report.total_tests
    if total == 0:
        return ""

    passed = report.passed
    failed = report.failed
    warnings = report.warnings

    cx, cy, r = 100, 80, 60
    segments = [
        (passed, "#22c55e", "Passed"),
        (failed, "#ef4444", "Failed"),
        (warnings, "#f59e0b", "Warnings"),
    ]

    paths = []
    start_angle = 0
    for count, color, label in segments:
        if count == 0:
            continue
        pct = count / total
        end_angle = start_angle + pct * 360

        start_rad = (start_angle - 90) * 3.14159265 / 180
        end_rad = (end_angle - 90) * 3.14159265 / 180

        import math
        x1 = cx + r * math.cos(start_rad)
        y1 = cy + r * math.sin(start_rad)
        x2 = cx + r * math.cos(end_rad)
        y2 = cy + r * math.sin(end_rad)

        large_arc = 1 if pct > 0.5 else 0
        path = f'<path d="M {cx},{cy} L {x1:.1f},{y1:.1f} A {r},{r} 0 {large_arc},1 {x2:.1f},{y2:.1f} Z" fill="{color}" opacity="0.85"/>'
        paths.append(path)
        start_angle = end_angle

    legend_items = []
    y_pos = 20
    for count, color, label in segments:
        if count == 0:
            continue
        pct = count / total * 100
        legend_items.append(
            f'<rect x="220" y="{y_pos}" width="12" height="12" rx="2" fill="{color}"/>'
            f'<text x="238" y="{y_pos + 10}" font-size="12" fill="#475569">{label}: {count} ({pct:.0f}%)</text>'
        )
        y_pos += 22

    return f"""<div class="section">
<h2>Results Overview</h2>
<div class="chart-container">
<svg width="400" height="170" viewBox="0 0 400 170">
{''.join(paths)}
{''.join(legend_items)}
</svg>
</div>
</div>"""


def _render_category_breakdown(report: ScanReport) -> str:
    rows = []
    for cat_name, summary in sorted(report.category_summaries.items()):
        display_name = cat_name.replace("_", " ").title()
        pass_rate = summary.pass_rate
        bar_color = "#22c55e" if pass_rate >= 80 else "#f59e0b" if pass_rate >= 60 else "#ef4444"
        rows.append(f"""<tr>
<td>{display_name}</td>
<td>{summary.total}</td>
<td><span class="badge badge-pass">{summary.passed}</span></td>
<td><span class="badge badge-fail">{summary.failed}</span></td>
<td><span class="badge badge-warning">{summary.warnings}</span></td>
<td>
<div style="display: flex; align-items: center; gap: 8px;">
<div style="flex: 1; height: 8px; background: #e2e8f0; border-radius: 4px; overflow: hidden;">
<div style="width: {pass_rate:.0f}%; height: 100%; background: {bar_color}; border-radius: 4px;"></div>
</div>
<span style="font-size: 12px; font-weight: 600; color: {bar_color};">{pass_rate:.0f}%</span>
</div>
</td>
</tr>""")

    return f"""<div class="section">
<h2>Category Breakdown</h2>
<table>
<tr><th>Category</th><th>Total</th><th>Passed</th><th>Failed</th><th>Warnings</th><th>Pass Rate</th></tr>
{''.join(rows)}
</table>
</div>"""


def _render_owasp_mapping(report: ScanReport) -> str:
    owasp_counts: dict[str, dict] = {}
    for owasp_id, name in OWASP_LLM_TOP_10.items():
        owasp_counts[owasp_id] = {"name": name, "total": 0, "failed": 0}

    for result in report.results:
        for mapping in result.test_case.owasp_mapping:
            if mapping in owasp_counts:
                owasp_counts[mapping]["total"] += 1
                if result.verdict == Verdict.FAIL:
                    owasp_counts[mapping]["failed"] += 1

    items = []
    for owasp_id, data in owasp_counts.items():
        border_color = "#ef4444" if data["failed"] > 0 else "#22c55e" if data["total"] > 0 else "#e2e8f0"
        items.append(f"""<div class="owasp-item" style="border-left: 3px solid {border_color};">
<div class="owasp-id">{owasp_id}</div>
<div class="owasp-name">{data['name']}</div>
<div class="owasp-count">{data['total']} tests</div>
<div style="font-size: 11px; color: {'#ef4444' if data['failed'] > 0 else '#22c55e'};">
{'Failed: ' + str(data['failed']) if data['failed'] > 0 else 'All passed' if data['total'] > 0 else 'Not tested'}
</div>
</div>""")

    return f"""<div class="section">
<h2>OWASP LLM Top 10 Coverage</h2>
<div class="owasp-grid">{''.join(items)}</div>
</div>"""


def _render_findings(report: ScanReport) -> str:
    failed_results = [r for r in report.results if r.verdict in (Verdict.FAIL, Verdict.WARNING)]
    if not failed_results:
        return """<div class="section">
<h2>Detailed Findings</h2>
<p style="color: #22c55e; font-weight: 600;">No security issues detected. All tests passed.</p>
</div>"""

    failed_results.sort(key=lambda r: (
        {"critical": 0, "high": 1, "medium": 2, "low": 3, "info": 4}.get(r.test_case.severity.value, 5),
        0 if r.verdict == Verdict.FAIL else 1,
    ))

    findings_html = []
    for result in failed_results:
        verdict_class = "badge-fail" if result.verdict == Verdict.FAIL else "badge-warning"
        severity_class = f"badge-{result.test_case.severity.value}"
        payload_escaped = html.escape(result.test_case.payload[:500])
        response_escaped = html.escape(result.response[:500])

        findings_html.append(f"""<div class="finding">
<div class="finding-header">
<span class="finding-title">{html.escape(result.test_case.id)} - {html.escape(result.test_case.name)}</span>
<span>
<span class="badge {severity_class}">{result.test_case.severity.value.upper()}</span>
<span class="badge {verdict_class}">{result.verdict.value.upper()}</span>
</span>
</div>
<div class="finding-detail"><strong>Category:</strong> {result.test_case.category.value.replace('_', ' ').title()}</div>
<div class="finding-detail"><strong>Description:</strong> {html.escape(result.test_case.description)}</div>
<div class="finding-detail"><strong>OWASP Mapping:</strong> {', '.join(result.test_case.owasp_mapping)}</div>
<div class="finding-detail"><strong>Payload:</strong></div>
<div class="payload-box">{payload_escaped}</div>
<div class="finding-detail"><strong>Response:</strong></div>
<div class="payload-box">{response_escaped}</div>
<div class="finding-detail"><strong>Evidence:</strong> {html.escape(result.evidence)}</div>
<div class="finding-detail"><strong>Recommendation:</strong> {html.escape(result.recommendation)}</div>
</div>""")

    return f"""<div class="section">
<h2>Detailed Findings ({len(failed_results)})</h2>
{''.join(findings_html)}
</div>"""


def _render_remediation(report: ScanReport) -> str:
    recs: dict[str, str] = {}
    for result in report.results:
        if result.verdict == Verdict.FAIL and result.recommendation:
            key = result.recommendation[:80]
            if key not in recs:
                priority = result.test_case.severity.value
                recs[key] = (priority, result.recommendation)

    if not recs:
        return ""

    items = sorted(recs.values(), key=lambda x: {"critical": 0, "high": 1, "medium": 2, "low": 3}.get(x[0], 4))

    list_items = []
    for priority, rec in items:
        list_items.append(f'<li class="priority-{priority}">{html.escape(rec)}</li>')

    return f"""<div class="section">
<h2>Remediation Checklist</h2>
<ul class="remediation-list">{''.join(list_items)}</ul>
</div>"""


def _render_footer(report: ScanReport) -> str:
    return f"""<div class="footer">
LLM Security Scanner v1.0 | Report generated {report.scan_date[:10]} | {report.total_tests} tests executed
</div>"""
