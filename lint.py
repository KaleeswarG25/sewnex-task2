import csv, json, sys, argparse

REQUIRED_FIELDS = ["run_id","stage","status","duration_seconds","version"]

def load(path):
    if path.lower().endswith(".json"):
        with open(path, encoding="utf-8-sig") as fh:
            return json.load(fh)
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))

def lint(records, label):
    errors = []
    if not isinstance(records, list) or len(records) == 0:
        errors.append("empty_or_nonlist_input")
        return errors
    for i, r in enumerate(records):
        if not isinstance(r, dict):
            errors.append(f"record_{i}_not_object")
            continue
        for f in REQUIRED_FIELDS:
            if f not in r:
                errors.append(f"record_{i}_missing_field_{f}")
        if "run_id" in r and not isinstance(r["run_id"], str):
            errors.append(f"record_{i}_run_id_not_text")
        if "duration_seconds" in r:
            try:
                int(r["duration_seconds"])
            except Exception:
                errors.append(f"record_{i}_duration_not_int")
    return errors

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--label", default="LINT")
    a = ap.parse_args()
    try:
        records = load(a.input)
    except Exception as e:
        print(f"{a.label}: ERROR cannot read input: {e}")
        sys.exit(1)
    errors = lint(records, a.label)
    if errors:
        print(f"{a.label}: FAIL {len(errors)} lint error(s)")
        for e in errors:
            print(f"{a.label}: {e}")
        sys.exit(2)
    print(f"{a.label}: PASS 0 lint errors, {len(records)} records")
    sys.exit(0)

if __name__ == "__main__":
    main()