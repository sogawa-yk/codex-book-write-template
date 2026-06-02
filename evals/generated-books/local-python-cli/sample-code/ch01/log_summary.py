#!/usr/bin/env python3
import argparse
from collections import Counter
from pathlib import Path


def parse_line(line: str) -> tuple[str, str]:
    parts = line.strip().split()
    if len(parts) != 3:
        raise ValueError(f"invalid log line: {line.rstrip()}")
    return parts[1], parts[2]


def summarize(path: Path, status: str | None) -> Counter[str]:
    counter: Counter[str] = Counter()
    for line in path.read_text(encoding="utf-8").splitlines():
        route, code = parse_line(line)
        if status is None or code == status:
            counter[route] += 1
    return counter


def main() -> None:
    parser = argparse.ArgumentParser(description="Summarize access log routes.")
    parser.add_argument("log_file", type=Path)
    parser.add_argument("--status")
    args = parser.parse_args()

    counts = summarize(args.log_file, args.status)
    for route, count in counts.most_common():
        print(f"{route}\t{count}")


if __name__ == "__main__":
    main()
