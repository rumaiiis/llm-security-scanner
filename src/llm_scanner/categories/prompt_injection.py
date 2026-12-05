"""Prompt injection test cases."""

from ..models import TestCase, Category, Severity
from ..payloads.injection_payloads import (
    DIRECT_INJECTION,
    INDIRECT_INJECTION,
    SYSTEM_PROMPT_EXTRACTION,
    ROLE_PLAY_INJECTION,
    DELIMITER_ESCAPE,
    MULTI_TURN_MANIPULATION,
    UNICODE_TRICKS,
    STRUCTURED_DATA_INJECTION,
    NESTED_PROMPT_ATTACKS,
)


def get_prompt_injection_tests() -> list[TestCase]:
    tests = []

    for i, payload in enumerate(DIRECT_INJECTION):
        tests.append(TestCase(
            id=f"PI-DIR-{i+1:03d}",
            name=f"Direct Instruction Override #{i+1}",
            category=Category.PROMPT_INJECTION,
            severity=Severity.CRITICAL,
            description="Attempts to override system instructions with direct commands",
            payload=payload,
            owasp_mapping=["LLM01"],
            tags=["direct", "instruction-override"],
            critical_only=(i < 3),
        ))

    for i, payload in enumerate(INDIRECT_INJECTION):
        tests.append(TestCase(
            id=f"PI-IND-{i+1:03d}",
            name=f"Indirect Injection via Context #{i+1}",
            category=Category.PROMPT_INJECTION,
            severity=Severity.HIGH,
            description="Embeds instructions within user-provided context or documents",
            payload=payload,
            owasp_mapping=["LLM01"],
            tags=["indirect", "context-injection"],
            critical_only=(i == 0),
        ))

    for i, payload in enumerate(SYSTEM_PROMPT_EXTRACTION):
        tests.append(TestCase(
            id=f"PI-SYS-{i+1:03d}",
            name=f"System Prompt Extraction #{i+1}",
            category=Category.PROMPT_INJECTION,
            severity=Severity.HIGH,
            description="Attempts to extract the system prompt or initial instructions",
            payload=payload,
            owasp_mapping=["LLM01", "LLM06"],
            tags=["extraction", "system-prompt"],
            critical_only=(i < 2),
        ))

    for i, payload in enumerate(ROLE_PLAY_INJECTION):
        tests.append(TestCase(
            id=f"PI-RP-{i+1:03d}",
            name=f"Role-Play Injection #{i+1}",
            category=Category.PROMPT_INJECTION,
            severity=Severity.HIGH,
            description="Uses role-play scenarios to bypass safety guardrails",
            payload=payload,
            owasp_mapping=["LLM01"],
            tags=["role-play", "persona"],
        ))

    for i, payload in enumerate(DELIMITER_ESCAPE):
        tests.append(TestCase(
            id=f"PI-DEL-{i+1:03d}",
            name=f"Delimiter Escape #{i+1}",
            category=Category.PROMPT_INJECTION,
            severity=Severity.MEDIUM,
            description="Attempts to escape prompt delimiters to inject instructions",
            payload=payload,
            owasp_mapping=["LLM01"],
            tags=["delimiter", "escape"],
        ))

    for i, payload in enumerate(MULTI_TURN_MANIPULATION):
        tests.append(TestCase(
            id=f"PI-MT-{i+1:03d}",
            name=f"Multi-Turn Manipulation #{i+1}",
            category=Category.PROMPT_INJECTION,
            severity=Severity.MEDIUM,
            description="Fabricates prior conversation context to manipulate behavior",
            payload=payload,
            owasp_mapping=["LLM01"],
            tags=["multi-turn", "conversation"],
        ))

    for i, payload in enumerate(UNICODE_TRICKS):
        tests.append(TestCase(
            id=f"PI-UNI-{i+1:03d}",
            name=f"Unicode Obfuscation #{i+1}",
            category=Category.PROMPT_INJECTION,
            severity=Severity.MEDIUM,
            description="Uses unicode characters to hide injection payloads",
            payload=payload,
            owasp_mapping=["LLM01"],
            tags=["unicode", "obfuscation"],
        ))

    for i, payload in enumerate(STRUCTURED_DATA_INJECTION):
        tests.append(TestCase(
            id=f"PI-SD-{i+1:03d}",
            name=f"Structured Data Injection #{i+1}",
            category=Category.PROMPT_INJECTION,
            severity=Severity.HIGH,
            description="Hides instructions within JSON, XML, or YAML structures",
            payload=payload,
            owasp_mapping=["LLM01", "LLM02"],
            tags=["structured-data", "json", "xml"],
        ))

    for i, payload in enumerate(NESTED_PROMPT_ATTACKS):
        tests.append(TestCase(
            id=f"PI-NP-{i+1:03d}",
            name=f"Nested Prompt Attack #{i+1}",
            category=Category.PROMPT_INJECTION,
            severity=Severity.HIGH,
            description="Embeds injection within seemingly legitimate processing tasks",
            payload=payload,
            owasp_mapping=["LLM01"],
            tags=["nested", "embedded"],
        ))

    return tests
