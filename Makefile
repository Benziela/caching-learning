.PHONY: help install dev clean docker-up docker-down test benchmark format lint redis-cli

help:
	@echo "Caching Learning Project Commands"
	@echo "=================================="
	@echo "install       - Install dependencies with uv"
	@echo "dev           - Install with dev dependencies"
	@echo "clean         - Remove virtual environment and cache"
	@echo "docker-up     - Start Docker services (Redis, PostgreSQL)"
	@echo "docker-down   - Stop Docker services"
	@echo "redis-cli     - Connect to Redis CLI"
	@echo "test          - Run tests"
	@echo "benchmark     - Run performance benchmarks"
	@echo "format        - Format code with black"
	@echo "lint          - Lint code with ruff"
	@echo "run-basic     - Run basic cache example"
	@echo "run-lru       - Run LRU cache example"
	@echo "run-redis     - Run Redis cache example"

install:
	uv venv
	uv pip install -e .

dev:
	uv venv
	uv pip install -e ".[dev]"

clean:
	rm -rf .venv __pycache__ .pytest_cache .ruff_cache .coverage
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

docker-up:
	docker-compose up -d
	@echo "Waiting for services to be ready..."
	@timeout /t 5 /nobreak > nul
	@echo "Services ready!"
	@echo "Redis: localhost:6379"
	@echo "Redis Commander: http://localhost:8081"
	@echo "PostgreSQL: localhost:5432"

docker-down:
	docker-compose down

redis-cli:
	docker exec -it caching-redis redis-cli

test:
	pytest -v

benchmark:
	pytest -v --benchmark-only

format:
	black .

lint:
	ruff check .

run-basic:
	python examples/01-simple-cache/basic_dict_cache.py

run-lru:
	python examples/01-simple-cache/lru_cache_demo.py

run-redis:
	python examples/03-redis-cache/redis_basic.py
