import shlex
import sys
from pathlib import Path

script_dir = Path(__file__).resolve().parent
repo_dir = script_dir.parents[1]

structure_path = script_dir / "target_model.cif"
fasta_path = repo_dir / "WP_070145234.fasta"

def read_fasta(path):
    lines = path.read_text().splitlines()
    return "".join(
        line.strip().upper()
        for line in lines
        if line.strip() and not line.startswith(">")
    )

target_sequence = read_fasta(fasta_path)

lines = structure_path.read_text().splitlines()
headers = []
records = {}

for line in lines:
    if line.startswith("_atom_site."):
        headers.append(line.split()[0])
        continue

    if line.startswith("ATOM ") and headers:
        fields = shlex.split(line)

        if len(fields) < len(headers):
            continue

        row = dict(zip(headers, fields))

        chain = row["_atom_site.label_asym_id"]
        number = row["_atom_site.label_seq_id"]
        residue = row["_atom_site.label_comp_id"]

        records[(chain, number)] = residue

mapping = {
    "ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D",
    "CYS": "C", "GLU": "E", "GLN": "Q", "GLY": "G",
    "HIS": "H", "ILE": "I", "LEU": "L", "LYS": "K",
    "MET": "M", "PHE": "F", "PRO": "P", "SER": "S",
    "THR": "T", "TRP": "W", "TYR": "Y", "VAL": "V"
}

if not records:
    raise ValueError("No structure residues were extracted.")

all_passed = True

for chain in sorted(set(k[0] for k in records)):
    keys = sorted(
        [k for k in records if k[0] == chain],
        key=lambda x: int(x[1])
    )

    sequence = "".join(mapping.get(records[k], "X") for k in keys)

    match = sequence == target_sequence

    print(f"\nChain: {chain}")
    print(f"Structure length: {len(sequence)}")
    print(f"Target length: {len(target_sequence)}")
    print(f"Sequence match: {'PASS' if match else 'FAIL'}")
    print(f"HExxH motif: {sequence[209:214]}")

    if not match:
        all_passed = False

print("\nFINAL VALIDATION:", "PASS" if all_passed else "FAIL")

if not all_passed:
    sys.exit(1)