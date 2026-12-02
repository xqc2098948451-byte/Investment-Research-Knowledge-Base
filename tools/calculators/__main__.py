"""Read JSON from stdin or --json and emit a reproducible result."""
import argparse
import json
import sys
from . import OPERATIONS

def main():
    parser = argparse.ArgumentParser(description="Offline calculators. Rates: decimal; amounts: consistent units.")
    parser.add_argument("operation", choices=sorted(OPERATIONS))
    parser.add_argument("--json", help="JSON object of named inputs; defaults to stdin")
    args = parser.parse_args()
    try:
        inputs = json.loads(args.json if args.json is not None else sys.stdin.read())
        if not isinstance(inputs, dict):
            raise ValueError("input must be a JSON object")
        result = OPERATIONS[args.operation](**inputs)
        print(json.dumps({"operation": args.operation, "inputs": inputs, "result": result}, ensure_ascii=False, allow_nan=False, indent=2))
    except (TypeError, ValueError, ArithmeticError) as exc:
        parser.exit(2, f"Invalid input: {exc}\n")

if __name__ == "__main__":
    main()
