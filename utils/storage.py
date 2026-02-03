import json
from pathlib import Path

class DataStorage:
    def __init__(self):
        self.path = Path("data.json")
        if not self.path.exists():
            self.path.write_text("[]")

    def save_entry(self, entry):
        data = json.loads(self.path.read_text())
        data.append(entry)
        self.path.write_text(json.dumps(data, indent=2))
