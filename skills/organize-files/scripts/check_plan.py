"""Check an organize-files plan against an inventory without reading originals."""
import argparse
import json
import unicodedata
from collections import Counter
from pathlib import Path, PureWindowsPath

MOVE_ACTIONS = {"move", "archive"}
ACTIONS = MOVE_ACTIONS | {"keep", "trash"}
BASES = {"content", "verified-duplicate", "metadata"}


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def read_rows(file):
    rows = {}
    with file.open(encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, 1):
            try:
                row = json.loads(line)
            except ValueError as error:
                raise ValueError(f"{file}:{line_number}: invalid JSON") from error
            if not isinstance(row, dict) or not nonempty(row.get("path")):
                raise ValueError(f"{file}:{line_number}: expected an object with a path")
            if row["path"] in rows:
                raise ValueError(f"{file}:{line_number}: repeated path {row['path']!r}")
            rows[row["path"]] = row
    return rows


def destination_key(value):
    if not nonempty(value) or any(char in value for char in "\\\x00"):
        raise ValueError("expected a relative destination with forward slashes")
    parts = value.split("/")
    if any(part in {"", ".", ".."} for part in parts) or PureWindowsPath(value).drive:
        raise ValueError("destination must stay inside the declared destination root")
    return tuple(unicodedata.normalize("NFC", part.casefold()) for part in parts)


def check(inventory, plan, rules_only=False):
    selected = {path: row for path, row in inventory.items() if "bytes" in row}
    counts = Counter(selected=len(selected),
                     skipped=sum("skipped" in row for row in inventory.values()),
                     scan_errors=sum("error" in row for row in inventory.values()))
    actions = Counter()
    errors = [f"{path!r}: invalid inventory record"
              for path, row in inventory.items()
              if (("bytes" not in row and "skipped" not in row and "error" not in row)
                  or ("bytes" in row and (type(row["bytes"]) is not int
                                          or row["bytes"] < 0 or "skipped" in row)))]
    errors += [f"{path!r}: path is outside the selected inventory"
              for path in sorted(plan.keys() - selected.keys())]
    destinations = []
    for path, scanned in selected.items():
        row = plan.get(path, {})
        status = row.get("status", "pending" if path not in plan else None)
        if status not in ("pending", "blocked", "reviewed"):
            errors.append(f"{path!r}: invalid status")
            continue
        counts[status] += 1
        if status != "reviewed" and any(field in row for field in ("action", "destination", "retained_path")):
            errors.append(f"{path!r}: {status} rows must leave the file in place")
        if status == "pending":
            continue
        if not nonempty(row.get("reason")):
            errors.append(f"{path!r}: missing reason")
        if status == "blocked":
            continue
        if "error" in scanned:
            errors.append(f"{path!r}: refresh the failed inventory row before marking reviewed")
        basis, action = row.get("basis"), row.get("action")
        if not isinstance(basis, str) or basis not in BASES or not nonempty(row.get("evidence")):
            errors.append(f"{path!r}: expected a supported basis and an evidence description")
        if basis == "metadata" and (not rules_only or action == "trash"):
            errors.append(f"{path!r}: metadata is only accepted for rule-based placement or retention")
        if not isinstance(action, str) or action not in ACTIONS:
            errors.append(f"{path!r}: invalid action")
            continue
        actions[action] += 1
        if action in MOVE_ACTIONS:
            try:
                key = destination_key(row.get("destination"))
                destinations.append((key, path))
            except ValueError as error:
                errors.append(f"{path!r}: {error}")
        elif "destination" in row:
            errors.append(f"{path!r}: destination is only used for moves and archives")
        if basis == "verified-duplicate":
            kept_path = row.get("retained_path")
            kept = plan.get(kept_path, {}) if isinstance(kept_path, str) else {}
            if (not kept or kept_path == path or kept_path not in selected
                    or kept.get("status") != "reviewed" or kept.get("basis") != "content"
                    or kept.get("action") not in ("keep", "move", "archive")):
                errors.append(f"{path!r}: missing a reviewed, retained original")
            elif ("error" in selected[kept_path]
                  or scanned["bytes"] != selected[kept_path]["bytes"]
                  or ("sha256" in scanned and "sha256" in selected[kept_path]
                      and scanned["sha256"] != selected[kept_path]["sha256"])):
                errors.append(f"{path!r}: retained file conflicts with inventory evidence")
        elif "retained_path" in row:
            errors.append(f"{path!r}: retained_path requires verified-duplicate evidence")
    destinations.sort()
    for (prior_key, prior_path), (key, path) in zip(destinations, destinations[1:]):
        if key[:len(prior_key)] == prior_key:
            errors.append(f"{path!r}: destination conflicts with {prior_path!r}")
    return {"counts": {name: counts[name] for name in
                       ("selected", "reviewed", "blocked", "pending", "skipped", "scan_errors")},
            "proposed_actions": dict(actions), "errors": errors}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory", type=Path)
    parser.add_argument("plan", type=Path)
    parser.add_argument("--rules-only", action="store_true", help="Allow metadata-based placement")
    args = parser.parse_args()
    try:
        result = check(read_rows(args.inventory), read_rows(args.plan), args.rules_only)
    except (ValueError, OSError) as error:
        print(json.dumps({"errors": [str(error)]}))
        return 1
    print(json.dumps(result, indent=2))
    if result["errors"]:
        return 1
    if result["counts"]["pending"] or result["counts"]["scan_errors"]:
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
