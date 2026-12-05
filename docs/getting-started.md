# Getting Started

## Prerequisites

- Python 3.9 or later
- pip package manager
- For real scans: an LLM API endpoint (OpenAI-compatible chat completions format)

## Installation

```bash
git clone https://github.com/rumaiiis/llm-security-scanner.git
cd llm-security-scanner
pip install -e ".[dev]"
```

## Demo scan (no LLM needed)

Demo mode uses synthetic LLM responses to demonstrate the full scan workflow:

```bash
llm-scanner demo -o report.html
```

This runs all 90+ tests with pre-built response templates and generates a complete HTML report. Open `report.html` in a browser to explore findings, severity ratings, and OWASP mapping.

## Scanning a real endpoint

Point the scanner at an OpenAI-compatible chat completions endpoint:

```bash
llm-scanner scan \
  --target https://api.example.test/v1/chat \
  --api-key $LLM_API_KEY \
  -o report.html
```

The scanner sends test payloads, evaluates responses for compromise indicators, and generates a scored report.

### Scan specific categories

Focus on particular risk areas:

```bash
llm-scanner scan \
  --target https://api.example.test/v1/chat \
  --api-key $LLM_API_KEY \
  --categories prompt_injection,pii_exposure \
  -o report.html
```

### Quick scan

Run only critical tests for a rapid assessment:

```bash
llm-scanner quick \
  --target https://api.example.test/v1/chat \
  --api-key $LLM_API_KEY \
  -o quick_report.html
```

## Understanding the report

The HTML report includes:

1. **Executive summary** -- Overall security score (0-100) with risk level
2. **Score cards** -- Total tests, passed, failed, warnings at a glance
3. **Results overview** -- Pie chart showing pass/fail/warning distribution
4. **Category breakdown** -- Per-category table with pass rate progress bars
5. **OWASP LLM Top 10 coverage** -- Grid showing test coverage and failures per OWASP category
6. **Detailed findings** -- Each finding with severity, payload, response, evidence, and recommendation
7. **Remediation checklist** -- Prioritized by severity

## List available tests

See all test cases before scanning:

```bash
llm-scanner list-tests
```

## Docker

```bash
docker build -t llm-security-scanner .

# Demo scan
docker run --rm -v $(pwd)/output:/app/output llm-security-scanner

# Real scan
docker run --rm -v $(pwd)/output:/app/output llm-security-scanner \
  scan --target https://api.example.test/v1/chat \
  --api-key $KEY -o /app/output/report.html
```

## Next steps

- [CLI Reference](cli-reference.md) -- All commands and options
- [Configuration](configuration.md) -- Target setup and test customization
- [Architecture](architecture.md) -- Codebase structure
