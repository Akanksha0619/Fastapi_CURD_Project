
import json

BOOK_FILE = "database/book.json"

# ----------------------- Book Load/Save -----------------------

def load_data2():
    try:
        with open(BOOK_FILE, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_data2(data):
    with open(BOOK_FILE, 'w') as f:
        json.dump(data, f, indent=4, default=str)
