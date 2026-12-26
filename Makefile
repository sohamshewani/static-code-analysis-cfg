# Makefile for static-code-analysis-cfg in Python
.PHONY: build test clean

build:
	@echo "Building project..."

test:
	@echo "Running tests..."
	make -C tests run_tests

clean:
	@echo "Cleaning up..."
	rm -rf build dist *.egg-info
