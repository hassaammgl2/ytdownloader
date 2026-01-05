import json
from pathlib import Path
from datetime import datetime

class HistoryManager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(HistoryManager, cls).__new__(cls)
            cls._instance._init()
        return cls._instance

    def _init(self):
        self.config_dir = Path.home() / ".ytdownloader"
        self.history_file = self.config_dir / "history.json"
        self.config_dir.mkdir(parents=True, exist_ok=True)
        self.history = self.load_history()

    def load_history(self):
        if not self.history_file.exists():
            return []
        
        try:
            with open(self.history_file, 'r') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading history: {e}")
            return []

    def save_history(self):
        try:
            with open(self.history_file, 'w') as f:
                json.dump(self.history, f, indent=4)
        except Exception as e:
            print(f"Error saving history: {e}")

    def add_entry(self, url, title, file_path, format_str):
        entry = {
            "url": url,
            "title": title,
            "file_path": file_path,
            "format": format_str,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.history.insert(0, entry) # Add to top
        self.save_history()

    def get_all(self):
        return self.history

    def clear_history(self):
        self.history = []
        self.save_history()
