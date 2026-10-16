setup:
	uv sync

lint:
	ruff check . && mypy src

test:
	pytest -q

pipeline-tiny:
	python -c "print(\"pipeline stub\")"

train-tiny:
	python -c "import sys; import importlib.util as u; print(\"torch ok\" if u.find_spec(\"torch\") else \"not measured\")"

eval-tiny:
	pytest -q

