import csv
import os
from typing import List, Dict

def get_csv_files(path: str) -> List[str]:
    if os.path.isfile(path) and path.lower().endswith(".csv"):
        return [path]

    if os.path.isdir(path):
        return [
            os.path.join(path, f)
            for f in os.listdir(path)
            if f.lower().endswith(".csv")
        ]

    return []

def read_csv(file_path: str) -> List[Dict[str, str]]:
    with open(file_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)