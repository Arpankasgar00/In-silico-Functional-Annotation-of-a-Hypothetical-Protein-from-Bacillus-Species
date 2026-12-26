from pathlib import Path
import re

alignment = Path("five_protein_alignment.clustal")
sequences = {}

for line in alignment.read_text().splitlines():
    parts = line.split()
    if len(parts) >= 2 and parts[0].startswith("WP_"):
        sequences.setdefault(parts[0], "")
        sequences[parts[0]] += parts[1].upper()

print("\nCATALYTIC MOTIF INVESTIGATION")
print("=" * 55)

for accession, sequence in sequences.items():
    matches = list(re.finditer(r"HE..H", sequence))

    print(f"\n{accession}")

    if matches:
        for match in matches:
            print(
                f"Candidate HExxH motif: {match.group()} "
                f"| Positions: {match.start()+1}-{match.end()}"
            )
    else:
        print("No HExxH motif identified.")

