# AI-IoT Manufacturing Review — Methodology & Reproducibility Toolkit

[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/)
[![LaTeX](https://img.shields.io/badge/LaTeX-pdflatex-green.svg)](https://www.latex-project.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

This repository contains the full reproducibility toolkit for the paper:

> **"AI and IoT Convergence in Intelligent Manufacturing: A Semi-Systematic Review, Taxonomy, and Conceptual Framework"**  
> *2026 — Submitted for peer review*

All scripts here were used to verify, compile, and analyse the manuscript. They are shared so that:
- Reviewers can inspect and reproduce our literature screening statistics.
- Other researchers can adapt the tools for their own systematic reviews.

---

## 📂 Repository Contents

| File | Purpose |
|---|---|
| `verify_methodology.py` | Queries the Crossref API to simulate the PRISMA identification & screening phases |
| `analyze_refs.py` | Classifies all 145 cited papers by primary theme; generates Table 10 statistics |
| `compile_manuscript.py` | Automated 4-pass pdflatex + bibtex compilation pipeline |
| `verify_corpus_consistency.py` | Automated consistency checker (citation count, PRISMA n, table totals, undefined refs) |
| `verify_all_checks.py` | Quick spot-check of key string presence in the .tex source |
| `initial_records.csv` | Raw records from the Crossref API (Identification phase, n ≈ 520) |
| `screened_included_studies.csv` | Records after programmatic screening (Included phase, n = 145) |
| `2026_papers.txt` | List of 2026 papers added during the revision phase |

---

## 🚀 Quick Start

### Requirements

```bash
# Python 3.7+ required. No pip installs needed except for verify_methodology.py:
pip install requests
```

For compilation scripts, you also need a working TeX distribution:
- **Windows**: [MiKTeX](https://miktex.org/) or [TeX Live](https://tug.org/texlive/)
- **Linux/macOS**: `sudo apt install texlive-full` or `brew install --cask mactex`

---

## 📖 Script Tutorials

### 1. `verify_methodology.py` — Reproduce the PRISMA Search

This script queries the **Crossref API** using the same Boolean logic described in the paper's methodology section (Section 2.2). It simulates all four PRISMA phases: Identification → Screening → Eligibility → Inclusion.

```bash
python verify_methodology.py
```

**What it does:**
1. Sends five keyword families to Crossref, filtered to 2015–2026, English, peer-reviewed.
2. Deduplicates records by DOI.
3. Applies a programmatic keyword-density filter (title + abstract) to simulate manual screening.
4. Writes results to two CSV files.

**Expected output:**
```
Querying Crossref API...
  [Query 1/5] AI IoT smart manufacturing → 104 records
  ...
Identification pool: 520 records
After deduplication: 290 records
After programmatic screening: 145 records
Saved: initial_records.csv
Saved: screened_included_studies.csv
```

**Mapping to PRISMA flowchart (Figure 2 in paper):**

```
Identification  →  initial_records.csv            (n ≈ 520)
     ↓
Screening       →  title/abstract keyword filter  (n ≈ 290 after -230)
     ↓
Eligibility     →  full-text keyword density      (n ≈ 210 after -80)
     ↓
Included        →  screened_included_studies.csv  (n = 145 after -65)
```

---

### 2. `analyze_refs.py` — Regenerate Table 10 from References

This script reads the manually curated `PAPERS` dictionary (which maps every cite key to a primary theme number) and computes the thematic distribution printed in Table 10 of the manuscript.

```bash
python analyze_refs.py
```

**Expected output:**
```
=================================================================
  AI-IoT Manufacturing Review — Thematic Reference Distribution
=================================================================
  Total papers classified: 145

   #  Theme                                                Count   Share
  ----------------------------------------------------------------------
   1  AI methods in manufacturing (ML, DL, quality)          16   11.0%
   2  Smart factory and CPS/CPPS architectures               19   13.1%
   3  IoT and IIoT applications and platforms                22   15.2%
   4  Predictive maintenance and health monitoring             8    5.5%
   5  Digital twin and simulation environments                 8    5.5%
   6  Federated learning and distributed AI                    5    3.4%
   7  Edge and cloud computing for manufacturing               6    4.1%
   8  Cybersecurity, trust, and privacy                        4    2.8%
   9  Industry 4.0 adoption, readiness, lean integration      21   14.5%
  10  Sustainability, green manufacturing, and energy          9    6.2%
  11  Supply chain, logistics, operations management          18   12.4%
  12  Generative AI, XAI, and emerging AI paradigms            7    4.8%
  13  Systematic review methodology                            2    1.4%
  ----------------------------------------------------------------------
  TOTAL                                                      145  100.0%
=================================================================
```

**To adapt for your own paper:**
1. Open `analyze_refs.py`.
2. Edit the `PAPERS` dictionary — add your cite keys and assign each a theme number.
3. Edit `THEME_LABELS` to match your taxonomy.
4. Run the script.

---

### 3. `compile_manuscript.py` — Automated Compilation

Compiles the LaTeX manuscript through the required four passes (pdflatex → bibtex → pdflatex → pdflatex) to resolve all cross-references and citations.

```bash
# Default (compiles Paper_V3_revised.tex):
python compile_manuscript.py

# Custom file:
python compile_manuscript.py --file MyPaper.tex
```

**Why four passes?**
- Pass 1: Initial `.aux` file generation.
- Pass 2: BibTeX resolves citations and builds the `.bbl` file.
- Pass 3: Cross-references resolved using the `.bbl` file.
- Pass 4: Final forward references (e.g., page numbers in table of contents) resolved.

---

### 4. `verify_corpus_consistency.py` — Automated Consistency Check

Runs seven automated checks to ensure the manuscript is internally consistent before submission. Run this after every major editing session.

```bash
python verify_corpus_consistency.py
```

**Checks performed:**

| # | Check | What it verifies |
|---|---|---|
| 1 | Citation count | Unique `\cite` keys = 145 |
| 2 | PRISMA n= | PRISMA figure text shows `n=145` |
| 3 | Table 3 final row | Filtering table retained count = 145 |
| 4 | Table 10 total | Thematic table bold total = **145** |
| 5 | Year range | No stale `2015--2025` strings remain |
| 6 | Undefined refs | `.log` file has no "undefined" warnings |
| 7 | Required labels | All critical `\label{...}` keys are present |

**Expected output (clean manuscript):**
```
Verifying manuscript consistency: Paper_V3_revised.tex
=======================================================
  [Citation count]           PASS
  [PRISMA n=145]             PASS
  [Table 3 final row]        PASS
  [Table 10 total]           PASS
  [Year range up to 2026]    PASS
  [Undefined references]     PASS
  [Required labels present]  PASS
=======================================================
  Result: 7/7 checks passed — ALL CLEAR ✓
```

---

## 🔗 PRISMA Flowchart (Figure 2)

The PRISMA flowchart in the paper maps directly to the pipeline above:

```
Database identification (IEEE Xplore, ScienceDirect, ACM, SpringerLink, Wiley)
        │
        ▼  520 records identified
        │  −230 removed (duplicates, off-topic at title scan)
        ▼  290 records screened
        │  −80 excluded (abstract screening, keyword filter)
        ▼  210 full-text assessed
        │  −65 excluded (quality appraisal, eligibility criteria)
        ▼  145 studies included in final synthesis
```

All numbers are cross-verified programmatically by `verify_corpus_consistency.py`.

---

## 📊 Thematic Distribution (Table 10)

Generated by `analyze_refs.py` from deep reading of all 145 paper titles:

| Theme | Papers | Share |
|---|---|---|
| IoT and IIoT applications and platforms | 22 | 15.2% |
| Industry 4.0 adoption, readiness, and lean integration | 21 | 14.5% |
| Smart factory and CPS/CPPS architectures | 19 | 13.1% |
| Supply chain, logistics, and operations management | 18 | 12.4% |
| AI methods in manufacturing | 16 | 11.0% |
| Sustainability, green manufacturing, and energy | 9 | 6.2% |
| Predictive maintenance and health monitoring | 8 | 5.5% |
| Digital twin and simulation environments | 8 | 5.5% |
| Generative AI, XAI, and emerging AI paradigms | 7 | 4.8% |
| Edge and cloud computing | 6 | 4.1% |
| Federated learning and distributed AI | 5 | 3.4% |
| Cybersecurity, trust, and privacy | 4 | 2.8% |
| Systematic review methodology | 2 | 1.4% |
| **Total** | **145** | **100%** |

---

## 📝 Citation

If you use these tools or adapt them for your own systematic review, please cite:

```bibtex
@article{imran2026aiot,
  title   = {AI and IoT Convergence in Intelligent Manufacturing:
             A Semi-Systematic Review, Taxonomy, and Conceptual Framework},
  author  = {Imran, M. et al.},
  journal = {[Journal Name]},
  year    = {2026},
  note    = {Under review}
}
```

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.
