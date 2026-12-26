import shlex
import math
from pathlib import Path

path = Path(__file__).parent / "homolog_structure.cif"
lines = path.read_text().splitlines()

headers = []
atoms = []

for line in lines:
    if line.startswith("_atom_site."):
        headers.append(line.split()[0])
    elif line.startswith(("ATOM ", "HETATM")) and headers:
        try:
            row = dict(zip(headers, shlex.split(line)))
            atoms.append(row)
        except Exception:
            pass

def get_atoms(resnum, atom_names):
    return [
        a for a in atoms
        if a.get("_atom_site.label_seq_id") == str(resnum)
        and a.get("_atom_site.label_comp_id") == "HIS"
        and a.get("_atom_site.label_atom_id") in atom_names
    ]

def distance(a, b):
    xyz1 = [float(a[f"_atom_site.Cartn_{c}"]) for c in "xyz"]
    xyz2 = [float(b[f"_atom_site.Cartn_{c}"]) for c in "xyz"]
    return math.dist(xyz1, xyz2)

his210 = get_atoms(210, {"ND1", "NE2"})
his214 = get_atoms(214, {"ND1", "NE2"})

print("HIS210-HIS214 nitrogen distances:")
for a in his210:
    for b in his214:
        print(a["_atom_site.label_atom_id"], b["_atom_site.label_atom_id"],
              round(distance(a,b), 2), "angstrom")

metals = [
    a for a in atoms
    if a.get("_atom_site.type_symbol", "").upper() in {"ZN","MG","MN","FE","CO","NI"}
    and a.get("_atom_site.group_PDB") == "HETATM"
]

print("\nMetal atoms found:", len(metals))
for m in metals:
    print(m.get("_atom_site.type_symbol"), m.get("_atom_site.Cartn_x"),
          m.get("_atom_site.Cartn_y"), m.get("_atom_site.Cartn_z"))
