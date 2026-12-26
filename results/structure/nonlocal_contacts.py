import shlex, math
from pathlib import Path

lines = (Path(__file__).parent / "homolog_structure.cif").read_text().splitlines()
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

motif = [a for a in atoms if a.get("_atom_site.label_seq_id") in
         {"210","211","212","213","214"}]

contacts = {}

for a in atoms:
    n = int(a["_atom_site.label_seq_id"])
    if 207 <= n <= 217:
        continue

    key = (n, a["_atom_site.label_comp_id"])
    d = min(math.dist(xyz(a), xyz(m)) for m in motif)

    contacts[key] = min(contacts.get(key, float("inf")), d)

print("Non-local contacts within 5 Angstrom")
print("-------------------------------------")

for (n, aa), d in sorted(contacts.items(), key=lambda x:x[1]):
    if d <= 5:
        print(f"{n:4} {aa:3} {d:.2f} A")

