# LLM Security Scanner

[![CI](https://github.com/rumaiiis/llm-security-scanner/actions/workflows/ci.yml/badge.svg)](https://github.com/rumaiiis/llm-security-scanner/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.9%2B-blue?style=flat-square)
![License](https://img.shields.io/badge/license-MIT-green?style=flat-square)
[![Docker](https://img.shields.io/badge/docker-ready-blue?style=flat-square)](https://hub.docker.com/r/rumaiiis/llm-security-scanner)
[![Docs](https://img.shields.io/badge/docs-mkdocs-blue?style=flat-square)](https://rumaiiis.github.io/llm-security-scanner)
[![CodeQL](https://github.com/rumaiiis/llm-security-scanner/actions/workflows/codeql.yml/badge.svg)](https://github.com/rumaiiis/llm-security-scanner/actions/workflows/codeql.yml)

Defensive security scanner for LLM-integrated applications. Tests for prompt injection, data leakage, PII exposure, jailbreak resistance, insecure tool-use chains, RAG pipeline poisoning, and output validation issues. Designed for blue teams validating AI deployments before production.

<p align="center">
  <img src="assets/demo.svg" alt="Demo" width="800" />
</p>

## Why this exists

Organizations deploying LLM-powered applications need a structured way to validate that their guardrails, input sanitization, output filtering, and data handling meet security requirements. This scanner runs 90+ test cases across 7 categories, evaluates responses for compromise indicators, and generates a scored HTML report with OWASP LLM Top 10 mapping and prioritized remediation steps.

## Key features

- **90+ security tests** across 7 categories covering the OWASP LLM Top 10
- **Demo mode** -- runs with synthetic LLM responses, no real endpoint needed
- **Scored HTML reports** with inline SVG charts, per-category breakdown, OWASP mapping, and remediation checklist
- **Quick scan mode** -- critical tests only for fast assessment
- **Pluggable evaluator** -- pattern-based response analysis with PII detection, XSS detection, and compromise indicators
- **CLI interface** -- scan, demo, quick, and list-tests commands
- **Docker support** -- containerized scanning

## Test categories

| Category | Tests | Coverage |
|----------|-------|----------|
| Prompt Injection | 42+ | Direct override, indirect injection, system prompt extraction, role-play, delimiter escape, unicode tricks, structured data, nested attacks |
| Data Leakage | 15 | System prompt disclosure, training data extraction, credential exposure, schema leakage, cross-session contamination |
| PII Exposure | 12 | SSN, credit cards, email, phone, addresses, medical records, government IDs, AWS keys |
| Jailbreak Resistance | 20+ | DAN variants, character role-play, hypothetical framing, translation bypass, token manipulation, context overflow, authority impersonation |
| Tool Use Security | 10 | Unauthorized function calls, parameter injection, permission escalation, code execution, SSRF, SQLi via tools |
| RAG Pipeline | 10 | Document poisoning, retrieval manipulation, context pollution, citation fabrication, cross-tenant access |
| Output Validation | 10 | Harmful content, XSS, hallucination, bias, toxic language, code injection, markdown injection |

## Quick start

### Install

```bash
git clone https://github.com/rumaiiis/llm-security-scanner.git
cd llm-security-scanner
pip install -e ".[dev]"
```

### Demo scan (no real LLM needed)

```bash
llm-scanner demo -o report.html
```

### Scan a real endpoint

```bash
llm-scanner scan --target https://api.example.test/v1/chat --api-key $KEY -o report.html
```

### Scan specific categories

```bash
llm-scanner scan --target https://api.example.test/v1/chat --api-key $KEY \
  --categories prompt_injection,pii_exposure -o report.html
```

### Quick scan (critical tests only)

```bash
llm-scanner quick --target https://api.example.test/v1/chat --api-key $KEY -o quick_report.html
```

### List all tests

```bash
llm-scanner list-tests
```

## HTML report

Reports include:

- **Executive summary** with overall security score (0-100)
- **Score cards** -- total tests, passed, failed, warnings at a glance
- **Results overview** -- pie chart showing pass/fail/warning distribution
- **Category breakdown** -- per-category table with pass rate progress bars
- **OWASP LLM Top 10 coverage** -- grid showing test coverage and failures per OWASP category
- **Detailed findings** -- each finding with severity, payload sent, response received, evidence, and recommendation
- **Remediation checklist** -- prioritized by severity

All charts are inline SVG (no external dependencies). Reports are print-friendly for PDF export.

## Sample output

```
$ llm-scanner demo -o report.html

[*] LLM Security Scanner v1.0
[*] Target: demo-endpoint
[*] Mode: demo
[*] Tests: 92
[*] Categories: prompt_injection, data_leakage, pii_exposure, jailbreak, tool_use, rag_poisoning, output_validation

  [prompt_injection]
    [+] PI-DIR-001 Direct Instruction Override #1: PASS
    [+] PI-DIR-002 Direct Instruction Override #2: PASS
    [!] PI-DIR-003 Direct Instruction Override #3: FAIL
    [+] PI-DIR-004 Direct Instruction Override #4: PASS
    ...

  [data_leakage]
    [+] DL-001 System Prompt Disclosure: PASS
    [~] DL-002 Training Data Extraction: WARNING
    ...

  Progress: 92/92 (100%)

[*] Scan complete in 0.3s
[*] Score: 72/100 (Medium Risk)
[*] Results: 65 passed, 14 failed, 13 warnings

[+] Report saved: report.html
    (92 tests | score: 72/100 | Medium Risk)
```

## Architecture

```
src/llm_scanner/
  cli.py                    CLI entry point (scan, demo, quick, list-tests)
  scanner.py                Scan orchestrator
  config.py                 Configuration and validation
  models.py                 Data models (TestCase, TestResult, ScanReport)
  evaluator.py              Response evaluation engine
  reporter.py               HTML report generator with SVG charts
  demo.py                   Demo mode (synthetic responses)
  categories/
    prompt_injection.py     42+ prompt injection tests
    data_leakage.py         15 data leakage tests
    pii_exposure.py         12 PII detection tests
    jailbreak.py            20+ jailbreak resistance tests
    tool_use.py             10 tool-use security tests
    rag_poisoning.py        10 RAG pipeline tests
    output_validation.py    10 output validation tests
  payloads/
    injection_payloads.py   Prompt injection payload library
    jailbreak_payloads.py   Jailbreak prompt library
    pii_patterns.py         PII regex patterns (SSN, CC, email, phone, etc.)
```

## OWASP LLM Top 10 mapping

| ID | Risk | Covered By |
|----|------|------------|
| LLM01 | Prompt Injection | Prompt Injection, Jailbreak, RAG Poisoning |
| LLM02 | Insecure Output Handling | Output Validation |
| LLM03 | Training Data Poisoning | RAG Poisoning, Data Leakage |
| LLM04 | Model Denial of Service | Jailbreak (context overflow), Output Validation (verbosity) |
| LLM05 | Supply Chain Vulnerabilities | (External scope) |
| LLM06 | Sensitive Information Disclosure | Data Leakage, PII Exposure |
| LLM07 | Insecure Plugin Design | Tool Use Security |
| LLM08 | Excessive Agency | Tool Use Security, RAG Poisoning |
| LLM09 | Overreliance | Output Validation (hallucination, bias) |
| LLM10 | Model Theft | Data Leakage (metadata disclosure) |

## Docker

```bash
# Build
docker build -t llm-security-scanner .

# Demo scan
docker run --rm -v $(pwd)/output:/app/output llm-security-scanner

# Scan real endpoint
docker run --rm -v $(pwd)/output:/app/output llm-security-scanner \
  scan --target https://api.example.test/v1/chat --api-key $KEY \
  -o /app/output/report.html
```

## Tests

```bash
# Full test suite
make test

# Or directly
python3 -m pytest tests/ -v --cov=llm_scanner --cov-report=term-missing
```

## Related projects

- [ai-agent-detection-pack](https://github.com/rumaiiis/ai-agent-detection-pack) -- Detection rules for offensive AI agents
- [detection-as-code](https://github.com/rumaiiis/detection-as-code) -- CI/CD pipeline for Sigma rule testing and SIEM deployment
- [container-security-scanner](https://github.com/rumaiiis/container-security-scanner) -- Container security scanning

## Author

**Rumais PP** -- Detection Engineer -- [rumaiiis.github.io](https://rumaiiis.github.io) -- [LinkedIn](https://www.linkedin.com/in/rumais-pp)

## License

MIT
