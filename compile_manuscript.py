"""
compile_manuscript.py
======================
Automated LaTeX compilation pipeline for a BibTeX-based manuscript.

PURPOSE
-------
Runs the standard three-pass pdflatex + bibtex compilation cycle needed to
resolve all cross-references and bibliography entries in a LaTeX document.
Useful for CI/CD or scripted reproducibility workflows.

USAGE
-----
    python compile_manuscript.py

    # Or with a custom filename:
    python compile_manuscript.py --file MyPaper.tex

REQUIREMENTS
------------
    pdflatex and bibtex must be on the system PATH (part of any TeX Live /
    MiKTeX installation).

OUTPUT
------
    Paper_V3_revised.pdf  (or the filename you specify)
    Prints pass-by-pass status and a final SUCCESS / ERROR summary.
"""

import subprocess
import argparse
import sys


def run(cmd, label):
    print(f"  [{label}] running: {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    fatal = any(kw in result.stdout for kw in ("Fatal error", "! Emergency stop"))
    if fatal:
        print(f"  [{label}] FATAL ERROR detected.")
        print(result.stdout[-2000:])
    else:
        print(f"  [{label}] done.")
    return result, fatal


def compile_manuscript(tex_file: str):
    base = tex_file.replace(".tex", "")
    print(f"\nCompiling: {tex_file}")
    print("=" * 50)

    _, f1 = run(["pdflatex", "-interaction=nonstopmode", tex_file], "Pass 1/pdflatex")
    _, f2 = run(["bibtex", base], "Pass 2/bibtex")
    _, f3 = run(["pdflatex", "-interaction=nonstopmode", tex_file], "Pass 3/pdflatex")
    result, f4 = run(["pdflatex", "-interaction=nonstopmode", tex_file], "Pass 4/pdflatex")

    print("=" * 50)
    if any([f1, f2, f3, f4]):
        print("RESULT: Compilation finished with ERRORS. Check the .log file.")
        sys.exit(1)
    else:
        print(f"RESULT: SUCCESS — {base}.pdf generated.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compile a LaTeX manuscript.")
    parser.add_argument(
        "--file", default="Paper_V3_revised.tex",
        help="Name of the .tex file to compile (default: Paper_V3_revised.tex)"
    )
    args = parser.parse_args()
    compile_manuscript(args.file)
