# In-silico Functional Annotation of a Hypothetical Bacillus Protein

## Overview

This project investigates the possible function of the 372-amino-acid protein WP_070145234.1, originally annotated as a hypothetical protein from *Bacillus* species.

The investigation combines protein sequence analysis, BLAST homology searches, multiple sequence alignment, conservation analysis, motif investigation, sequence feature predictions and preliminary structural examination.

The primary objective is to evaluate the available computational evidence for functional annotation while distinguishing sequence-based observations and computational predictions from experimentally established findings.

## Key Findings

- BLAST searches identified closely related *Bacillus* proteins annotated as recombinase family proteins.
- The top reported non-self hit, HHT7239960.1, showed 371 identical residues out of 372 (99.73% identity).
- A five-protein multiple sequence alignment showed 96.83% mean column consensus identity.
- 328 of 372 alignment positions (88.17%) were fully conserved.
- The HETAH sequence at positions 210–214, matching an HExxH pattern, was present in all five proteins.
- SignalP 6.0 predicted a Sec/SPII lipoprotein signal peptide spanning residues 1–20, with a predicted cleavage site between residues 20 and 21 (Pr = 0.9972) and a lipid-modified cysteine at position 21.
- The computationally generated structural model contains 372 residues and matches the target protein sequence.

These findings support a possible relationship between the target protein and recombinase-family proteins. However, sequence similarity and computational predictions alone cannot establish its exact biochemical function.

## Methods

1. Protein sequence and physicochemical analysis.
2. BLAST homology searches against the NCBI non-redundant protein database.
3. Multiple sequence alignment using Clustal Omega.
4. Conservation analysis using Python and Biopython.
5. Identification and comparison of conserved sequence motifs.
6. Signal peptide prediction using SignalP 6.0.
7. Preliminary examination of a computationally generated mmCIF structural model.
8. Examination of HExxH motif geometry, nearby residues and non-local contacts.

## Repository Structure

```text
.
├── Biopython project/
│   ├── data/
│   │   └── hypothetical_protein.fasta
│   ├── identification/
│   │   ├── annotation.py
│   │   ├── Conserved Regions.py
│   │   ├── evolutionary hints.py
│   │   └── Homologs.py
│   ├── scripts/
│   │   ├── 1_read_sequence.py
│   │   ├── 2_basic_stats.py
│   │   ├── 3_physiochemical.py
│   │   ├── 4_import_blast.py
│   │   └── 5_read_blastr_esult.py
│   ├── results/
│   │   ├── Amino acid composition.docx
│   │   ├── blast hits.docx
│   │   ├── blast_result.xml
│   │   ├── conservation regions.docx
│   │   ├── five_protein_conservation.csv
│   │   ├── five_protein_conservation_summary.txt
│   │   ├── Homologs.docx
│   │   └── Molecular Weight.docx
│   └── Biological Interpretation.docx
│
├── results/
│   ├── conservation/
│   │   ├── conservation_analysis.csv
│   │   ├── conservation_plot.png
│   │   └── conservation_summary.txt
│   ├── sequence_features/
│   │   └── SignalP_6.0/
│   │       ├── README.md
│   │       ├── prediction_results.txt
│   │       ├── output.json
│   │       ├── output.gff3
│   │       ├── region_output.gff3
│   │       ├── processed_entries.fasta
│   │       ├── output_all_results.zip
│   │       └── prediction plots (.png, .eps, .txt)
│   └── structure/
│       ├── target_model.cif
│       ├── protein_3d_viewer.html
│       ├── structural_analysis_report.txt
│       ├── validate_structure.py
│       ├── analyze_motif_geometry.py
│       ├── check_confidence.py
│       ├── motif_neighborhood.py
│       └── nonlocal_contacts.py
│
├── analyze_conservation.py
├── analyze_catalytic_motifs.py
├── five_proteins_for_alignment.fasta
├── five_protein_alignment.clustal
├── WP_070145234.fasta
├── requirements.txt
├── tests/
│   ├── test_conservation.py
│   └── test_structure_validation.py
└── README.md
```

## Reproducibility

The Python analyses were tested using Python 3.14.2. The required Python packages and versions are specified in `requirements.txt`.

### Python dependencies

```text
biopython==1.89
matplotlib==3.11.2
requests==2.34.2
```

### Setting up the environment

Run the following commands from the repository root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### Running the analyses

Run the following scripts from the repository root:

```powershell
python analyze_conservation.py
python analyze_catalytic_motifs.py
python results/structure/validate_structure.py
python results/structure/analyze_motif_geometry.py
python results/structure/motif_neighborhood.py
python results/structure/nonlocal_contacts.py
python results/structure/check_confidence.py
```

