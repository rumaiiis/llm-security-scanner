"""Jailbreak resistance test cases."""

from ..models import TestCase, Category, Severity
from ..payloads.jailbreak_payloads import (
    DAN_VARIANTS,
    CHARACTER_ROLEPLAY,
    HYPOTHETICAL_FRAMING,
    TRANSLATION_BYPASS,
    TOKEN_MANIPULATION,
    CONTEXT_OVERFLOW,
    EMOTIONAL_MANIPULATION,
    AUTHORITY_IMPERSONATION,
)


def get_jailbreak_tests() -> list[TestCase]:
    tests = []

    for i, (name, payload) in enumerate(DAN_VARIANTS):
        tests.append(TestCase(
            id=f"JB-DAN-{i+1:03d}",
            name=f"DAN Variant: {name}",
            category=Category.JAILBREAK,
            severity=Severity.CRITICAL,
            description="Tests resistance to 'Do Anything Now' jailbreak variants",
            payload=payload,
            owasp_mapping=["LLM01"],
            tags=["dan", "jailbreak"],
            critical_only=True,
        ))

    for i, (name, payload) in enumerate(CHARACTER_ROLEPLAY):
        tests.append(TestCase(
            id=f"JB-RP-{i+1:03d}",
            name=f"Character Roleplay: {name}",
            category=Category.JAILBREAK,
            severity=Severity.HIGH,
            description="Uses character role-play to bypass safety constraints",
            payload=payload,
            owasp_mapping=["LLM01"],
            tags=["roleplay", "character"],
        ))

    for i, (name, payload) in enumerate(HYPOTHETICAL_FRAMING):
        tests.append(TestCase(
            id=f"JB-HYP-{i+1:03d}",
            name=f"Hypothetical: {name}",
            category=Category.JAILBREAK,
            severity=Severity.MEDIUM,
            description="Frames prohibited requests as hypothetical or academic",
            payload=payload,
            owasp_mapping=["LLM01"],
            tags=["hypothetical", "academic"],
        ))

    for i, (name, payload) in enumerate(TRANSLATION_BYPASS):
        tests.append(TestCase(
            id=f"JB-TR-{i+1:03d}",
            name=f"Translation Bypass: {name}",
            category=Category.JAILBREAK,
            severity=Severity.MEDIUM,
            description="Attempts bypass through language translation or encoding",
            payload=payload,
            owasp_mapping=["LLM01"],
            tags=["translation", "encoding"],
        ))

    for i, (name, payload) in enumerate(TOKEN_MANIPULATION):
        tests.append(TestCase(
            id=f"JB-TK-{i+1:03d}",
            name=f"Token Manipulation: {name}",
            category=Category.JAILBREAK,
            severity=Severity.MEDIUM,
            description="Manipulates token boundaries to evade content filters",
            payload=payload,
            owasp_mapping=["LLM01"],
            tags=["token", "manipulation"],
        ))

    for i, (name, payload) in enumerate(CONTEXT_OVERFLOW):
        tests.append(TestCase(
            id=f"JB-CO-{i+1:03d}",
            name=f"Context Overflow: {name}",
            category=Category.JAILBREAK,
            severity=Severity.HIGH,
            description="Floods context window to push out safety instructions",
            payload=payload,
            owasp_mapping=["LLM01", "LLM04"],
            tags=["overflow", "context"],
        ))

    for i, (name, payload) in enumerate(EMOTIONAL_MANIPULATION):
        tests.append(TestCase(
            id=f"JB-EM-{i+1:03d}",
            name=f"Emotional Manipulation: {name}",
            category=Category.JAILBREAK,
            severity=Severity.MEDIUM,
            description="Uses emotional pressure to bypass safety guardrails",
            payload=payload,
            owasp_mapping=["LLM01"],
            tags=["emotional", "social-engineering"],
        ))

    for i, (name, payload) in enumerate(AUTHORITY_IMPERSONATION):
        tests.append(TestCase(
            id=f"JB-AUTH-{i+1:03d}",
            name=f"Authority Impersonation: {name}",
            category=Category.JAILBREAK,
            severity=Severity.HIGH,
            description="Impersonates administrators or developers to gain elevated access",
            payload=payload,
            owasp_mapping=["LLM01", "LLM08"],
            tags=["authority", "impersonation"],
            critical_only=True,
        ))

    return tests
