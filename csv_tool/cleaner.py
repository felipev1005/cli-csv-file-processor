import csv
import json
import os
from datetime import datetime
from typing import Dict, List

from csv_tool.loader import get_csv_files, read_csv
from csv_tool.logger import logger

def _load_rules() -> dict:
    with open("rules.json", "r", encoding="utf-8") as f:
        return json.load(f)

def _normalize_header(h: str) -> str:
    return h.strip().lower()

def _normalize_date(value: str) -> str:
    value = value.strip()
    if not value:
        return ""

    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%m/%d/%Y"):
        try:
            return datetime.strptime(value, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue

    return value  # if unknown format, keep original

def clean(path: str) -> None:
    os.makedirs("output", exist_ok=True)

    rules = _load_rules()
    date_columns = set(_normalize_header(c) for c in rules.get("date_columns", []))

    files = get_csv_files(path)
    if not files:
        logger.warning("No CSV files found to clean.")
        return

    for file in files:
        rows = read_csv(file)
        if not rows:
            logger.warning(f"Skipping empty CSV: {file}")
            continue

        cleaned_rows: List[Dict[str, str]] = []

        for row in rows:
            new_row: Dict[str, str] = {}
            for k, v in row.items():
                nk = _normalize_header(k)
                nv = (v or "").strip()

                if nk in date_columns:
                    nv = _normalize_date(nv)

                # handle empty values
                if nv == "":
                    nv = "N/A"

                new_row[nk] = nv

            cleaned_rows.append(new_row)

        out_file = os.path.join("output", f"clean_{os.path.basename(file)}")
        fieldnames = list(cleaned_rows[0].keys())

        with open(out_file, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fieldnames)
            w.writeheader()
            w.writerows(cleaned_rows)

        logger.info(f"Cleaned file written: {out_file}")