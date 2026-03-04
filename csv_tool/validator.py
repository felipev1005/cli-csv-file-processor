import csv
import json
import os
from collections import Counter
from typing import List, Tuple

from csv_tool.loader import get_csv_files, read_csv
from csv_tool.logger import logger

def _load_rules() -> dict:
    with open("rules.json", "r", encoding="utf-8") as f:
        return json.load(f)

def validate(path: str) -> None:
    os.makedirs("reports", exist_ok=True)

    rules = _load_rules()
    required_columns = [c.strip().lower() for c in rules.get("required_columns", [])]
    key_columns = [c.strip().lower() for c in rules.get("key_columns", [])]

    errors: List[Tuple[str, str]] = []

    files = get_csv_files(path)
    if not files:
        errors.append((path, "No CSV files found"))
        _write_errors(errors)
        logger.warning("No CSV files found")
        return

    for file in files:
        rows = read_csv(file)
        if not rows:
            errors.append((file, "Empty CSV (no rows)"))
            continue

        headers = [h.strip().lower() for h in rows[0].keys()]

        # Required columns
        for col in required_columns:
            if col not in headers:
                errors.append((file, f"Missing required column: {col}"))

        # Duplicate detection (only if key columns exist)
        if key_columns and all(k in headers for k in key_columns):
            keys = []
            for r in rows:
                # normalize keys for stable duplicate detection
                key_tuple = tuple((r.get(k, "") or "").strip() for k in key_columns)
                keys.append(key_tuple)

            counts = Counter(keys)
            for k, v in counts.items():
                if v > 1 and any(k):  # ignore all-empty key tuples
                    errors.append((file, f"Duplicate key {key_columns} = {k}"))

    if errors:
        _write_errors(errors)
        logger.warning(f"Validation finished with {len(errors)} error(s). See reports/errors.csv")
    else:
        # If no errors, ensure errors.csv exists but empty (nice UX)
        _write_errors([])
        logger.info("Validation passed")

def _write_errors(errors: List[Tuple[str, str]]) -> None:
    with open("reports/errors.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["file", "error"])
        w.writerows(errors)