import csv 
import json
from pathlib import Path 


class DataPipeline: 
    def __init__(self, config_path):
        with open(config_path, "r") as f:
            data = json.load(f)
        self.source = data["source"]
        self.destination = data["destination"] 
        
    def extract_data(self):
        print(f"Extracting data from {self.source}")
        data = []
        with open(self.source, newline="", encoding="utf-8") as f:
            rows = csv.DictReader(f)
            for row in rows:
                data.append(row)
        return data

    def transform_data(self, data):
        print(f"Transforming data")
        cleaned_data = []
        for row in data:
            if row["amount"] not in [None, "", "NULL"]:
                row["amount"] = float(row["amount"])
                cleaned_data.append(row)
        return cleaned_data 
    
    def load_data(self, data):
        print(f"loading {len(data)} records to {self.destination}")
        if not data:
            print("No data to write")
            return 
        
        Path(self.destination).parent.mkdir(parents=True, exist_ok=True)
        with open(self.destination, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=data[0].keys())
            writer.writeheader()
            writer.writerows(data)
        
    def run(self):
        data = self.extract_data()
        cleaned = self.transform_data(data)
        self.load_data(cleaned)
                
                
if __name__ == "__main__":
    pipeline = DataPipeline("config.json")
    pipeline.run()