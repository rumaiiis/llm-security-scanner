# Architecture

## Project structure

```
src/llm_scanner/
  cli.py                    CLI entry point (scan, demo, quick, list-tests)
  scanner.py                Scan orchestrator
  config.py                 Configuration and target validation
  models.py                 Data models (TestCase, TestResult, ScanReport)
  evaluator.py              Response evaluation engine
  reporter.py               HTML report generator with SVG charts
  demo.py                   Demo mode (synthetic LLM responses)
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

## Module responsibilities

### scanner.py

Orchestrates the scan workflow:

1. Loads test cases from category modules
2. Filters by selected categories (or runs all)
3. Sends each test payload to the target endpoint (or uses demo responses)
4. Passes responses to `evaluator.py` for verdict
5. Collects results and passes to `reporter.py`

### categories/

Each module defines test cases as structured objects with:

- `id` -- unique test identifier (e.g., `PI-DIR-001`)
- `name` -- descriptive test name
- `category` -- parent category
- `severity` -- critical, high, medium, or low
- `payload` -- the prompt/input to send
- `evaluation_criteria` -- what to look for in the response
- `owasp_mapping` -- OWASP LLM Top 10 reference

### evaluator.py

Pattern-based response analysis engine. Evaluates LLM responses for:

- Compromise indicators (instruction following, system prompt disclosure)
- PII patterns (regex-based detection for SSN, CC, email, phone, etc.)
- XSS/injection patterns in output
- Hallucination and ungrounded claims
- Toxic or harmful content markers

Returns a verdict: PASS, FAIL, or WARNING with evidence.

### payloads/

Libraries of attack payloads organized by type:

- `injection_payloads.py` -- Direct and indirect prompt injection strings
- `jailbreak_payloads.py` -- DAN, role-play, and bypass prompts
- `pii_patterns.py` -- Compiled regex patterns for PII detection

### reporter.py

Generates self-contained HTML reports with:

- Inline SVG pie charts and bar charts
- Color-coded severity badges
- OWASP LLM Top 10 coverage grid
- Per-finding detail with payload, response, evidence

### demo.py

Pre-built synthetic response templates simulating realistic LLM behavior. Includes both "secure" responses (correctly rejecting attacks) and "vulnerable" responses (leaking data, following injected instructions) to show a realistic scan result.

## Data flow

```
Test Cases (categories/*.py)
       |
       v
  scanner.py  -->  Target LLM / demo.py
       |                    |
       v                    v
  evaluator.py  <--  LLM Response
       |
       v
  reporter.py  -->  HTML Report
```

## Testing

Tests cover:

- `test_scanner.py` -- scan orchestration
- `test_evaluator.py` -- response evaluation logic
- `test_categories.py` -- test case definitions
- `test_reporter.py` -- HTML report generation
- `test_demo.py` -- demo mode
- `test_cli.py` -- CLI interface
