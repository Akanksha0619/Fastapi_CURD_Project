import json

USER_FILE = "database/user.json"
# ---------------- Load and Save JSON ----------------

def load_users():
    try:
        with open(USER_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_users(data):
    with open(USER_FILE, "w") as f:
        json.dump(data, f, indent=4)