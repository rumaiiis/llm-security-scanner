# Contributing

Contributions welcome. Please follow these guidelines.

## Getting started

```bash
git clone https://github.com/rumaiiis/llm-security-scanner.git
cd llm-security-scanner
pip install -e ".[dev]"
```

## Development workflow

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/my-feature`)
3. Make changes and add tests
4. Run the test suite: `make test`
5. Commit and push
6. Open a pull request

## Adding test cases

New test categories go in `src/llm_scanner/categories/`. Each category module must:
- Export a `get_<category>_tests()` function returning `list[TestCase]`
- Register in `categories/__init__.py`
- Include OWASP LLM Top 10 mappings

## Code standards

- Python 3.9+ compatible
- Type hints on function signatures
- Tests for all new functionality
- No real API keys or endpoints in code or tests

## Reporting security issues

See [SECURITY.md](SECURITY.md).
