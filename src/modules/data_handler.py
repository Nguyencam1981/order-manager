import json
import os

DATA_FILE = os.path.join(os.path.dirname(__file__), "../../orders.json")

def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def get_next_id(data):
    if not data:
        return 1
    return max(order['id'] for order in data) + 1
