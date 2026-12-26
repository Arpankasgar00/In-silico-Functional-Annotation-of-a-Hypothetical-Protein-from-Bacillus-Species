# In-silico Functional Annotation of a Hypothetical Bacillus Protein

## Overview
This project investigates the possible function of the 372-amino-acid protein WP_070145234.1 using sequence analysis, BLAST, multiple sequence alignment, conservation analysis, motif searches and preliminary structural examination.

## Key Findings
- BLAST identified closely related Bacillus proteins annotated as recombinase family proteins.
- Five-protein alignment showed 96.83% mean column consensus identity.
- 328 of 372 positions (88.17%) were fully conserved.
- HETAH (positions 210-214), an HExxH motif, was found in all five sequences.
- Phobius predicted an N-terminal signal peptide at residues 1-24.

These findings support a possible recombinase-family association but do not establish the exact biochemical function.

## Methods
1. Protein sequence and physicochemical analysis.
2. BLAST homology search against NCBI nr.
3. Clustal Omega multiple sequence alignment.
4. Conservation analysis using Python.
5. Conserved motif identification.
6. InterProScan domain and signal peptide predictions.
7. Preliminary examination of a computationally generated mmCIF model.

## Repository Structure

```
.
├── Biopython project/
│   ├── data/          # Input protein sequence
│   └── results/       # Original analysis outputs
├── results/
│   ├── conservation/  # Conservation analysis results
│   └── structure/     # Structural analysis scripts and outputs
├── analyze_conservation.py
├── analyze_catalytic_motifs.py
├── five_proteins_for_alignment.fasta
├── five_protein_alignment.clustal
├── WP_070145234.fasta
└── README.md
```

## Reproducibility

The analysis scripts were developed in Python. Some analyses also require external bioinformatics tools and online databases, including NCBI BLAST, Clustal Omega, Phobius and InterProScan.

Run the Python scripts from the repository root using a compatible Python environment. External analyses may require separate installation, database access or web-server submission.

## Reproducibility

The analysis scripts were developed in Python. Some analyses also require external bioinformatics tools and online databases, including NCBI BLAST, Clustal Omega, Phobius and InterProScan.

Run the Python scripts from the repository root using a compatible Python environment. External analyses may require separate installation, database access or web-server submission.

## Structural Analysis
The model contains 372 residues and matches the target sequence. The HETAH motif geometry was examined, and no metal atoms were detected.

The file is labelled FORGE-GENERATEDSTRUCTURE. Its precise generation method and the meaning of its B-factor values remain unverified. These values are not assumed to represent AlphaFold confidence scores.

## Limitations
- The alignment contains only five proteins.
- HExxH alone does not establish metalloprotease activity.
- Signal peptide and domain predictions require validation.
- The structural model's provenance and confidence interpretation are uncertain.
- No experimental functional validation has been performed.

## Conclusion
Sequence similarity supports a possible relationship between WP_070145234.1 and Bacillus recombinase-family proteins. Further analysis and experimental validation are required to establish its molecular function.

## Tools
Python, Biopython, NCBI BLAST, Clustal Omega, InterProScan, Phobius, PROSITE and SUPERFAMILY.
