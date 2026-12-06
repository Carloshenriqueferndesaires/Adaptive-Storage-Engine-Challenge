
.PHONY: install test test-put clean

install:
	python -m pip install -r requirements.txt

test:
	python -m pytest -v tests/

test-put:
	python -m pytest -v tests/test_put.py

clean:
	rm -rf .pytest_cache
	rm -rf tests/__pycache__
	rm -rf src/**/__pycache__
