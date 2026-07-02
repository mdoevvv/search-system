.PHONY: up down logs ps pull-model test

COMPOSE = docker compose -f docker/docker-compose.yml

## Start all infrastructure services in the background
up:
	$(COMPOSE) up -d

## Stop and remove all infrastructure containers
down:
	$(COMPOSE) down

## Tail logs from all services
logs:
	$(COMPOSE) logs -f

## Show status of all services (including healthcheck state)
ps:
	$(COMPOSE) ps

## Pull the default LLM model into the running Ollama container
pull-model:
	docker exec -it rag-ollama ollama pull qwen2.5:7b-instruct

## Run the test suite
test:
	python -m pytest tests/ -v
