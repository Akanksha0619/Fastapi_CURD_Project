import json

AUTHOR_FILE = "database/Author.json"

# ----------------------- Author Load/Save -----------------------

def load_data1():
    try:
        with open(AUTHOR_FILE, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_data1(data):
    with open(AUTHOR_FILE, 'w') as f:
        json.dump(data, f, indent=4, default=str)