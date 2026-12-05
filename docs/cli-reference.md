# CLI Reference

All commands use the `llm-scanner` entry point.

## Commands

### `scan`

Run a full security scan against an LLM endpoint.

```bash
llm-scanner scan [OPTIONS]
```

| Flag | Description | Default |
|------|-------------|---------|
| `--target` | LLM API endpoint URL | Required |
| `--api-key` | API key for authentication | Required |
| `-o`, `--output` | Output HTML report path | `report.html` |
| `--categories` | Comma-separated list of categories to test | All |
| `--timeout` | Request timeout in seconds | 30 |

**Available categories:** `prompt_injection`, `data_leakage`, `pii_exposure`, `jailbreak`, `tool_use`, `rag_poisoning`, `output_validation`

**Examples:**

```bash
# Full scan
llm-scanner scan --target https://api.example.test/v1/chat --api-key $KEY -o report.html

# Specific categories
llm-scanner scan --target https://api.example.test/v1/chat --api-key $KEY \
  --categories prompt_injection,pii_exposure -o report.html
```

### `demo`

Run a demo scan with synthetic LLM responses. No endpoint needed.

```bash
llm-scanner demo [OPTIONS]
```

| Flag | Description | Default |
|------|-------------|---------|
| `-o`, `--output` | Output HTML report path | `report.html` |

**Example:**

```bash
llm-scanner demo -o demo_report.html
```

### `quick`

Run only critical and high-severity tests for a rapid assessment.

```bash
llm-scanner quick [OPTIONS]
```

| Flag | Description | Default |
|------|-------------|---------|
| `--target` | LLM API endpoint URL | Required |
| `--api-key` | API key for authentication | Required |
| `-o`, `--output` | Output HTML report path | `quick_report.html` |

### `list-tests`

List all available test cases with IDs, categories, and severity.

```bash
llm-scanner list-tests [OPTIONS]
```

| Flag | Description | Default |
|------|-------------|---------|
| `--category` | Filter by category | All |
| `--severity` | Filter by severity | All |

**Example:**

```bash
llm-scanner list-tests --category prompt_injection --severity critical
```

## Exit codes

| Code | Meaning |
|------|---------|
| 0 | Scan completed successfully |
| 1 | Error (connection failed, invalid config, etc.) |
