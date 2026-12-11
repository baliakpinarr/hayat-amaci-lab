"""Summarize paired ratings from a local pilot CSV."""

import argparse
import csv
import json
from pathlib import Path
from statistics import mean, median

COLUMNS = ["participant_id", "baseline", "follow_up"]


def parse_rating(value, field, line):
    value = value.strip()
    if not value:
        return None
    if value not in {str(rating) for rating in range(11)}:
        raise ValueError(f"Line {line}: {field} must be an integer from 0 to 10.")
    return int(value)


def summarize(path):
    seen = set()
    changes = []
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source, strict=True)
        if next(reader, None) != COLUMNS:
            raise ValueError("Expected header: " + ",".join(COLUMNS))
        for row in reader:
            line = reader.line_num
            if len(row) != len(COLUMNS):
                raise ValueError(f"Line {line}: expected three columns.")
            participant, baseline, follow_up = row
            participant = participant.strip()
            if not participant or participant in seen:
                raise ValueError(f"Line {line}: participant ID must be nonempty and unique.")
            seen.add(participant)
            before = parse_rating(baseline, "baseline", line)
            after = parse_rating(follow_up, "follow_up", line)
            if before is not None and after is not None:
                changes.append(after - before)

    return {
        "records": len(seen),
        "complete_pairs": len(changes),
        "incomplete_pairs": len(seen) - len(changes),
        "completion_rate": len(changes) / len(seen) if seen else None,
        "mean_change": mean(changes) if changes else None,
        "median_change": median(changes) if changes else None,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    args = parser.parse_args()
    try:
        result = summarize(args.csv_path)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
