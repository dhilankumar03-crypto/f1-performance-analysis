"""Compare paired race laps from a single event."""
import argparse
import csv
import math
from collections import Counter
from statistics import median


def read_laps(path):
    laps = {}
    with open(path, encoding="utf-8-sig", newline="") as source:
        for i, row in enumerate(csv.DictReader(source), 2):
            try:
                driver = row["driver"].strip()
                lap, age = int(row["lap"]), int(row["age"])
                time, gap = float(row["seconds"]), float(row["gap"])
                compound, status = row["compound"].strip().upper(), row["status"].strip()
                if not driver or not compound or not status or lap < 1 or age < 0:
                    raise ValueError("invalid label, lap or tyre age")
                if not (0 < time < math.inf and 0 <= gap < math.inf):
                    raise ValueError("invalid lap time or gap")
                if (driver, lap) in laps:
                    raise ValueError("duplicate driver and lap")
                laps[driver, lap] = time, compound, age, gap, status
            except (KeyError, ValueError, TypeError, AttributeError) as error:
                raise ValueError(f"Row {i}: {error}") from error
    return laps


def compare(laps, a, b, cutoff=1.0):
    if a == b or not {a, b} <= {d for d, _ in laps}:
        raise ValueError("Choose two different drivers present in the CSV")
    if not 0 <= cutoff < math.inf:
        raise ValueError("Invalid gap cutoff")
    excluded = Counter()
    pairs = {}
    for n in sorted({n for d, n in laps if d in (a, b)}):
        x, y = laps.get((a, n)), laps.get((b, n))
        if not x or not y:
            excluded["missing lap"] += 1
        elif n == 1 or x[4] != "clean" or y[4] != "clean":
            excluded["start or flagged"] += 1
        elif x[1:3] != y[1:3]:
            excluded["compound or age mismatch"] += 1
        elif min(x[3], y[3]) <= cutoff:
            excluded["traffic"] += 1
        else:
            pairs[n] = round(x[0] - y[0], 6)
    return pairs, excluded


def report(pairs, excluded, a, b):
    lines = [f"{a} minus {b} | {len(pairs)} matched laps"]
    lines.extend(f"Excluded {count} | {reason}" for reason, count in excluded.items())
    if len(pairs) < 12:
        lines.append("Insufficient data | 12 matched laps required")
    else:
        delta = median(pairs.values())
        lines.append(f"Median paired difference | {delta:+.4f} s")
        lines.append(f"Negative favors {a}, positive favors {b}")
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv")
    parser.add_argument("first")
    parser.add_argument("second")
    parser.add_argument("--gap", type=float, default=1.0)
    args = parser.parse_args()
    try:
        result = compare(read_laps(args.csv), args.first, args.second, args.gap)
        print(report(*result, args.first, args.second))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
