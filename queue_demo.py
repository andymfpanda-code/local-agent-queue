import argparse
import json
from pathlib import Path


def check(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError("expected a nonempty array")
    result = {}
    for row in rows:
        if not isinstance(row, dict) or set(row) != {"id", "after"}:
            raise ValueError("use only id and after")
        key, deps = row["id"], row["after"]
        if not isinstance(key, str) or not key or key in result:
            raise ValueError("invalid or duplicate id")
        if not isinstance(deps, list) or not all(isinstance(d, str) for d in deps):
            raise ValueError("after must be a list of IDs")
        if any(d not in result for d in deps):
            result[key] = "unknown-or-forward-reference"
        elif any(result[d] != "would-run" for d in deps):
            result[key] = "blocked-by-dependency"
        else:
            result[key] = "would-run"
    return [{"id": key, "status": status} for key, status in result.items()]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Review an ordered fictional queue. Never runs tasks.")
    parser.add_argument("input", type=Path)
    try:
        path = parser.parse_args().input
        print(json.dumps(check(json.loads(path.read_text(encoding="utf-8-sig"))), indent=2))
    except (ValueError, OSError) as exc:
        parser.exit(2, f"{exc}\n")
