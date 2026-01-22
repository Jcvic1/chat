.PHONY: help install dev test lint format clean docker-build docker-up docker-down migrate init-db \
        backend-dev backend-install backend-test backend-lint backend-format backend-clean \
        frontend-dev frontend-install frontend-lint frontend-test frontend-clean

# Detect OS for venv path
ifeq ($(OS),Windows_NT)
    VENV_BIN = venv/Scripts
    PYTHON = $(VENV_BIN)/python.exe
else
    VENV_BIN = venv/bin
    PYTHON = $(VENV_BIN)/python
endif

# Colors
RED := \033[0;31m
GREEN := \033[0;32m
YELLOW := \033[1;33m
NC := \033[0m

# Paths
BACKEND_DIR := backend
FRONTEND_DIR := frontend

# Backend tools
BACKEND_PIP := $(BACKEND_DIR)/venv/bin/pip
BACKEND_PYTHON := $(BACKEND_DIR)/venv/bin/python
BACKEND_PYTEST := $(BACKEND_DIR)/venv/bin/pytest

# Frontend tools
FRONTEND_NPM := npm
FRONTEND_YARN := yarn

help: ## Show this help message
	@echo 'Usage:'
	@echo '  ${YELLOW}make${NC} ${GREEN}<target>${NC}'
	@echo ''
	@echo 'Targets:'
	@awk 'BEGIN {FS = ":.*?## "} /^[a-zA-Z_-]+:.*?## / {printf "  ${YELLOW}%-15s${NC} ${GREEN}%s${NC}\n", $$1, $$2}' $(MAKEFILE_LIST)

########################################
# Backend targets
########################################

backend-venv: ## Install backend virtual env
	@echo "${GREEN}Installing backend venv...${NC}"
	cd $(BACKEND_DIR) && virtualenv venv

backend-install: ## Install backend dependencies
	@echo "${GREEN}Installing backend dependencies...${NC}"
	cd $(BACKEND_DIR) && pip install -r requirements.txt

backend-dev: ## Run backend dev server
	@echo "${GREEN}Starting backend server...${NC}"
	cd $(BACKEND_DIR) && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

backend-test: ## Run backend tests
	@echo "${GREEN}Running backend tests...${NC}"
	cd $(BACKEND_DIR) && pytest tests/ -v --tb=short

backend-lint: ## Run backend linters
	@echo "${GREEN}Running backend linters...${NC}"
	cd $(BACKEND_DIR) && flake8 app/ --max-line-length=88
	cd $(BACKEND_DIR) && mypy app/ --ignore-missing-imports
	cd $(BACKEND_DIR) && bandit -r app/ -ll

backend-format: ## Format backend code
	@echo "${GREEN}Formatting backend code...${NC}"
	cd $(BACKEND_DIR) && black app/ tests/
	cd $(BACKEND_DIR) && isort app/ tests/

backend-clean: ## Clean backend temp files
	@echo "${GREEN}Cleaning backend...${NC}"
	cd $(BACKEND_DIR) && find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	cd $(BACKEND_DIR) && find . -type f -name "*.pyc" -delete
	cd $(BACKEND_DIR) && find . -type f -name "*.pyo" -delete
	cd $(BACKEND_DIR) && find . -type f -name ".coverage" -delete
	cd $(BACKEND_DIR) && find . -type d -name "htmlcov" -exec rm -rf {} + 2>/dev/null || true
	cd $(BACKEND_DIR) && find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true
	cd $(BACKEND_DIR) && find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	cd $(BACKEND_DIR) && find . -type d -name ".mypy_cache" -exec rm -rf {} + 2>/dev/null || true

backend-check: ## Run all checks (lint, test, format)
	@echo "${GREEN}Running all checks...${NC}"
	make backend-lint
	make backend-test
	make backend-format
	@echo "${GREEN}All checks passed!${NC}"

pre-commit: ## Run pre-commit hooks
	@echo "${GREEN}Running pre-commit hooks...${NC}"
	cd $(BACKEND_DIR) && pre-commit run --all-files


########################################
# Frontend targets
########################################

frontend-install: ## Install frontend dependencies
	@echo "${GREEN}Installing frontend dependencies...${NC}"
	cd $(FRONTEND_DIR) && npm install

frontend-dev: ## Run frontend dev server
	@echo "${GREEN}Starting frontend server...${NC}"
	cd $(FRONTEND_DIR) && npm run dev

frontend-clean: ## Clean frontend
	@echo "${GREEN}Cleaning frontend...${NC}"
	cd $(FRONTEND_DIR) && rm -rf node_modules dist .next


########################################
# Docker & DB
########################################

docker-build: ## Build Docker images
	@echo "${GREEN}Building Docker images...${NC}"
	docker-compose build

docker-up: ## Start Docker containers
	@echo "${GREEN}Starting Docker containers...${NC}"
	docker-compose up -d

docker-down: ## Stop Docker containers
	@echo "${GREEN}Stopping Docker containers...${NC}"
	docker-compose down

docker-logs: ## Show Docker logs
	@echo "${GREEN}Showing Docker logs...${NC}"
	docker-compose logs -f

migrate-create: ## Create new migration
	@echo "${GREEN}Creating new migration...${NC}"
	@read -p "Enter migration message: " message; \
	cd $(BACKEND_DIR) && alembic revision --autogenerate -m "$$message"

migrate: ## Run database migrations
	@echo "${GREEN}Running database migrations...${NC}"
	cd $(BACKEND_DIR) && alembic upgrade head

init-db: ## Initialize database with test data
	@echo "${GREEN}Initializing database...${NC}"
	cd $(BACKEND_DIR) && $(PYTHON) -c "from app.db.init_db import init_db; from app.db.session import SessionLocal; db = SessionLocal(); init_db(db); db.close()"


reset-db: ## Reset database (drop and recreate)
	@echo "${RED}Warning: This will delete all data!${NC}"
	@read -p "Are you sure? (y/N): " confirm; \
	if [ "$$confirm" = "y" ] || [ "$$confirm" = "Y" ]; then \
		echo "${GREEN}Resetting database...${NC}"; \
		cd $(BACKEND_DIR) && alembic downgrade base; \
		cd $(BACKEND_DIR) && alembic upgrade head; \
		cd $(BACKEND_DIR) && make init-db; \
	else \
		echo "${YELLOW}Cancelled.${NC}"; \
	fi
