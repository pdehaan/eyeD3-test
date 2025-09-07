main:
		uv run main.py

lint:
		uvx ruff check

format: lint
		uvx ruff format *.py