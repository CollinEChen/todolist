import json
from main import tasklist
def load():
    try:
        with open("tasks.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save(tasks):
    with open("tasks.json", "w") as f:
        json.dump(tasks, f)

if __name__ == "__main__":
    save(tasklist)
    print("Saved: ", tasklist)
    print("Loaded: ", load())
