"""Rank open findings for manual review; no cloud API calls."""
import argparse
import csv
import json

SEVERITY = {"low": 1, "medium": 2, "high": 3, "critical": 4}
SIGNALS = {"internet_exposed": 2, "attack_path": 3, "critical_asset": 2}


def rank(rows):
    seen = set()
    output = []
    for row in rows:
        key = row["finding_id"].strip()
        if not key or key in seen:
            raise ValueError("Blank or duplicate finding ID")
        seen.add(key)
        state = row["status"].strip().lower()
        if state not in {"unhealthy", "healthy", "notapplicable", "unknown"}:
            raise ValueError("Invalid assessment status")
        if state in {"healthy", "notapplicable"}:
            continue
        severity = row["severity"].strip().lower()
        if severity not in SEVERITY and severity != "unknown":
            raise ValueError("Invalid severity")
        unknown = []
        score = SEVERITY.get(severity, 4)
        if severity == "unknown":
            unknown.append("severity")
        if state == "unknown":
            unknown.append("status")
        for field, weight in SIGNALS.items():
            value = row[field].strip().lower()
            if value not in {"yes", "no", "unknown"}:
                raise ValueError(f"Invalid {field}")
            if value != "no":
                score += weight
            if value == "unknown":
                unknown.append(field)
        output.append({"finding_id": key, "review_score": score,
                       "unknown_fields": unknown})
    return sorted(output, key=lambda item: (-item["review_score"], item["finding_id"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args = parser.parse_args()
    with open(args.csv_file, newline="", encoding="utf-8") as handle:
        print(json.dumps(rank(csv.DictReader(handle)), indent=2))


if __name__ == "__main__":
    main()
