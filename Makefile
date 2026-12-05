.PHONY: install test lint demo clean

install:
	pip install -e ".[dev]"

test:
	python3 -m pytest tests/ -v --cov=llm_scanner --cov-report=term-missing

demo:
	python3 -m llm_scanner.cli demo -o demo_report.html

list-tests:
	python3 -m llm_scanner.cli list-tests

clean:
	rm -rf build/ dist/ *.egg-info .pytest_cache .coverage htmlcov/
	find . -type d -name __pycache__ -exec rm -rf {} +
