import csv, json, sys, argparse

VALID_STAGE = {"received","processing","shipped","complete"}
VALID_STATUS = {"open","pending","closed"}

def load(path):
    if path.lower().endswith(".json"):
        with open(path, encoding="utf-8-sig") as fh:
            return json.load(fh)
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))

def run_tests(records):
    failures = []
    if not records:
        return ["empty_input"]
    for i, r in enumerate(records):
        if r.get("stage") not in VALID_STAGE:
            failures.append(f"record_{i}_unknown_stage")
        if r.get("status") not in VALID_STATUS:
            failures.append(f"record_{i}_unknown_status")
        if r.get("status") in (None,""):
            failures.append(f"record_{i}_missing_status")
        try:
            d = int(r.get("duration_seconds"))
            if d < 0:
                failures.append(f"record_{i}_negative_duration")
        except Exception:
            failures.append(f"record_{i}_invalid_duration")
    return failures

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--label", default="TEST")
    a = ap.parse_args()
    try:
        records = load(a.input)
    except Exception as e:
        print(f"{a.label}: ERROR cannot read input: {e}")
        sys.exit(1)
    failures = run_tests(records)
    if failures:
        print(f"{a.label}: FAIL {len(failures)} test failure(s)")
        for f in failures:
            print(f"{a.label}: {f}")
        sys.exit(2)
    print(f"{a.label}: PASS {len(records)} records, 0 failures")
    sys.exit(0)

if __name__ == "__main__":
    main()