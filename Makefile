setup:
	uv sync

lint:
	ruff check . && mypy src

test:
	pytest -q

pipeline-tiny:
	python -m hindsight.ingest.tiny_fixture --out data/bronze && echo "not implemented: ingest module pending" && exit 1

train-tiny: 
	@echo "not measured"

eval-tiny:
	@echo "not measured"
