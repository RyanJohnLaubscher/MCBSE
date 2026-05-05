# MCBSE Makefile
# Convenience commands for development

.PHONY: help install test lint format clean docker docs

help:
	@echo "MCBSE Development Commands"
	@echo "=========================="
	@echo "make install    - Install package in development mode"
	@echo "make test       - Run test suite"
	@echo "make lint       - Run linting (flake8)"
	@echo "make format     - Format code (black)"
	@echo "make clean      - Clean build artifacts"
	@echo "make docker     - Build Docker image"
	@echo "make docs       - Build documentation"
	@echo "make notebook   - Start Jupyter notebook server"

install:
	pip install -e ".[dev]"

test:
	pytest tests/ -v --cov=mcbse --cov-report=html

lint:
	flake8 mcbse tests --count --select=E9,F63,F7,F82 --show-source --statistics
	flake8 mcbse tests --count --exit-zero --max-complexity=10 --max-line-length=127 --statistics

format:
	black mcbse tests examples

clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -rf .pytest_cache/
	rm -rf htmlcov/
	rm -rf .coverage
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

docker:
	docker build -t mcbse:latest .

docker-run:
	docker run -it --rm mcbse:latest

docs:
	mkdocs build
	mkdocs serve

notebook:
	jupyter notebook notebooks/

# Release commands
release-test:
	python setup.py sdist bdist_wheel
	twine check dist/*

release-upload:
	twine upload dist/*