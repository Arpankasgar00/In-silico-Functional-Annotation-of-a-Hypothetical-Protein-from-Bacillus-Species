import shlex
from pathlib import Path

lines = (Path(__file__).parent / "homolog_structure.cif").read_text().splitlines()
headers = []
values = []

for line in lines:
    if line.startswith("_atom_site."):
        headers.append(line.split()[0])
    elif line.startswith("ATOM ") and headers:
        try:
            row = dict(zip(headers, shlex.split(line)))
            value = row.get("_atom_site.B_iso_or_equiv")
            if value not in (None, ".", "?"):
                values.append(float(value))
        except Exception:
            pass

if values:
    print("Atoms analysed:", len(values))
    print("Minimum B-factor:", min(values))
    print("Maximum B-factor:", max(values))
    print("Mean B-factor:", round(sum(values)/len(values), 2))
    print("First 10 values:", values[:10])
else:
    print("No B-factor values found.")