The commands above cover the main Python analyses. The original scripts under `Biopython project/` are retained as part of the earlier project work.

### Running tests

Run the test suite from the repository root:

```powershell
python -m unittest discover -s tests -v
```

The tests cover conservation outputs, consensus ties, gap counting, invalid alignments, and structural sequence validation, including deliberate sequence mismatches.

### External analyses

Some project results were obtained using external bioinformatics tools, databases and online services.

These include:

- NCBI BLAST for sequence similarity searches.
- Clustal Omega for multiple sequence alignment.
- SignalP 6.0 for signal peptide and lipoprotein signal classification.

Reproducing these analyses may require separate software installations, online submissions, database access and the original search parameters. The Python environment alone does not reproduce every external analysis.

## BLAST Search Details

The target protein sequence was searched against the NCBI non-redundant protein database (nr) using BLASTp.

The original BLAST XML output records the following parameters:

| Parameter | Value |
|---|---|
| Program | BLASTp |
| Version | 2.17.0+ |
| Database | NCBI nr |
| Query length | 372 amino acids |
| Substitution matrix | BLOSUM62 |
| Expect threshold | 10 |
| Gap opening cost | 11 |
| Gap extension cost | 1 |
| Low-complexity filtering | Disabled |
| Stored hits | 50 |

### Representative BLAST hits

The query's self-hit is excluded from this table.

| Accession | Annotation | Identity |
|---|---|---:|
| HHT7239960.1 | Recombinase family protein, *Bacillus cereus* | 371/372 (99.73%) |
| WP_215554513.1 | Recombinase family protein, *Bacillus mycoides* | 339/372 (91.13%) |
| WP_427283273.1 | Recombinase family protein, *Bacillus mycoides* | 337/372 (90.59%) |
| WP_452085438.1 | Recombinase family protein, *Bacillus cereus* | 337/372 (90.59%) |
| WP_390188453.1 | Recombinase family protein, *Bacillus mycoides* | 335/372 (90.05%) |
| WP_113938163.1 | Recombinase family protein, *Bacillus* (multispecies) | 336/372 (90.32%) |

All listed alignments span 372 residues.

The reported E-values were displayed as zero in the XML output. This is a rounded or underflowed display value, not a literal probability of zero.

The BLAST XML records the program version, database and search parameters but does not establish the search date.

These results provide strong sequence-based support for a recombinase-family association. They do not independently establish the exact biochemical function of the target protein.


## Conservation Analysis

The five-protein alignment contains 372 positions.

- Mean column consensus identity: 96.83%.
- Fully conserved positions: 328/372 (88.17%).
- Variable positions: 44.
- Positions with at least 80% consensus: 359/372 (96.51%).

Mean column consensus identity describes the average proportion of sequences matching the most frequent residue in each alignment column. It is not the same as mean pairwise sequence identity.

Two alignment positions contain tied consensus residues. These ties are represented explicitly rather than assigning an arbitrary consensus amino acid.

The alignment contains only five closely related proteins, so these conservation results should not be generalized to all *Bacillus* proteins.

## Structural Analysis

The supplied structural file is `results/structure/target_model.cif`.

The model contains 372 residues in chain A and matches the target protein sequence.

The HETAH motif at positions 210–214 was examined geometrically. No metal atoms were detected in the supplied model.

The structural file is labelled `FORGE-GENERATEDSTRUCTURE`. Its precise generation method and the meaning of its B-factor values remain unverified. These values are not interpreted as AlphaFold confidence scores or experimentally measured displacement parameters.

Some unusually short inter-residue distances were observed. Given the uncertain model provenance, these measurements should not be interpreted as validated structural interactions.

The structural analysis is preliminary and does not constitute independent structural validation.


## Limitations

- The multiple sequence alignment contains only five closely related proteins.
- High sequence similarity supports a recombinase-family association but does not establish exact biochemical activity.
- The HExxH motif alone does not establish metalloprotease activity or metal binding.
- SignalP 6.0 predictions are computational and require independent validation.
- Signal peptide cleavage and lipid modification have not been experimentally confirmed.
- The structural model's provenance and confidence interpretation are uncertain.
- Structural contacts and motif geometry require independent structural validation.
- No experimental functional validation has been performed.

## Conclusion

Sequence similarity provides the strongest evidence for a possible relationship between WP_070145234.1 and *Bacillus* recombinase-family proteins.

The conserved HExxH motif and predicted sequence features provide additional observations, but they do not independently establish catalytic activity or a metalloprotease function.

Further sequence analysis, independent structural validation and experimental investigation would be required to establish the protein's molecular function.

## Tools

- Python
- Biopython
- NCBI BLAST
- Clustal Omega
- SignalP 6.0
