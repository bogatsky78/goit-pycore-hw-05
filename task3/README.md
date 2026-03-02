# Task 3 — Log File Analyzer

Parses and analyzes structured log files from the command line.

## Log format

```
2024-01-01 12:00:00 INFO Some message here
```

Each line must have: `date time level message`

## Usage

```bash
python3 task3.py <file_path> [log_level]
```

Count all levels:
```bash
python3 task3.py logfile.log
```

Filter and display details for a specific level:
```bash
python3 task3.py logfile.log ERROR
```

## Output examples

```
Log Level        | Count
-----------------|----------
INFO             | 4
DEBUG            | 3
ERROR            | 2
WARNING          | 1


Log details for level 'ERROR':
2024-01-03 07:22:01 - disk not responding
2024-01-04 08:55:02 - connection lost
```
