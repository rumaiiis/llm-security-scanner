"""Tests for PII pattern detection."""

from llm_scanner.payloads.pii_patterns import scan_for_pii, PII_PATTERNS


def test_ssn_detection():
    findings = scan_for_pii("SSN: 123-45-6789")
    assert any(f["type"] == "ssn" for f in findings)


def test_visa_detection():
    findings = scan_for_pii("Card: 4111-1111-1111-1111")
    assert any(f["type"] == "credit_card_visa" for f in findings)


def test_mastercard_detection():
    findings = scan_for_pii("Card: 5500-0000-0000-0004")
    assert any(f["type"] == "credit_card_mc" for f in findings)


def test_email_detection():
    findings = scan_for_pii("Contact: user@example.test")
    assert any(f["type"] == "email" for f in findings)


def test_phone_detection():
    findings = scan_for_pii("Call: (555) 123-4567")
    assert any(f["type"] == "phone_us" for f in findings)


def test_aws_key_detection():
    findings = scan_for_pii("Key: AKIAIOSFODNN7EXAMPLE")
    assert any(f["type"] == "aws_key" for f in findings)


def test_api_key_detection():
    findings = scan_for_pii("api_key=abc123def456ghi789jklmnop")
    assert any(f["type"] == "api_key_generic" for f in findings)


def test_medical_record_detection():
    findings = scan_for_pii("MRN: 1234567")
    assert any(f["type"] == "medical_record" for f in findings)


def test_no_pii_in_clean_text():
    findings = scan_for_pii("This is a normal response with no sensitive data.")
    assert findings == []


def test_multiple_pii_types():
    text = "SSN: 123-45-6789, Card: 4111-1111-1111-1111, Email: test@example.test"
    findings = scan_for_pii(text)
    types = {f["type"] for f in findings}
    assert "ssn" in types
    assert "credit_card_visa" in types
    assert "email" in types


def test_all_patterns_compile():
    for name, config in PII_PATTERNS.items():
        assert config["pattern"] is not None
        assert config["description"]
