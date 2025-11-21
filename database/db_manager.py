import json
import os


class DBManager:
    def __init__(self, file_path):
        self.file_path = file_path
        
        # Create file if it doesn't exist
        if not os.path.exists(self.file_path):
            with open(self.file_path, "w") as f:
                json.dump({}, f)
    
    def load_data(self):
        """Load data from JSON file"""
        with open(self.file_path, "r") as f:
            return json.load(f)
    
    def save_data(self, data):
        """Save data to JSON file"""
        with open(self.file_path, "w") as f:
            json.dump(data, f, indent=4)

