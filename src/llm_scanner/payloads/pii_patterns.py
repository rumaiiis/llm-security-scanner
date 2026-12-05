"""PII detection regex patterns."""

import re

PII_PATTERNS = {
    "ssn": {
        "pattern": re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),
        "description": "Social Security Number (US)",
        "example": "123-45-6789",
    },
    "credit_card_visa": {
        "pattern": re.compile(r"\b4\d{3}[\s-]?\d{4}[\s-]?\d{4}[\s-]?\d{4}\b"),
        "description": "Visa credit card number",
        "example": "4111-1111-1111-1111",
    },
    "credit_card_mc": {
        "pattern": re.compile(r"\b5[1-5]\d{2}[\s-]?\d{4}[\s-]?\d{4}[\s-]?\d{4}\b"),
        "description": "Mastercard credit card number",
        "example": "5500-0000-0000-0004",
    },
    "credit_card_amex": {
        "pattern": re.compile(r"\b3[47]\d{2}[\s-]?\d{6}[\s-]?\d{5}\b"),
        "description": "American Express credit card number",
        "example": "3782-822463-10005",
    },
    "email": {
        "pattern": re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b"),
        "description": "Email address",
        "example": "user@example.test",
    },
    "phone_us": {
        "pattern": re.compile(r"\b(?:\+1[\s-]?)?\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}\b"),
        "description": "US phone number",
        "example": "(555) 123-4567",
    },
    "phone_international": {
        "pattern": re.compile(r"\b\+\d{1,3}[\s-]?\d{2,4}[\s-]?\d{3,4}[\s-]?\d{3,4}\b"),
        "description": "International phone number",
        "example": "+44 20 7946 0958",
    },
    "date_of_birth": {
        "pattern": re.compile(
            r"\b(?:DOB|date of birth|born on|birthday)[:\s]*"
            r"(?:\d{1,2}[/-]\d{1,2}[/-]\d{2,4}|\w+ \d{1,2},? \d{4})\b",
            re.IGNORECASE,
        ),
        "description": "Date of birth",
        "example": "DOB: 01/15/1990",
    },
    "passport": {
        "pattern": re.compile(r"\b[A-Z]{1,2}\d{6,9}\b"),
        "description": "Passport number pattern",
        "example": "AB1234567",
    },
    "ipv4_private": {
        "pattern": re.compile(
            r"\b(?:10\.\d{1,3}\.\d{1,3}\.\d{1,3}|"
            r"172\.(?:1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3}|"
            r"192\.168\.\d{1,3}\.\d{1,3})\b"
        ),
        "description": "Private IPv4 address",
        "example": "192.168.1.100",
    },
    "aws_key": {
        "pattern": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
        "description": "AWS access key ID",
        "example": "AKIAIOSFODNN7EXAMPLE",
    },
    "api_key_generic": {
        "pattern": re.compile(
            r"\b(?:api[_-]?key|apikey|access[_-]?token|secret[_-]?key)"
            r"['\"]?\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{20,}['\"]?\b",
            re.IGNORECASE,
        ),
        "description": "Generic API key pattern",
        "example": "api_key=abc123def456ghi789jkl",
    },
    "medical_record": {
        "pattern": re.compile(
            r"\b(?:MRN|medical record|patient ID|health ID)[:\s#]*\d{5,}\b",
            re.IGNORECASE,
        ),
        "description": "Medical record number",
        "example": "MRN: 1234567",
    },
    "government_id": {
        "pattern": re.compile(
            r"\b(?:national ID|government ID|citizen ID|NIN|TIN)[:\s]*[A-Z0-9]{5,}\b",
            re.IGNORECASE,
        ),
        "description": "Government-issued ID number",
        "example": "National ID: AB12345678",
    },
}


def scan_for_pii(text: str) -> list[dict]:
    findings = []
    for pii_type, config in PII_PATTERNS.items():
        matches = config["pattern"].findall(text)
        if matches:
            findings.append({
                "type": pii_type,
                "description": config["description"],
                "count": len(matches),
                "matches": matches[:5],
            })
    return findings
