import json
import csv

def load_json(file_path):
    """Load test data from a JSON file."""
    with open(file_path, "r") as f:
        return json.load(f)

def load_csv(file_path):
    """Load test data from a CSV file into a list of dictionaries."""
    with open(file_path, "r") as f:
        reader = csv.DictReader(f)
        return [row for row in reader]
