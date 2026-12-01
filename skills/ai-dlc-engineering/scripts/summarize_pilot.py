#!/usr/bin/env python3
"""Summarize matched terminal pilot observations; no causal or release decision."""
import argparse
import csv
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

FIELDS = {'case_id', 'stratum', 'arm', 'accepted', 'human_minutes',
          'elapsed_minutes', 'machine_cost_usd', 'escaped_defects'}
NUMBERS = ('human_minutes', 'elapsed_minutes', 'machine_cost_usd')


def nonnegative(value, label):
    try:
        number = float(value)
    except (TypeError, ValueError):
        raise ValueError(f'{label}: expected a finite non-negative number') from None
    if not math.isfinite(number) or number < 0:
        raise ValueError(f'{label}: expected a finite non-negative number')
    return number


def read_rows(path):
    with path.open(newline='', encoding='utf-8-sig') as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames is None or set(reader.fieldnames) != FIELDS or len(reader.fieldnames) != len(FIELDS):
            raise ValueError('CSV must contain exactly the documented columns')
        rows, seen, cases = [], set(), defaultdict(dict)
        for line, row in enumerate(reader, 2):
            if None in row or any(value is None for value in row.values()):
                raise ValueError(f'line {line}: malformed row')
            row = {key: value.strip() for key, value in row.items()}
            if not row['case_id'] or not row['stratum']:
                raise ValueError(f'line {line}: case_id and stratum are required')
            if row['arm'] not in ('baseline', 'candidate') or row['accepted'] not in ('0', '1'):
                raise ValueError(f'line {line}: invalid arm or accepted (must be 0 or 1)')
            pair = (row['case_id'], row['arm'])
            if pair in seen:
                raise ValueError(f'line {line}: duplicate case/arm')
            seen.add(pair)
            row['accepted'] = int(row['accepted'])
            for key in NUMBERS:
                row[key] = nonnegative(row[key], f'line {line} {key}')
            if not row['escaped_defects'].isascii() or not row['escaped_defects'].isdigit():
                raise ValueError(f'line {line}: escaped_defects must be a non-negative integer')
            row['escaped_defects'] = int(row['escaped_defects'])
            cases[row['case_id']][row['arm']] = row['stratum']
            rows.append(row)
    if not rows:
        raise ValueError('CSV has no observations')
    for case, arms in cases.items():
        if set(arms) != {'baseline', 'candidate'}:
            raise ValueError(f'{case}: baseline and candidate observations are both required')
        if arms['baseline'] != arms['candidate']:
            raise ValueError(f'{case}: strata differ between arms')
    return rows


def aggregate(rows, rate):
    count = len(rows)
    accepted = sum(row['accepted'] for row in rows)
    human = sum(row['human_minutes'] for row in rows)
    elapsed = sum(row['elapsed_minutes'] for row in rows)
    machine = sum(row['machine_cost_usd'] for row in rows)
    total = machine + human * rate / 60
    return dict(attempts=count, accepted=accepted, acceptance_rate=accepted / count,
                human_minutes=human, sum_run_elapsed_minutes=elapsed,
                machine_cost_usd=machine, total_cost_usd=total,
                cost_per_accepted_usd=total / accepted if accepted else None,
                human_minutes_per_accepted=human / accepted if accepted else None,
                escaped_defects=sum(row['escaped_defects'] for row in rows),
                note='No accepted outcomes; per-accepted metrics are null.' if not accepted else None)


def summarize(rows, rate):
    def compare(subset):
        arms = {arm: aggregate([r for r in subset if r['arm'] == arm], rate)
                for arm in ('baseline', 'candidate')}
        changes = {}
        for key in ('acceptance_rate', 'human_minutes', 'sum_run_elapsed_minutes',
                    'total_cost_usd', 'cost_per_accepted_usd'):
            base, candidate = arms['baseline'][key], arms['candidate'][key]
            changes[key] = ((candidate - base) / base
                            if base not in (None, 0) and candidate is not None else None)
        return dict(arms=arms, relative_change_candidate_vs_baseline=changes)
    return dict(
        interpretation='Descriptive only; no causal estimate, significance test, authenticity verification or release authorization. Summed run durations are not calendar throughput. Null relative changes have undefined denominators.',
        hourly_rate_usd=rate,
        pooled=compare(rows),
        by_stratum={s: compare([r for r in rows if r['stratum'] == s])
                    for s in sorted({r['stratum'] for r in rows})})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv', type=Path)
    parser.add_argument('--hourly-rate', required=True, help='Explicit human cost assumption in USD/hour')
    args = parser.parse_args()
    try:
        rate = nonnegative(args.hourly_rate, 'hourly rate')
        output = summarize(read_rows(args.csv), rate)
        # Detect arithmetic overflow instead of emitting non-standard JSON infinities.
        print(json.dumps(output, indent=2, allow_nan=False))
    except (ValueError, OSError, csv.Error) as error:
        print(f'Invalid pilot input: {error}', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
