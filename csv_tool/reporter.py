import json
import os
from collections import Counter

from csv_tool.loader import get_csv_files, read_csv
from csv_tool.logger import logger

def summary(path: str) -> None:
    os.makedirs("reports", exist_ok=True)

    files = get_csv_files(path)
    if not files:
        logger.warning("No CSV files found for summary.")
        _write_report({})
        return

    report = {}

    for file in files:
        rows = read_csv(file)
        if not rows:
            report[file] = {"rows": 0, "columns": 0, "null_counts": {}, "duplicate_rows": 0}
            continue

        headers = list(rows[0].keys())

        nulls = Counter()
        for r in rows:
            for h in headers:
                val = (r.get(h, "") or "").strip()
                if val == "":
                    nulls[h] += 1

        # duplicate *rows* (simple approach)
        row_tuples = [tuple((r.get(h, "") or "").strip() for h in headers) for r in rows]
        dup_count = sum(1 for _, c in Counter(row_tuples).items() if c > 1)

        report[file] = {
            "rows": len(rows),
            "columns": len(headers),
            "null_counts": dict(nulls),
            "duplicate_rows": dup_count,
        }

    _write_report(report)
    logger.info("Summary report written: reports/report.json")

def _write_report(report: dict) -> None:
    with open("reports/report.json", "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)