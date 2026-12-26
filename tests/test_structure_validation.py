import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
SCRIPT = PROJECT / "results" / "structure" / "validate_structure.py"
STRUCTURE = PROJECT / "results" / "structure" / "target_model.cif"
FASTA = PROJECT / "WP_070145234.fasta"


class StructureValidationTests(unittest.TestCase):

    def run_validation(self, mutate_fasta=False):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)

        structure_dir = root / "results" / "structure"
        structure_dir.mkdir(parents=True)

        shutil.copy(SCRIPT, structure_dir / "validate_structure.py")
        shutil.copy(STRUCTURE, structure_dir / "target_model.cif")
        shutil.copy(FASTA, root / "WP_070145234.fasta")

        if mutate_fasta:
            lines = (root / "WP_070145234.fasta").read_text().splitlines()
            sequence = "".join(line.strip() for line in lines if not line.startswith(">"))
            replacement = "A" if sequence[0] != "A" else "C"
            sequence = replacement + sequence[1:]
            (root / "WP_070145234.fasta").write_text(
                lines[0] + "\n" + sequence + "\n"
            )

        return subprocess.run(
            [str(Path(__import__("sys").executable)),
             str(structure_dir / "validate_structure.py")],
            capture_output=True,
            text=True
        )

    def test_matching_structure_passes(self):
        result = self.run_validation()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Sequence match: PASS", result.stdout)
        self.assertIn("FINAL VALIDATION: PASS", result.stdout)

    def test_mismatched_sequence_fails(self):
        result = self.run_validation(mutate_fasta=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Sequence match: FAIL", result.stdout)
        self.assertIn("FINAL VALIDATION: FAIL", result.stdout)


if __name__ == "__main__":
    unittest.main()
