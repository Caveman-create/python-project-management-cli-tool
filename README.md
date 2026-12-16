# Python Project Management CLI Tool
Manage users, projects, and tasks from the command line with JSON persistence.

## Setup
pip install -r requirements.txt

## Usage
python main.py add-user --name "Alex" --email "alex@test.com"
python main.py add-project --user "Alex" --title "CLI Tool" --description "Build CLI" --due-date "2026-12-20"
python main.py add-task --project "CLI Tool" --title "Implement add-task" --assigned-to "Alex"
python main.py list-projects --user "Alex"
python main.py list-tasks --project "CLI Tool"
python main.py complete-task --title "Implement add-task"

## Features
- OOP: Person -> User inheritance, User -> Projects -> Tasks
- @property validation, class ID counters
- argparse subcommands, tabulate output
- JSON persistence in data/data.json
- pytest tests in tests/

## Tests
pytest
