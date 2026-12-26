from pathlib import Path
from collections import Counter
import csv
import math
import matplotlib.pyplot as plt

source = Path("five_protein_alignment.clustal")
out = Path("results/conservation")
out.mkdir(parents=True, exist_ok=True)

sequences = {}

for line in source.read_text().splitlines():
    parts = line.split()
    if len(parts) >= 2 and parts[0].startswith("WP_"):
        sequences.setdefault(parts[0], "")
        sequences[parts[0]] += parts[1].upper()

if not sequences:
    raise ValueError("No protein sequences found.")

lengths = {len(s) for s in sequences.values()}
if len(lengths) != 1:
    raise ValueError("Alignment lengths do not match.")

rows = []

for i in range(lengths.pop()):
    residues = [s[i] for s in sequences.values()]
    valid = [r for r in residues if r != "-"]
    counts = Counter(valid)

    if not counts:
        continue

    count = max(counts.values())
    consensus_residues = sorted(
        residue for residue, n in counts.items() if n == count
    )
    consensus = "/".join(consensus_residues)
    identity = count / len(valid) * 100

    entropy = -sum(
        (n / len(valid)) * math.log2(n / len(valid))
        for n in counts.values()
    )

    rows.append({
        "position": i + 1,
        "consensus": consensus,
        "consensus_tie": len(consensus_residues) > 1,
        "identity_percent": round(identity, 2),
        "entropy_bits": round(entropy, 4),
        "gap_count": len(residues) - len(valid),
        "residues": "/".join(residues)
    })

with (out / "conservation_analysis.csv").open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

scores = [r["identity_percent"] for r in rows]
fully = [r["position"] for r in rows if r["identity_percent"] == 100]
variable = [r["position"] for r in rows if r["identity_percent"] < 100]
tied = [r["position"] for r in rows if r["consensus_tie"]]

summary = f"""PROTEIN CONSERVATION ANALYSIS
================================
Sequences: {len(sequences)}
Alignment positions: {len(rows)}
Mean column consensus identity: {sum(scores)/len(scores):.2f}%
Fully conserved positions: {len(fully)}
Variable positions: {len(variable)}
Positions with tied consensus: {len(tied)}

Tied consensus positions:
{tied}

Fully conserved positions:
{fully}

Variable positions:
{variable}
"""

(out / "conservation_summary.txt").write_text(summary)

plt.figure(figsize=(14, 5))
plt.plot([r["position"] for r in rows], scores)
plt.xlabel("Alignment Position")
plt.ylabel("Column Consensus Identity (%)")
plt.title("Five-Protein Conservation Profile")
plt.ylim(0, 105)
plt.tight_layout()
plt.savefig(out / "conservation_plot.png", dpi=300)
plt.close()

print(summary)
print("All three analysis files generated successfully.")