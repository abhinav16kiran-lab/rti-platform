.PHONY: help up down install backend frontend test build clean

help:            ## Show this list
	@grep -E '^[a-z]+:.*##' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  make %-10s %s\n", $$1, $$2}'

up:              ## Run everything in Docker (db + backend + frontend)
	docker compose up --build

down:            ## Stop the Docker setup
	docker compose down

install:         ## Install backend and frontend dependencies locally
	cd backend && pip install -r requirements-dev.txt
	cd frontend && npm install

backend:         ## Run the Flask API on :5000 (needs backend/.env)
	cd backend && python app.py

frontend:        ## Run the React dev server on :5173
	cd frontend && npm run dev

test:            ## Run the backend tests
	cd backend && python -m pytest -q

build:           ## Build the frontend for production
	cd frontend && npm run build

clean:           ## Delete build output and caches
	rm -rf frontend/dist backend/.pytest_cache
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
