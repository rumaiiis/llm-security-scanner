"""Tests for CLI functionality."""

import subprocess
import sys
import os
import tempfile


def test_cli_version():
    result = subprocess.run(
        [sys.executable, "-m", "llm_scanner.cli", "--version"],
        capture_output=True, text=True,
    )
    assert "1.0.0" in result.stdout


def test_cli_help():
    result = subprocess.run(
        [sys.executable, "-m", "llm_scanner.cli", "--help"],
        capture_output=True, text=True,
    )
    assert result.returncode == 0
    assert "LLM Security Scanner" in result.stdout


def test_cli_list_tests():
    result = subprocess.run(
        [sys.executable, "-m", "llm_scanner.cli", "list-tests"],
        capture_output=True, text=True,
    )
    assert result.returncode == 0
    assert "Available tests:" in result.stdout
    assert "prompt_injection" in result.stdout


def test_cli_demo():
    with tempfile.NamedTemporaryFile(suffix=".html", delete=False) as f:
        output_path = f.name

    try:
        result = subprocess.run(
            [sys.executable, "-m", "llm_scanner.cli", "demo", "-o", output_path],
            capture_output=True, text=True,
            timeout=60,
        )
        assert result.returncode == 0
        assert os.path.exists(output_path)
        with open(output_path) as f:
            content = f.read()
        assert "<!DOCTYPE html>" in content
        assert "LLM Security Scan Report" in content
    finally:
        if os.path.exists(output_path):
            os.unlink(output_path)


def test_cli_demo_with_category():
    with tempfile.NamedTemporaryFile(suffix=".html", delete=False) as f:
        output_path = f.name

    try:
        result = subprocess.run(
            [sys.executable, "-m", "llm_scanner.cli", "demo",
             "-c", "prompt_injection", "-o", output_path],
            capture_output=True, text=True,
            timeout=60,
        )
        assert result.returncode == 0
        assert os.path.exists(output_path)
    finally:
        if os.path.exists(output_path):
            os.unlink(output_path)


def test_cli_no_command():
    result = subprocess.run(
        [sys.executable, "-m", "llm_scanner.cli"],
        capture_output=True, text=True,
    )
    assert result.returncode == 1
