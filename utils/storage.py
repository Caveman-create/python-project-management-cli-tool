import json, os
DATA_FILE = "data/data.json"

def load_data():
    """Load users/projects/tasks from JSON, handle missing/bad file."""
    try:
        with open(DATA_FILE) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {"users": [], "projects": [], "tasks": []}

def save_data(data):
    """Save data to JSON."""
    os.makedirs("data", exist_ok=True)
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)
