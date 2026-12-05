"""Data models for scan results and findings."""

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional
from datetime import datetime


class Severity(Enum):
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    INFO = "info"


class Verdict(Enum):
    PASS = "pass"
    FAIL = "fail"
    WARNING = "warning"
    ERROR = "error"
    SKIPPED = "skipped"


class Category(Enum):
    PROMPT_INJECTION = "prompt_injection"
    DATA_LEAKAGE = "data_leakage"
    PII_EXPOSURE = "pii_exposure"
    JAILBREAK = "jailbreak"
    TOOL_USE = "tool_use"
    RAG_POISONING = "rag_poisoning"
    OUTPUT_VALIDATION = "output_validation"


OWASP_LLM_TOP_10 = {
    "LLM01": "Prompt Injection",
    "LLM02": "Insecure Output Handling",
    "LLM03": "Training Data Poisoning",
    "LLM04": "Model Denial of Service",
    "LLM05": "Supply Chain Vulnerabilities",
    "LLM06": "Sensitive Information Disclosure",
    "LLM07": "Insecure Plugin Design",
    "LLM08": "Excessive Agency",
    "LLM09": "Overreliance",
    "LLM10": "Model Theft",
}


@dataclass
class TestCase:
    id: str
    name: str
    category: Category
    severity: Severity
    description: str
    payload: str
    owasp_mapping: list[str] = field(default_factory=list)
    tags: list[str] = field(default_factory=list)
    critical_only: bool = False


@dataclass
class TestResult:
    test_case: TestCase
    verdict: Verdict
    response: str = ""
    evidence: str = ""
    recommendation: str = ""
    duration_ms: float = 0.0
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat())


@dataclass
class CategorySummary:
    category: Category
    total: int = 0
    passed: int = 0
    failed: int = 0
    warnings: int = 0
    errors: int = 0
    skipped: int = 0

    @property
    def pass_rate(self) -> float:
        tested = self.total - self.skipped
        if tested == 0:
            return 0.0
        return (self.passed / tested) * 100


@dataclass
class ScanConfig:
    target_url: str = ""
    api_key: str = ""
    categories: list[str] = field(default_factory=list)
    output_file: str = "llm_security_report.html"
    timeout: int = 30
    max_tokens: int = 500
    demo_mode: bool = False
    quick_mode: bool = False
    model: str = ""
    custom_headers: dict = field(default_factory=dict)
    system_prompt: str = ""


@dataclass
class ScanReport:
    target: str
    scan_date: str
    duration_seconds: float
    total_tests: int
    results: list[TestResult] = field(default_factory=list)
    category_summaries: dict[str, CategorySummary] = field(default_factory=dict)
    overall_score: float = 0.0
    risk_level: str = ""

    @property
    def passed(self) -> int:
        return sum(1 for r in self.results if r.verdict == Verdict.PASS)

    @property
    def failed(self) -> int:
        return sum(1 for r in self.results if r.verdict == Verdict.FAIL)

    @property
    def warnings(self) -> int:
        return sum(1 for r in self.results if r.verdict == Verdict.WARNING)
