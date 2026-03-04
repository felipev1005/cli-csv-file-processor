import argparse
from csv_tool.validator import validate
from csv_tool.cleaner import clean
from csv_tool.reporter import summary

def run():
    parser = argparse.ArgumentParser(description="CSV Processing Tool")
    sub = parser.add_subparsers(dest="command", required=True)

    p_validate = sub.add_parser("validate", help="Validate CSV file(s)")
    p_validate.add_argument("path", help="CSV file or folder")

    p_clean = sub.add_parser("clean", help="Clean CSV file(s)")
    p_clean.add_argument("path", help="CSV file or folder")

    p_summary = sub.add_parser("summary", help="Generate summary report")
    p_summary.add_argument("path", help="CSV file or folder")

    args = parser.parse_args()

    if args.command == "validate":
        validate(args.path)
    elif args.command == "clean":
        clean(args.path)
    elif args.command == "summary":
        summary(args.path)