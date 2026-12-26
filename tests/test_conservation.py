import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
SCRIPT = PROJECT / "analyze_conservation.py"
PYTHON = sys.executable


class ConservationTests(unittest.TestCase):

    def run_analysis(self, alignment):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)

        (root / "five_protein_alignment.clustal").write_text(alignment)

        result = subprocess.run(
            [PYTHON, str(SCRIPT)],
            cwd=root,
            capture_output=True,
            text=True
        )
        return root, result

    def test_conservation_outputs_and_ties(self):
        alignment = """CLUSTAL O

WP_1 ACGT
WP_2 ATGT
WP_3 A-GT
WP_4 ACGT
WP_5 ATGT
"""
        root, result = self.run_analysis(alignment)

        self.assertEqual(result.returncode, 0, result.stderr)

        output = root / "results" / "conservation"
        with (output / "conservation_analysis.csv").open() as f:
            rows = list(csv.DictReader(f))

        self.assertEqual(len(rows), 4)
        self.assertEqual(rows[1]["consensus"], "C/T")
        self.assertEqual(rows[1]["consensus_tie"], "True")
        self.assertEqual(rows[1]["gap_count"], "1")
        self.assertTrue((output / "conservation_plot.png").exists())
        self.assertTrue((output / "conservation_summary.txt").exists())

    def test_rejects_unequal_alignment_lengths(self):
        alignment = """CLUSTAL O

WP_1 ACGT
WP_2 ACT
"""
        _, result = self.run_analysis(alignment)

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Alignment lengths do not match", result.stderr)

    def test_rejects_empty_alignment(self):
        _, result = self.run_analysis("CLUSTAL O\n\n")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("No protein sequences found", result.stderr)


if __name__ == "__main__":
    unittest.main()
