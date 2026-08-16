.PHONY: up test down
up:
	docker compose up --build

test:
	docker compose run --rm test

down:
	docker compose down
