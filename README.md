
# BrewSort – Homebrew Package Analyzer

BrewSort is a Python-based package analyzer that retrieves real-time formula information from the Homebrew API and provides sorting, dependency analysis, and package search functionality.

## Features

- Fetches Homebrew formula data using a REST API.
- Displays the total number of available formulae.
- Sorts packages alphabetically.
- Sorts packages in reverse alphabetical order.
- Ranks packages by the number of direct dependencies.
- Supports partial package-name searches.
- Displays detailed package information, including description, version, homepage, and dependencies.
- Handles API connection failures, timeouts, and invalid user selections.

## Technologies Used

- Python
- Requests
- REST API
- JSON

## API Source

[Homebrew Formula API](https://formulae.brew.sh/api/formula.json)

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd BrewSort
```

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python brewsort.py
```

## Project Purpose

This project was developed to practice Python programming, API integration, JSON processing, data sorting, searching, and error handling.
