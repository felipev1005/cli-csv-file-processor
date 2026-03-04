# CLI CSV File Processor (Python)

A simple command-line tool to **validate**, **clean**, and **summarize** CSV files.
Built with **Python standard library** (no pandas). Includes basic **pytest** tests.

## Features
- `validate`: checks required columns + duplicate keys (based on `rules.json`)
- `clean`: trims whitespace, normalizes headers, normalizes date columns, fills empty values
- `summary`: generates a JSON report (rows, columns, null counts, duplicates)
- Works on a **single CSV file** or a **folder** of CSV files
- Logs to console and `logs/app.log`

## Project Structure
- `output/` cleaned files (e.g. `clean_sample.csv`)
- `reports/` `report.json` + `errors.csv`
- `logs/` `app.log`
- `sample_data/` example CSV for quick testing
- `tests/` pytest tests

## Rules Config (`rules.json`)
Example:
```json
{
  "required_columns": ["id", "name", "email", "date"],
  "key_columns": ["id"],
  "date_columns": ["date"]
}