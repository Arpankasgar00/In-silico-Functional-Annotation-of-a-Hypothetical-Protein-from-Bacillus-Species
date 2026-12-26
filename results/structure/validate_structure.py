import shlex
from pathlib import Path

path = Path(__file__).parent / "homolog_structure.cif"
lines = path.read_text().splitlines()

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
        if row.get("_atom_site.group_PDB") != "ATOM":
            continue

        chain = row["_atom_site.label_asym_id"]
        number = row["_atom_site.label_seq_id"]
        residue = row["_atom_site.label_comp_id"]

        records[(chain, number)] = residue

mapping = {
    "ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C",
    "GLU":"E","GLN":"Q","GLY":"G","HIS":"H","ILE":"I",
    "LEU":"L","LYS":"K","MET":"M","PHE":"F","PRO":"P",
    "SER":"S","THR":"T","TRP":"W","TYR":"Y","VAL":"V"
}

for chain in sorted(set(k[0] for k in records)):
    residues = [records[k] for k in sorted(
        [k for k in records if k[0] == chain],
        key=lambda x: int(x[1])
    )]
    sequence = "".join(mapping.get(r, "X") for r in residues)

    print("\nChain:", chain)
    print("Residues:", len(sequence))
    print("Sequence:", sequence)
    print("Motif 210-214:", sequence[209:214])
    print("HExxH present:", sequence[209:214].startswith("HE") and sequence[213] == "H")
