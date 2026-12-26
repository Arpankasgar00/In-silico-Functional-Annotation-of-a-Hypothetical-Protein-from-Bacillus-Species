import shlex, math
from pathlib import Path

path = Path(__file__).parent / "homolog_structure.cif"
lines = path.read_text().splitlines()

headers, atoms = [], []

for line in lines:
    if line.startswith("_atom_site."):
        headers.append(line.split()[0])
    elif line.startswith("ATOM ") and headers:
        try:
            a = dict(zip(headers, shlex.split(line)))
            if a.get("_atom_site.type_symbol","").upper() not in {"H","D"}:
                atoms.append(a)
        except Exception:
            pass

def xyz(a):
    return tuple(float(a[f"_atom_site.Cartn_{c}"]) for c in "xyz")

motif = [a for a in atoms
         if a.get("_atom_site.label_asym_id") == "A"
         and a.get("_atom_site.label_seq_id") in {"210","211","212","213","214"}]

neighbors = {}

for a in atoms:
    if a.get("_atom_site.label_asym_id") != "A":
        continue
    resnum = int(a["_atom_site.label_seq_id"])
    if 210 <= resnum <= 214:
        continue

    key = (resnum, a["_atom_site.label_comp_id"])
    d = min(math.dist(xyz(a), xyz(m)) for m in motif)

    if key not in neighbors or d < neighbors[key]:
        neighbors[key] = d

print("Residues surrounding HExxH motif")
print("Residue | Amino acid | Minimum distance (A)")
print("-" * 45)

for (num, name), d in sorted(neighbors.items(), key=lambda x:x[1]):
    if d <= 8:
        print(f"{num:7} | {name:10} | {d:.2f}")

