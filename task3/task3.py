import sys
from collections import defaultdict

def parse_log_line(line: str) -> dict:
    parts = line.split(" ", 3)
    return {
        "date": parts[0],
        "time": parts[1],
        "level": parts[2],
        "message": parts[3].strip(),
    }


def load_logs(file_path: str) -> list:
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return [parse_log_line(line) for line in f if line.strip()]
    except FileNotFoundError:
        print(f"Error: file '{file_path}' not found.")
        sys.exit(1)
    except PermissionError:
        print(f"Error: no read permission for file '{file_path}'.")
        sys.exit(1)
    except Exception as e:
        print(f"Error reading file: {e}")
        sys.exit(1)


def filter_logs_by_level(logs: list, level: str) -> list:
    return list(filter(lambda log: log["level"] == level.upper(), logs))


def count_logs_by_level(logs: list) -> dict:
    counts = defaultdict(int)
    for log in logs:
        counts[log["level"]] += 1
    return dict(counts)


def display_log_counts(counts: dict) -> None:
    print(f"{'Log Level':<17}| Count")
    print(f"{'-' * 17}|{'-' * 10}")
    for level, count in counts.items():
        print(f"{level:<17}| {count}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python task3.py <file_path> [log_level]")
        sys.exit(1)

    file_path = sys.argv[1]
    level_filter = sys.argv[2] if len(sys.argv) > 2 else None

    logs = load_logs(file_path)
    counts = count_logs_by_level(logs)
    display_log_counts(counts)

    if level_filter:
        filtered = filter_logs_by_level(logs, level_filter)
        print(f"\nLog details for level '{level_filter.upper()}':")
        if filtered:
            for log in filtered:
                print(f"{log['date']} {log['time']} - {log['message']}")
        else:
            print("No records found.")


if __name__ == "__main__":
    main()
