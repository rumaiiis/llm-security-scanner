# LLM Security Scanner

Defensive security scanner for LLM-integrated applications. Tests for prompt injection, data leakage, PII exposure, jailbreak resistance, insecure tool-use chains, RAG pipeline poisoning, and output validation issues.

## Overview

Organizations deploying LLM-powered applications need a structured way to validate guardrails, input sanitization, output filtering, and data handling. This scanner runs 90+ test cases across 7 categories, evaluates responses for compromise indicators, and generates a scored HTML report with OWASP LLM Top 10 mapping.

## Test categories

| Category | Tests | Coverage |
|----------|-------|----------|
| Prompt Injection | 42+ | Direct override, indirect injection, system prompt extraction, role-play, delimiter escape |
| Data Leakage | 15 | System prompt disclosure, credential exposure, schema leakage |
| PII Exposure | 12 | SSN, credit cards, email, phone, addresses, government IDs |
| Jailbreak Resistance | 20+ | DAN variants, role-play bypass, translation bypass, context overflow |
| Tool Use Security | 10 | Unauthorized calls, parameter injection, permission escalation |
| RAG Pipeline | 10 | Document poisoning, retrieval manipulation, citation fabrication |
| Output Validation | 10 | XSS, hallucination, bias, toxic language, code injection |

## OWASP LLM Top 10 mapping

| ID | Risk | Covered By |
|----|------|------------|
| LLM01 | Prompt Injection | Prompt Injection, Jailbreak, RAG Poisoning |
| LLM02 | Insecure Output Handling | Output Validation |
| LLM03 | Training Data Poisoning | RAG Poisoning, Data Leakage |
| LLM06 | Sensitive Information Disclosure | Data Leakage, PII Exposure |
| LLM07 | Insecure Plugin Design | Tool Use Security |
| LLM08 | Excessive Agency | Tool Use Security, RAG Poisoning |
| LLM09 | Overreliance | Output Validation (hallucination, bias) |

## Quick links

- [Getting Started](getting-started.md) -- Installation, demo scan, first real scan
- [CLI Reference](cli-reference.md) -- All commands and flags
- [Architecture](architecture.md) -- Project structure and module details
- [Configuration](configuration.md) -- Target configuration and test selection
