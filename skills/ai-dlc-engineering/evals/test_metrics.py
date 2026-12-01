"""Execution checks for the descriptive helper; synthetic inputs only."""
import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HELPER = ROOT / 'scripts/summarize_pilot.py'
with (ROOT / 'evals/pilot-example.csv').open(newline='') as stream:
    reader = csv.DictReader(stream)
    FIELDS = reader.fieldnames
    EXAMPLE = list(reader)


class PilotChecks(unittest.TestCase):
    def run_rows(self, rows, rate='60', fields=FIELDS):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'observations.csv'
            with path.open('w', newline='') as stream:
                writer = csv.DictWriter(stream, fieldnames=fields)
                writer.writeheader()
                writer.writerows(rows)
            before = path.read_bytes()
            result = subprocess.run([sys.executable, str(HELPER), str(path), '--hourly-rate', rate],
                                    capture_output=True, text=True)
            self.assertEqual(path.read_bytes(), before, 'helper modified its input')
            return result

    def test_normal_tradeoff_and_defect(self):
        result = self.run_rows(EXAMPLE)
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        base, candidate = [data['pooled']['arms'][a] for a in ('baseline', 'candidate')]
        self.assertEqual((base['total_cost_usd'], base['cost_per_accepted_usd']), (33, 16.5))
        self.assertEqual((candidate['total_cost_usd'], candidate['cost_per_accepted_usd']), (24, 24))
        self.assertEqual(candidate['escaped_defects'], 1)
        self.assertEqual(candidate['attempts'], 2)
        self.assertEqual(candidate['acceptance_rate'], .5)
        self.assertIn('no causal estimate', data['interpretation'])
        self.assertIn('release authorization', data['interpretation'])

    def test_bad_numeric_inputs(self):
        for field in ('human_minutes', 'elapsed_minutes', 'machine_cost_usd'):
            for value in ('-1', 'NaN', 'inf', '', 'unknown'):
                with self.subTest(field=field, value=value):
                    rows = [dict(row) for row in EXAMPLE]
                    rows[0][field] = value
                    self.assert_invalid(self.run_rows(rows))

    def assert_invalid(self, result):
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, '')
        self.assertIn('Invalid pilot input:', result.stderr)

    def test_missing_or_duplicate_observations(self):
        self.assert_invalid(self.run_rows(EXAMPLE[:-1]))
        self.assert_invalid(self.run_rows(EXAMPLE + [EXAMPLE[0]]))

    def test_conflicting_stratum(self):
        rows = [dict(row) for row in EXAMPLE]
        rows[1]['stratum'] = 'migration'
        self.assert_invalid(self.run_rows(rows))

    def test_invalid_categories_and_counts(self):
        for field, value in [('accepted', 'true'), ('accepted', '2'), ('arm', 'other'),
                             ('escaped_defects', '-1'), ('escaped_defects', '1.5'),
                             ('case_id', ''), ('stratum', '')]:
            with self.subTest(field=field, value=value):
                rows = [dict(row) for row in EXAMPLE]
                rows[0][field] = value
                self.assert_invalid(self.run_rows(rows))

    def test_empty_or_wrong_columns(self):
        self.assert_invalid(self.run_rows([]))
        self.assert_invalid(self.run_rows([], fields=['case_id']))

    def test_zero_accepted_and_denominators(self):
        rows = [dict(row, accepted='0', human_minutes='0', elapsed_minutes='0',
                     machine_cost_usd='0', escaped_defects='0') for row in EXAMPLE]
        result = self.run_rows(rows, rate='0')
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)['pooled']
        self.assertIsNone(data['arms']['candidate']['cost_per_accepted_usd'])
        self.assertIsNone(data['relative_change_candidate_vs_baseline']['total_cost_usd'])
        self.assertIn('No accepted outcomes', data['arms']['baseline']['note'])

    def test_explicit_valid_strata(self):
        rows = [dict(row) for row in EXAMPLE]
        rows[2]['stratum'] = rows[3]['stratum'] = 'feature'
        result = self.run_rows(rows)
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(set(data['by_stratum']), {'bugfix', 'feature'})
        self.assertEqual(data['by_stratum']['feature']['arms']['candidate']['attempts'], 1)

    def test_rate_and_overflow(self):
        for rate in ('-1', 'NaN', 'inf', 'missing'):
            with self.subTest(rate=rate):
                self.assert_invalid(self.run_rows(EXAMPLE, rate=rate))
        rows = [dict(row, human_minutes='1e308') for row in EXAMPLE]
        self.assert_invalid(self.run_rows(rows, rate='1e308'))


if __name__ == '__main__':
    unittest.main(verbosity=2)
