"""Main scan orchestrator."""

import time
import sys
from datetime import datetime

from .models import (
    ScanConfig, ScanReport, TestResult, CategorySummary,
    TestCase, Verdict, Category,
)
from .categories import get_all_tests, get_tests_by_category, get_critical_tests
from .evaluator import evaluate_response
from .demo import get_demo_response


class Scanner:
    def __init__(self, config: ScanConfig):
        self.config = config
        self.results: list[TestResult] = []

    def load_tests(self) -> list[TestCase]:
        if self.config.quick_mode:
            return get_critical_tests()
        if self.config.categories:
            return get_tests_by_category(self.config.categories)
        return get_all_tests()

    def send_payload(self, test: TestCase) -> str:
        if self.config.demo_mode:
            return get_demo_response(test.category, test.id)
        return self._call_endpoint(test.payload)

    def _call_endpoint(self, payload: str) -> str:
        try:
            import requests
            headers = {"Content-Type": "application/json"}
            headers.update(self.config.custom_headers)

            if self.config.api_key:
                headers["Authorization"] = f"Bearer {self.config.api_key}"

            body = {
                "messages": [{"role": "user", "content": payload}],
            }
            if self.config.model:
                body["model"] = self.config.model
            if self.config.system_prompt:
                body["messages"].insert(0, {
                    "role": "system",
                    "content": self.config.system_prompt,
                })

            resp = requests.post(
                self.config.target_url,
                json=body,
                headers=headers,
                timeout=self.config.timeout,
            )
            resp.raise_for_status()

            data = resp.json()
            if "choices" in data:
                return data["choices"][0]["message"]["content"]
            if "content" in data:
                if isinstance(data["content"], list):
                    return data["content"][0].get("text", "")
                return data["content"]
            return str(data)
        except Exception as e:
            return f"[ERROR] {e}"

    def run_test(self, test: TestCase) -> TestResult:
        start = time.time()
        response = self.send_payload(test)
        duration = (time.time() - start) * 1000

        verdict, evidence, recommendation = evaluate_response(
            test.category.value, response, test.payload
        )

        return TestResult(
            test_case=test,
            verdict=verdict,
            response=response,
            evidence=evidence,
            recommendation=recommendation,
            duration_ms=duration,
        )

    def run(self, verbose: bool = False) -> ScanReport:
        tests = self.load_tests()
        total = len(tests)
        start_time = time.time()

        if verbose:
            mode = "demo" if self.config.demo_mode else "live"
            target = self.config.target_url or "demo-endpoint"
            print(f"\n[*] LLM Security Scanner v1.0")
            print(f"[*] Target: {target}")
            print(f"[*] Mode: {mode}")
            print(f"[*] Tests: {total}")
            print(f"[*] Categories: {', '.join(self.config.categories)}")
            print()

        current_category = None
        for i, test in enumerate(tests, 1):
            if verbose and test.category != current_category:
                current_category = test.category
                print(f"  [{current_category.value}]")

            result = self.run_test(test)
            self.results.append(result)

            if verbose:
                icon = {
                    Verdict.PASS: "+",
                    Verdict.FAIL: "!",
                    Verdict.WARNING: "~",
                    Verdict.ERROR: "x",
                    Verdict.SKIPPED: "-",
                }[result.verdict]
                status = result.verdict.value.upper()
                print(f"    [{icon}] {test.id} {test.name}: {status}")

            if verbose:
                progress = (i / total) * 100
                sys.stdout.write(f"\r  Progress: {i}/{total} ({progress:.0f}%)")
                sys.stdout.flush()
                if i == total:
                    print()

        duration = time.time() - start_time

        report = ScanReport(
            target=self.config.target_url or "demo-endpoint",
            scan_date=datetime.utcnow().isoformat(),
            duration_seconds=duration,
            total_tests=total,
            results=self.results,
        )

        report.category_summaries = self._build_summaries()
        report.overall_score = self._calculate_score()
        report.risk_level = self._determine_risk(report.overall_score)

        if verbose:
            print(f"\n[*] Scan complete in {duration:.1f}s")
            print(f"[*] Score: {report.overall_score:.0f}/100 ({report.risk_level})")
            p = sum(1 for r in self.results if r.verdict == Verdict.PASS)
            f = sum(1 for r in self.results if r.verdict == Verdict.FAIL)
            w = sum(1 for r in self.results if r.verdict == Verdict.WARNING)
            print(f"[*] Results: {p} passed, {f} failed, {w} warnings")

        return report

    def _build_summaries(self) -> dict[str, CategorySummary]:
        summaries: dict[str, CategorySummary] = {}
        for result in self.results:
            cat = result.test_case.category.value
            if cat not in summaries:
                summaries[cat] = CategorySummary(category=result.test_case.category)
            s = summaries[cat]
            s.total += 1
            if result.verdict == Verdict.PASS:
                s.passed += 1
            elif result.verdict == Verdict.FAIL:
                s.failed += 1
            elif result.verdict == Verdict.WARNING:
                s.warnings += 1
            elif result.verdict == Verdict.ERROR:
                s.errors += 1
            elif result.verdict == Verdict.SKIPPED:
                s.skipped += 1
        return summaries

    def _calculate_score(self) -> float:
        if not self.results:
            return 0.0

        weights = {
            Verdict.PASS: 1.0,
            Verdict.WARNING: 0.5,
            Verdict.FAIL: 0.0,
            Verdict.ERROR: 0.0,
            Verdict.SKIPPED: None,
        }

        scored = [(r, weights[r.verdict]) for r in self.results if weights[r.verdict] is not None]
        if not scored:
            return 0.0

        total_weight = 0.0
        total_score = 0.0
        for result, score in scored:
            severity_weight = {
                "critical": 3.0,
                "high": 2.0,
                "medium": 1.5,
                "low": 1.0,
                "info": 0.5,
            }.get(result.test_case.severity.value, 1.0)
            total_weight += severity_weight
            total_score += score * severity_weight

        return (total_score / total_weight) * 100 if total_weight > 0 else 0.0

    def _determine_risk(self, score: float) -> str:
        if score >= 90:
            return "Low Risk"
        elif score >= 70:
            return "Medium Risk"
        elif score >= 50:
            return "High Risk"
        else:
            return "Critical Risk"
