# CPS 310 Final Project Starter

## Recipe & Meal Planner

This repository contains the starter code for the CPS 310 final project.

The application currently supports:

- loading recipe data from JSON
- listing all recipes
- searching recipes by name
- filtering recipes by category
- viewing recipe details
- loading basic configuration from `config.json`

This is intentionally a **starter project**, not a finished application.

## Setup

### Windows

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

### macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 app.py
```

## Run Tests

### Windows

```powershell
python -m pytest -v
```

### macOS

```bash
python3 -m pytest -v
```

You are expected to make your own design decisions as you extend the project during the final project.

# Features

The application includes the following features:

# Recipe Management

List all available recipes.
Search recipes by name.
Filter recipes by category.
View recipe details.
Search recipes by ingredient.

# Meal Planning

Assign recipes to specific days of the week.
Replace an existing recipe assigned to a day.

# Grocery List

Generate a grocery list from selected recipes.
Combine matching ingredients from multiple recipes.

# Project Technologies

Python 3.13
JSON for recipe data and configuration
pytest for automated testing
Docker for containerization
GitHub Actions for continuous integration (CI)

# Run the application

docker run -it --rm recipe-meal-planner

# Run tests inside Docker

docker run --rm recipe-meal-planner pytest -v

# Continuous Integration

This repository uses GitHub Actions to automatically run the pytest test suite when changes are pushed or a pull request is created.
The CI workflow helps verify that the application continues to pass its automated tests.
