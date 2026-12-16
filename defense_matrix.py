"""Repeatable local-only SQL defense regression matrix over synthetic users."""
import argparse
import json
from lab import database, safe_lookup, vulnerable_lookup

CASES = (
    ("normal account", "alice"),
    ("unrecognized account", "nobody"),
    ("quote in name", "alice'"),
    ("boolean predicate", "' OR '1'='1"),
    ("comment marker", "' OR 1=1 --"),
    ("unicode text", "δοκιμή"),
)

def run_matrix(cases=CASES):
    results = []
    for title, input_value in cases:
        if not isinstance(title, str) or not isinstance(input_value, str):
            raise TypeError("Matrix cases require string labels and string inputs")
        with database() as connection:
            try:
                unsafe_rows = vulnerable_lookup(connection, input_value)
                unsafe_error = None
            except Exception as exc:
                unsafe_rows, unsafe_error = [], type(exc).__name__
            safe_rows = safe_lookup(connection, input_value)
        results.append({"case": title, "input": input_value,
                        "unsafe_count": len(unsafe_rows), "unsafe_error": unsafe_error,
                        "parameterized_count": len(safe_rows),
                        "differs": bool(unsafe_error) or unsafe_rows != safe_rows})
    return {"scope": "Isolated in-memory SQLite; fictional accounts only",
            "cases": results, "difference_count": sum(item["differs"] for item in results)}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    report = run_matrix()
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        for item in report["cases"]:
            print(f'{item["case"]}: unsafe={item["unsafe_count"]} safe={item["parameterized_count"]} differs={item["differs"]}')
        print(f'Differences: {report["difference_count"]}; {report["scope"]}')

if __name__ == "__main__":
    main()
