from __future__ import annotations

import sys
from collections import Counter
from typing import Dict, List, Optional


def parse_log_line(line: str) -> dict:
    # format: YYYY-MM-DD HH:MM:SS LEVEL Message...
    parts = line.strip().split(maxsplit=3)
    if len(parts) < 4:
        raise ValueError("Invalid log line format")

    date, time, level, message = parts
    return {"date": date, "time": time, "level": level.upper(), "message": message}


def load_logs(file_path: str) -> List[dict]:
    logs: List[dict] = []
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                logs.append(parse_log_line(line))
    return logs


def filter_logs_by_level(logs: List[dict], level: str) -> List[dict]:
    level = level.upper()
    return [log for log in logs if log["level"] == level]


def count_logs_by_level(logs: List[dict]) -> Dict[str, int]:
    return dict(Counter(log["level"] for log in logs))


def display_log_counts(counts: Dict[str, int]) -> None:
    print("Рівень логування | Кількість")
    print("-----------------|----------")

    order = ["INFO", "DEBUG", "ERROR", "WARNING"]
    for level in order:
        if level in counts:
            print(f"{level:<15} | {counts[level]}")


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python task_3.py path/to/logfile.log [level]")
        sys.exit(1)

    file_path = sys.argv[1]
    level_filter: Optional[str] = sys.argv[2] if len(sys.argv) > 2 else None

    try:
        logs = load_logs(file_path)
    except FileNotFoundError:
        print(f"File not found: {file_path}")
        sys.exit(1)
    except Exception as e:
        print(f"Error reading logs: {e}")
        sys.exit(1)

    counts = count_logs_by_level(logs)
    display_log_counts(counts)

    if level_filter:
        filtered = filter_logs_by_level(logs, level_filter)
        print(f"\nДеталі логів для рівня '{level_filter.upper()}':")
        for log in filtered:
            print(f"{log['date']} {log['time']} - {log['message']}")


if __name__ == "__main__":
    main()