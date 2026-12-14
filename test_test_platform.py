import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import test_platform


class PlatformTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def write_rows(self, rows):
        path = self.root / "input.csv"
        with path.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(test_platform.FIELDS)
            writer.writerows(rows)
        return path

    def test_simulation_is_reproducible_and_explicitly_labeled(self):
        first = self.root / "first.csv"
        second = self.root / "second.csv"
        test_platform.simulate(first, 42, 2, 3, 4)
        test_platform.simulate(second, 42, 2, 3, 4)
        self.assertEqual(first.read_bytes(), second.read_bytes())
        with first.open(encoding="utf-8", newline="") as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual(len(rows), 2 * 3 * 3 * 4)
        self.assertEqual({row["origin"] for row in rows}, {"simulated"})
        self.assertEqual({row["bit"] for row in rows} <= {"0", "1"}, True)

    def test_summary_uses_first_recorded_read_and_groups_by_bias(self):
        path = self.write_rows([
            ["measured", "run", "die", "a", "0.8", "2", "1"],
            ["measured", "run", "die", "a", "0.8", "0", "0"],
            ["measured", "run", "die", "b", "0.8", "1", "1"],
            ["measured", "run", "die", "a", "0.9", "0", "1"],
        ])
        groups = test_platform.summarize(test_platform.load_observations(path))["groups"]
        first, second = groups
        self.assertEqual(first["first_read_one_fraction"], 0.5)
        self.assertEqual(first["marginal_bias_bits_descriptive_only"], 1.0)
        self.assertEqual(first["repeat_mismatch_count"], 1)
        self.assertEqual(first["repeat_comparison_count"], 1)
        self.assertEqual(first["repeat_mismatch_fraction"], 1.0)
        self.assertEqual(second["bias_v"], 0.9)
        self.assertIsNone(second["repeat_mismatch_fraction"])

    def test_invalid_inputs_are_rejected(self):
        valid = ["measured", "run", "die", "a", "0.8", "0", "1"]
        cases = [
            [valid, valid],
            [valid, ["simulated", "run", "die", "b", "0.8", "0", "1"]],
            [["measured", "run", "die", "a", "nan", "0", "1"]],
            [["measured", "run", "die", "a", "0.8", "-1", "1"]],
            [["measured", "run", "die", "a", "0.8", "0", "2"]],
            [["measured", " run", "die", "a", "0.8", "0", "1"]],
            [],
        ]
        for rows in cases:
            with self.subTest(rows=rows):
                with self.assertRaises(ValueError):
                    test_platform.load_observations(self.write_rows(rows))

    def test_malformed_header_and_row_are_rejected(self):
        path = self.root / "bad.csv"
        path.write_text("origin,run_id\nsimulated,one\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            test_platform.load_observations(path)
        path.write_text(",".join(test_platform.FIELDS) + "\nmeasured,run\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            test_platform.load_observations(path)

    def test_command_line_analysis_and_no_overwrite(self):
        data = self.root / "sim.csv"
        output = self.root / "summary.json"
        script = Path(test_platform.__file__)
        simulate = subprocess.run(
            [sys.executable, str(script), "simulate", "--output", str(data), "--samples", "1", "--cells", "2", "--reads", "2"],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(simulate.returncode, 0, simulate.stderr)
        command = [sys.executable, str(script), "analyze", "--input", str(data), "--output", str(output)]
        analysis = subprocess.run(command, capture_output=True, text=True, check=False)
        self.assertEqual(analysis.returncode, 0, analysis.stderr)
        before = output.read_bytes()
        result = json.loads(before)
        self.assertEqual(len(result["groups"]), 3)
        self.assertTrue(all(group["origin"] == "simulated" for group in result["groups"]))
        again = subprocess.run(command, capture_output=True, text=True, check=False)
        self.assertNotEqual(again.returncode, 0)
        self.assertEqual(output.read_bytes(), before)

    def test_invalid_cli_count_is_an_error(self):
        result = subprocess.run(
            [sys.executable, str(Path(test_platform.__file__)), "simulate", "--output", str(self.root / "bad.csv"), "--reads", "0"],
            capture_output=True, text=True, check=False,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.root / "bad.csv").exists())


if __name__ == "__main__":
    unittest.main()
