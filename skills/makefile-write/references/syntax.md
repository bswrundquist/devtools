## Basic Makefile Structure

```makefile
# Variables
PYTHON := python3
SRC_DIR := src
TEST_DIR := tests
VENV := .venv

# Default target (runs when you type 'make')
.DEFAULT_GOAL := help

# Phony targets (not actual files)
.PHONY: help install test clean

## help: Display this help message
help:
	@echo "Available targets:"
	@grep -E '^##' $(MAKEFILE_LIST) | sed 's/##//'

## install: Install dependencies
install:
	$(PYTHON) -m pip install -r requirements.txt

## test: Run tests
test:
	pytest $(TEST_DIR)

## clean: Remove build artifacts
clean:
	rm -rf __pycache__ .pytest_cache *.pyc
```

## Variables

### Simple Variables
```makefile
# := is immediate assignment (evaluated once)
CC := gcc
CFLAGS := -Wall -Wextra -O2
SRC_DIR := src
BUILD_DIR := build

# = is recursive assignment (evaluated each time)
SOURCES = $(wildcard $(SRC_DIR)/*.c)
OBJECTS = $(SOURCES:$(SRC_DIR)/%.c=$(BUILD_DIR)/%.o)
```

### Automatic Variables
```makefile
# $@ - Target name
# $< - First prerequisite
# $^ - All prerequisites
# $? - Prerequisites newer than target
# $* - Stem of pattern match

%.o: %.c
	$(CC) $(CFLAGS) -c $< -o $@
	# $< is the .c file, $@ is the .o file
```

### Environment Variables
```makefile
# Access environment variables
HOME_DIR := $(HOME)
USER_NAME := $(USER)

# Set environment variable for commands
export DATABASE_URL := postgresql://localhost/mydb

test:
	# DATABASE_URL is available to pytest
	pytest tests/
```

### Conditional Variables
```makefile
# Set default, allow override
ENV ?= dev
DEBUG ?= false

# Conditional assignment
ifeq ($(ENV),prod)
    DATABASE := prod_db
else
    DATABASE := dev_db
endif
```

## Targets and Rules

### Basic Target
```makefile
# Target: Prerequisites
# 	Command (must be indented with TAB)

output.txt: input.txt
	cat input.txt > output.txt
```

### Phony Targets
```makefile
# Targets that don't create files
.PHONY: clean test install deploy

clean:
	rm -rf build/

test:
	pytest tests/

install:
	pip install -r requirements.txt
```

### Multiple Targets
```makefile
# Multiple targets with same recipe
.PHONY: start run serve
start run serve:
	uvicorn main:app --reload
```

### Pattern Rules
```makefile
# Pattern matching with %
$(BUILD_DIR)/%.o: $(SRC_DIR)/%.c
	mkdir -p $(BUILD_DIR)
	$(CC) $(CFLAGS) -c $< -o $@

# Match any .py file to run pylint
lint-%.py:
	pylint $*.py
```

### Prerequisites Only
```makefile
# Target with dependencies but no commands
.PHONY: all
all: clean install test

# Runs clean, then install, then test
```
