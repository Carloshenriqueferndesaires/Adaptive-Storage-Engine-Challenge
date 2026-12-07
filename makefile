
.PHONY: install test test-put clean run

install:
	python3 -m pip install -r requirements.txt

test:
	python3 -m pytest -v src/testes/ -o "python_files=teste_*.py"
	
test-put:
	python3 -m pytest -v src/testes/teste_put.py -o "python_files=teste_*.py"

clean:
	rm -rf .pytest_cache
	find src -type d -name __pycache__ -prune -exec rm -rf {} +

run:
	chmod +x run.sh
	./run.sh --data-dir ./dados --input ./src/workload.jsonl --output ./saida.jsonl