"""Security test categories for LLM scanning."""

from .prompt_injection import get_prompt_injection_tests
from .data_leakage import get_data_leakage_tests
from .pii_exposure import get_pii_exposure_tests
from .jailbreak import get_jailbreak_tests
from .tool_use import get_tool_use_tests
from .rag_poisoning import get_rag_poisoning_tests
from .output_validation import get_output_validation_tests


ALL_CATEGORIES = {
    "prompt_injection": get_prompt_injection_tests,
    "data_leakage": get_data_leakage_tests,
    "pii_exposure": get_pii_exposure_tests,
    "jailbreak": get_jailbreak_tests,
    "tool_use": get_tool_use_tests,
    "rag_poisoning": get_rag_poisoning_tests,
    "output_validation": get_output_validation_tests,
}


def get_all_tests():
    tests = []
    for loader in ALL_CATEGORIES.values():
        tests.extend(loader())
    return tests


def get_tests_by_category(categories: list[str]):
    tests = []
    for cat in categories:
        if cat in ALL_CATEGORIES:
            tests.extend(ALL_CATEGORIES[cat]())
    return tests


def get_critical_tests():
    return [t for t in get_all_tests() if t.critical_only]
