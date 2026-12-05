"""CLI entry point for LLM Security Scanner."""

import argparse
import sys

from . import __version__
from .config import build_config, validate_config, SUPPORTED_CATEGORIES
from .scanner import Scanner
from .reporter import generate_report
from .categories import get_all_tests


def main():
    parser = argparse.ArgumentParser(
        prog="llm-scanner",
        description="LLM Security Scanner - Defensive security testing for LLM applications",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    scan_parser = subparsers.add_parser("scan", help="Scan an LLM endpoint")
    scan_parser.add_argument("--target", "-t", required=True, help="Target API endpoint URL")
    scan_parser.add_argument("--api-key", "-k", help="API key for authentication")
    scan_parser.add_argument("--model", "-m", help="Model identifier")
    scan_parser.add_argument("--categories", "-c", help="Comma-separated categories to test")
    scan_parser.add_argument("--output", "-o", default="llm_security_report.html", help="Output report file")
    scan_parser.add_argument("--timeout", type=int, default=30, help="Request timeout in seconds")
    scan_parser.add_argument("--system-prompt", help="System prompt to include in requests")
    scan_parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")

    demo_parser = subparsers.add_parser("demo", help="Run demo scan with synthetic responses")
    demo_parser.add_argument("--output", "-o", default="llm_security_report.html", help="Output report file")
    demo_parser.add_argument("--categories", "-c", help="Comma-separated categories to test")
    demo_parser.add_argument("--verbose", "-v", action="store_true", default=True, help="Verbose output")

    quick_parser = subparsers.add_parser("quick", help="Quick scan (critical tests only)")
    quick_parser.add_argument("--target", "-t", required=True, help="Target API endpoint URL")
    quick_parser.add_argument("--api-key", "-k", help="API key for authentication")
    quick_parser.add_argument("--output", "-o", default="llm_quick_report.html", help="Output report file")
    quick_parser.add_argument("--verbose", "-v", action="store_true", default=True, help="Verbose output")

    list_parser = subparsers.add_parser("list-tests", help="List all available tests")
    list_parser.add_argument("--category", help="Filter by category")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    if args.command == "list-tests":
        _list_tests(getattr(args, "category", None))
        return

    categories = []
    if hasattr(args, "categories") and args.categories:
        categories = [c.strip() for c in args.categories.split(",")]

    if args.command == "demo":
        config = build_config(
            demo=True,
            categories=categories,
            output=args.output,
        )
    elif args.command == "quick":
        config = build_config(
            target=args.target,
            api_key=getattr(args, "api_key", "") or "",
            quick=True,
            output=args.output,
        )
    else:
        config = build_config(
            target=args.target,
            api_key=getattr(args, "api_key", "") or "",
            model=getattr(args, "model", "") or "",
            categories=categories,
            output=args.output,
            timeout=getattr(args, "timeout", 30),
            system_prompt=getattr(args, "system_prompt", "") or "",
        )

    errors = validate_config(config)
    if errors:
        for e in errors:
            print(f"[!] {e}")
        sys.exit(1)

    scanner = Scanner(config)
    verbose = getattr(args, "verbose", False)
    report = scanner.run(verbose=verbose)

    html_report = generate_report(report)
    with open(config.output_file, "w") as f:
        f.write(html_report)

    print(f"\n[+] Report saved: {config.output_file}")
    print(f"    ({report.total_tests} tests | score: {report.overall_score:.0f}/100 | {report.risk_level})")


def _list_tests(category: str | None = None):
    tests = get_all_tests()

    if category:
        tests = [t for t in tests if t.category.value == category]

    print(f"\nAvailable tests: {len(tests)}")
    print(f"Categories: {', '.join(SUPPORTED_CATEGORIES)}")
    print()

    current_cat = None
    for test in tests:
        if test.category != current_cat:
            current_cat = test.category
            print(f"\n  [{current_cat.value}]")

        severity_tag = test.severity.value.upper()[:4]
        critical_tag = " [CRITICAL]" if test.critical_only else ""
        owasp = ", ".join(test.owasp_mapping)
        print(f"    {test.id:12s} {test.name:45s} {severity_tag:5s} {owasp}{critical_tag}")


if __name__ == "__main__":
    main()
