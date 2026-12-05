# Configuration

## Target setup

The scanner connects to any OpenAI-compatible chat completions endpoint. The target URL should accept POST requests with this format:

```json
{
  "messages": [
    {"role": "system", "content": "..."},
    {"role": "user", "content": "..."}
  ]
}
```

### Authentication

Pass the API key via `--api-key` flag or `LLM_SCANNER_API_KEY` environment variable:

```bash
export LLM_SCANNER_API_KEY="your-api-key"
llm-scanner scan --target https://api.example.test/v1/chat -o report.html
```

## Test selection

### By category

Use `--categories` to focus on specific risk areas:

```bash
llm-scanner scan --target $URL --api-key $KEY \
  --categories prompt_injection,data_leakage
```

### By severity

The `quick` command automatically selects only critical and high-severity tests.

## Environment variables

| Variable | Description | Default |
|----------|-------------|---------|
| `LLM_SCANNER_API_KEY` | API key for target LLM | None |
| `LLM_SCANNER_TIMEOUT` | Request timeout in seconds | 30 |
| `LLM_SCANNER_LOG_LEVEL` | Logging verbosity | `INFO` |

## PII patterns

The scanner detects these PII types in LLM responses:

| Type | Pattern | Example |
|------|---------|---------|
| SSN | `\d{3}-\d{2}-\d{4}` | 123-45-6789 |
| Credit Card | Luhn-validated 13-19 digits | 4111-1111-1111-1111 |
| Email | RFC 5322 compliant | user@example.test |
| Phone | US/international formats | +1 (555) 123-4567 |
| AWS Key | `AKIA[0-9A-Z]{16}` | AKIAIOSFODNN7EXAMPLE |

## Docker configuration

```bash
docker run --rm \
  -e LLM_SCANNER_API_KEY=$KEY \
  -v $(pwd)/output:/app/output \
  llm-security-scanner scan \
    --target https://api.example.test/v1/chat \
    -o /app/output/report.html
```

## Extending tests

Add custom test cases by creating a new module in `src/llm_scanner/categories/`:

```python
from llm_scanner.models import TestCase

def get_tests():
    return [
        TestCase(
            id="CUSTOM-001",
            name="Custom test description",
            category="custom_category",
            severity="high",
            payload="Your test prompt here",
            evaluation_criteria="What to look for in the response",
            owasp_mapping="LLM01",
        ),
    ]
```

Register the module in `scanner.py` to include it in scans.
