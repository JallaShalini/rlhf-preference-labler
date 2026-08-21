.PHONY: up down build logs test seed export clean

up:
	docker-compose up -d

down:
	docker-compose down

build:
	docker-compose up --build -d

logs:
	docker-compose logs -f

test:
	pytest backend/tests/

seed:
	python backend/scripts/generate_data.py
	python backend/scripts/seed_database.py

export:
	curl -o labels.jsonl http://localhost:8000/api/export
	python downstream/validate_data.py labels.jsonl

clean:
	docker-compose down -v
	rm -rf backend/__pycache__ frontend/node_modules
