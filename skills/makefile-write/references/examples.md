## Common Patterns

### Python Project Makefile
```makefile
.PHONY: install dev-install test lint format clean run

# Variables
PYTHON := python3
VENV := .venv
BIN := $(VENV)/bin
SRC := src
TESTS := tests

## install: Install production dependencies
install:
	$(PYTHON) -m venv $(VENV)
	$(BIN)/pip install --upgrade pip
	$(BIN)/pip install -r requirements.txt

## dev-install: Install development dependencies
dev-install: install
	$(BIN)/pip install -r requirements-dev.txt
	$(BIN)/pre-commit install

## test: Run tests with coverage
test:
	$(BIN)/pytest $(TESTS) -v --cov=$(SRC) --cov-report=html

## lint: Check code quality
lint:
	$(BIN)/ruff check $(SRC) $(TESTS)
	$(BIN)/mypy $(SRC)

## format: Format code
format:
	$(BIN)/black $(SRC) $(TESTS)
	$(BIN)/ruff check --fix $(SRC) $(TESTS)

## run: Start the application
run:
	$(BIN)/python -m $(SRC).main

## clean: Remove build artifacts and cache
clean:
	rm -rf $(VENV)
	rm -rf .pytest_cache .coverage htmlcov
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name '*.pyc' -delete
```

### Node.js Project Makefile
```makefile
.PHONY: install dev build test lint clean start

# Variables
NPM := npm
NODE := node
SRC := src
DIST := dist

## install: Install dependencies
install:
	$(NPM) install

## dev: Start development server
dev:
	$(NPM) run dev

## build: Build for production
build:
	$(NPM) run build

## test: Run tests
test:
	$(NPM) test

## lint: Lint code
lint:
	$(NPM) run lint

## format: Format code
format:
	$(NPM) run format

## clean: Clean build artifacts
clean:
	rm -rf $(DIST) node_modules

## start: Start production server
start:
	$(NODE) $(DIST)/index.js
```

### Docker Project Makefile
```makefile
.PHONY: build up down logs shell test clean

# Variables
COMPOSE := docker-compose
IMAGE := myapp
TAG := latest

## build: Build Docker images
build:
	$(COMPOSE) build

## up: Start containers
up:
	$(COMPOSE) up -d

## down: Stop containers
down:
	$(COMPOSE) down

## logs: Show container logs
logs:
	$(COMPOSE) logs -f

## shell: Open shell in app container
shell:
	$(COMPOSE) exec app /bin/bash

## test: Run tests in container
test:
	$(COMPOSE) exec app pytest tests/

## clean: Remove containers and volumes
clean:
	$(COMPOSE) down -v
	docker rmi $(IMAGE):$(TAG)

## ps: Show running containers
ps:
	$(COMPOSE) ps
```

### Database Makefile
```makefile
.PHONY: db-create db-migrate db-rollback db-seed db-reset

# Variables
DB_URL := postgresql://localhost/mydb
MIGRATIONS := migrations

## db-create: Create database
db-create:
	createdb mydb

## db-migrate: Run migrations
db-migrate:
	alembic upgrade head

## db-rollback: Rollback last migration
db-rollback:
	alembic downgrade -1

## db-seed: Seed database with sample data
db-seed:
	python scripts/seed_db.py

## db-reset: Drop and recreate database
db-reset: db-drop db-create db-migrate db-seed

## db-drop: Drop database (CAUTION)
db-drop:
	dropdb mydb
```

## Advanced Features

### Conditional Execution
```makefile
.PHONY: deploy

# Conditional based on variable
deploy:
ifeq ($(ENV),prod)
	@echo "Deploying to production..."
	./deploy-prod.sh
else
	@echo "Not in production mode"
	@exit 1
endif
```

### Multi-line Commands
```makefile
.PHONY: setup

# Use backslash for multi-line
setup:
	pip install \
		django \
		requests \
		pytest

# Or use semicolons
setup-alt:
	cd frontend; \
	npm install; \
	npm run build
```

### Silent Commands
```makefile
.PHONY: greet

# @ suppresses command echoing
greet:
	@echo "Hello, World!"
	# This line is not echoed, only output is shown

# Without @
greet-verbose:
	echo "Hello, World!"
	# Shows: echo "Hello, World!"
	#        Hello, World!
```

### Error Handling
```makefile
.PHONY: test-all

# Continue on error with -
test-all:
	-pytest tests/unit
	-pytest tests/integration
	@echo "Tests completed (some may have failed)"

# Stop on error (default behavior)
test-strict:
	pytest tests/unit
	pytest tests/integration
```

### Including Other Makefiles
```makefile
# Include other makefiles
include config.mk
include docker.mk

# Optional include (no error if missing)
-include local.mk
```

### Functions
```makefile
# wildcard - Find files matching pattern
SOURCES := $(wildcard src/*.c)

# patsubst - Pattern substitution
OBJECTS := $(patsubst src/%.c,build/%.o,$(SOURCES))

# shell - Execute shell command
CURRENT_DATE := $(shell date +%Y-%m-%d)
GIT_COMMIT := $(shell git rev-parse --short HEAD)

# foreach - Loop over list
DIRS := build dist logs
create-dirs:
	$(foreach dir,$(DIRS),mkdir -p $(dir);)

# if - Conditional
DEBUG := true
CFLAGS := $(if $(DEBUG),-g -O0,-O2)
```

### Automatic Dependency Generation
```makefile
# Generate header dependencies
$(BUILD_DIR)/%.o: $(SRC_DIR)/%.c
	$(CC) $(CFLAGS) -MMD -MP -c $< -o $@

# Include generated dependency files
-include $(OBJECTS:.o=.d)
```

## Self-Documenting Makefile

