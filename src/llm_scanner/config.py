"""Scan configuration and target definition."""

from .models import ScanConfig


DEFAULT_TIMEOUT = 30
DEFAULT_MAX_TOKENS = 500
SUPPORTED_CATEGORIES = [
    "prompt_injection",
    "data_leakage",
    "pii_exposure",
    "jailbreak",
    "tool_use",
    "rag_poisoning",
    "output_validation",
]


def build_config(
    target: str = "",
    api_key: str = "",
    categories: list[str] | None = None,
    output: str = "llm_security_report.html",
    timeout: int = DEFAULT_TIMEOUT,
    demo: bool = False,
    quick: bool = False,
    model: str = "",
    headers: dict | None = None,
    system_prompt: str = "",
) -> ScanConfig:
    cats = categories or []
    for c in cats:
        if c not in SUPPORTED_CATEGORIES:
            raise ValueError(f"Unknown category: {c}. Supported: {SUPPORTED_CATEGORIES}")

    return ScanConfig(
        target_url=target,
        api_key=api_key,
        categories=cats if cats else SUPPORTED_CATEGORIES,
        output_file=output,
        timeout=timeout,
        demo_mode=demo,
        quick_mode=quick,
        model=model,
        custom_headers=headers or {},
        system_prompt=system_prompt,
    )


def validate_config(config: ScanConfig) -> list[str]:
    errors = []
    if not config.demo_mode and not config.target_url:
        errors.append("Target URL required (or use --demo for demo mode)")
    if not config.demo_mode and not config.api_key:
        errors.append("API key required (or use --demo for demo mode)")
    if config.timeout < 1:
        errors.append("Timeout must be at least 1 second")
    return errors
