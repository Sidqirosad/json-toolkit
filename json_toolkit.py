#!/usr/bin/env python3
"""Validate, format, inspect, and query JSON files from the command line."""

import argparse
import json
import sys
from pathlib import Path


def load(path: str):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise SystemExit(f"Invalid JSON at line {error.lineno}, column {error.colno}: {error.msg}")


def stats(value, depth: int = 0) -> dict:
    result = {"max_depth": depth, "objects": 0, "arrays": 0, "values": 0}
    if isinstance(value, dict):
        result["objects"] += 1
        children = value.values()
    elif isinstance(value, list):
        result["arrays"] += 1
        children = value
    else:
        result["values"] += 1
        return result
    for child in children:
        child_stats = stats(child, depth + 1)
        result["max_depth"] = max(result["max_depth"], child_stats["max_depth"])
        for key in ("objects", "arrays", "values"):
            result[key] += child_stats[key]
    return result


def query(value, path: str):
    current = value
    for part in path.split("."):
        if isinstance(current, dict) and part in current:
            current = current[part]
        elif isinstance(current, list) and part.isdigit() and int(part) < len(current):
            current = current[int(part)]
        else:
            raise SystemExit(f"Path not found: {path}")
    return current


def main() -> None:
    parser = argparse.ArgumentParser(description="Work with JSON files.")
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("validate", "format", "stats"):
        sub.add_parser(name).add_argument("file")
    query_parser = sub.add_parser("get")
    query_parser.add_argument("file")
    query_parser.add_argument("path", help="Dot path such as user.address.city or items.0.name")
    args = parser.parse_args()
    data = load(args.file)

    if args.command == "validate":
        print("Valid JSON")
    elif args.command == "format":
        print(json.dumps(data, indent=2, ensure_ascii=False))
    elif args.command == "stats":
        print(json.dumps(stats(data), indent=2))
    elif args.command == "get":
        value = query(data, args.path)
        print(value if isinstance(value, str) else json.dumps(value, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