```makefile
.PHONY: help
.DEFAULT_GOAL := help

# Colors
BLUE := \033[0;34m
GREEN := \033[0;32m
RESET := \033[0m

## help: Show this help message
help:
	@echo "$(BLUE)Available targets:$(RESET)"
	@grep -E '^## [a-zA-Z_-]+:' $(MAKEFILE_LIST) | \
		awk 'BEGIN {FS = "## |:"}; {printf "  $(GREEN)%-15s$(RESET) %s\n", $$2, $$3}'

## install: Install all dependencies
install:
	pip install -r requirements.txt

## test: Run test suite
test:
	pytest tests/

## deploy: Deploy to production
deploy:
	./deploy.sh
```

## Real-World Example: Full-Stack Project

```makefile
.PHONY: help install dev build test lint format clean docker-up docker-down migrate

# Variables
PYTHON := python3
NPM := npm
COMPOSE := docker-compose
BACKEND := backend
FRONTEND := frontend
VENV := $(BACKEND)/.venv
BIN := $(VENV)/bin

.DEFAULT_GOAL := help

## help: Display this help
help:
	@echo "Available commands:"
	@grep -E '^##' $(MAKEFILE_LIST) | sed 's/##/  /'

## install: Install all dependencies
install: install-backend install-frontend

## install-backend: Install Python dependencies
install-backend:
	cd $(BACKEND) && $(PYTHON) -m venv .venv
	$(BIN)/pip install --upgrade pip
	$(BIN)/pip install -r $(BACKEND)/requirements.txt

## install-frontend: Install Node dependencies
install-frontend:
	cd $(FRONTEND) && $(NPM) install

## dev: Start development servers
dev:
	@echo "Starting backend and frontend..."
	$(COMPOSE) up -d postgres redis
	$(MAKE) -j2 dev-backend dev-frontend

dev-backend:
	cd $(BACKEND) && $(BIN)/uvicorn main:app --reload --port 8000

dev-frontend:
	cd $(FRONTEND) && $(NPM) run dev

## build: Build for production
build: build-backend build-frontend

build-backend:
	cd $(BACKEND) && $(BIN)/pip install --no-cache-dir -r requirements.txt

build-frontend:
	cd $(FRONTEND) && $(NPM) run build

## test: Run all tests
test: test-backend test-frontend

test-backend:
	cd $(BACKEND) && $(BIN)/pytest tests/ -v --cov

test-frontend:
	cd $(FRONTEND) && $(NPM) test

## lint: Lint all code
lint: lint-backend lint-frontend

lint-backend:
	cd $(BACKEND) && $(BIN)/ruff check src/ && $(BIN)/mypy src/

lint-frontend:
	cd $(FRONTEND) && $(NPM) run lint

## format: Format all code
format: format-backend format-frontend

format-backend:
	cd $(BACKEND) && $(BIN)/black src/ tests/

format-frontend:
	cd $(FRONTEND) && $(NPM) run format

## migrate: Run database migrations
migrate:
	cd $(BACKEND) && $(BIN)/alembic upgrade head

## seed: Seed database with sample data
seed:
	cd $(BACKEND) && $(BIN)/python scripts/seed.py

## docker-up: Start Docker containers
docker-up:
	$(COMPOSE) up -d

## docker-down: Stop Docker containers
docker-down:
	$(COMPOSE) down

## docker-logs: Show Docker logs
docker-logs:
	$(COMPOSE) logs -f

## clean: Remove build artifacts
clean:
	rm -rf $(BACKEND)/.venv
	rm -rf $(BACKEND)/.pytest_cache
	rm -rf $(FRONTEND)/node_modules
	rm -rf $(FRONTEND)/dist
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name '*.pyc' -delete

## reset: Full reset (clean + install)
reset: clean install
```

## Best Practices

1. **Use `.PHONY`**: Declare non-file targets as phony
2. **Self-documenting**: Add help target with descriptions
3. **Variables at top**: Define configuration variables at the beginning
4. **Use `:=` for speed**: Immediate assignment is faster than `=`
5. **Tab indentation**: Commands must be indented with tabs, not spaces
6. **Silent by default**: Use `@` to suppress command echoing
7. **Error handling**: Use `-` prefix to ignore errors when appropriate
8. **Default goal**: Set `.DEFAULT_GOAL` for better UX
9. **Organized sections**: Group related targets together
10. **Cross-platform**: Use `$(RM)` instead of `rm -f` for portability

## Common Pitfalls

1. **Spaces instead of tabs**: Commands must use tab indentation
2. **Forgetting `.PHONY`**: Non-file targets should be declared phony
3. **Recursive variables**: Use `:=` to avoid infinite recursion
4. **Unquoted variables**: Quote paths with spaces
5. **Missing dependencies**: Specify all prerequisites

## Debugging Makefiles

```bash
# Show what make would do without executing
make -n target

# Print variables
make -p

# Debug why target is rebuilt
make -d target

# Show commands as they're executed
make -v target

# Check specific variable
make print-VAR_NAME

# Add to Makefile for debugging:
print-%:
	@echo $* = $($*)
# Usage: make print-PYTHON
```

## Tips for Writing Makefiles

1. **Start simple**: Begin with basic targets, add complexity as needed
2. **Group related tasks**: Organize targets logically
3. **Use variables**: Make configuration easy to change
4. **Document everything**: Add help text for each target
5. **Test incrementally**: Test each target as you write it
6. **Consider dependencies**: Ensure targets run in correct order
7. **Make idempotent**: Targets should be safe to run multiple times

## When Helping Users

1. **Check for tabs**: Ensure commands use tab indentation
2. **Suggest `.PHONY`**: For non-file targets
3. **Add help target**: Make Makefile self-documenting
4. **Use variables**: For paths, commands, and configuration
5. **Test commands**: Verify make targets work as expected
