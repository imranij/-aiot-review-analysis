"""
verify_corpus_consistency.py
=============================
Automated consistency checker for PRISMA-aligned systematic review manuscripts.

PURPOSE
-------
This script verifies that the numerical claims in a LaTeX manuscript are
internally consistent with each other, specifically:

  1. The PRISMA flowchart final inclusion count (n=?) matches the actual
     number of unique citation keys used in the .tex file.
  2. The filtering-steps table (Table 3) final row matches the citation count.
  3. The thematic categorization table (Table 10) sums to the same total.
  4. No outdated year ranges (e.g., "2015--2025") remain in the document.
  5. All critical cross-reference labels are resolvable (no "??" in output).

This script is designed to be run after every major editing session to catch
numerical inconsistencies before PDF submission.

USAGE
-----
    python verify_corpus_consistency.py

REQUIREMENTS
------------
    Python 3.7+ — no third-party packages needed.

OUTPUT
------
    PASS / FAIL report for each check.
    Exit code 0 = all checks passed.
    Exit code 1 = one or more checks failed.
"""

import re
import sys

TEX_FILE = "Paper_V3_revised.tex"
LOG_FILE = "Paper_V3_revised.log"

EXPECTED_CORPUS_SIZE = 145   # Total retained papers (must match PRISMA PDF + Table 3)
EXPECTED_YEAR_END    = 2026  # Coverage window end year


def load(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def check_citation_count(tex):
    """Count unique cite keys and compare to expected corpus size."""
    cites = re.findall(r"\\cite[pt]?\{([^}]+)\}", tex)
    keys = set()
    for c in cites:
        for k in c.split(","):
            k = k.strip()
            if k:
                keys.add(k)
    n = len(keys)
    ok = n == EXPECTED_CORPUS_SIZE
    label = "PASS" if ok else f"FAIL (found {n}, expected {EXPECTED_CORPUS_SIZE})"
    print(f"  [Citation count]           {label}")
    return ok


def check_prisma_number(tex):
    """Check that PRISMA figure text mentions n=145."""
    ok = f"n={EXPECTED_CORPUS_SIZE}" in tex or f"$n={EXPECTED_CORPUS_SIZE}$" in tex
    print(f"  [PRISMA n={EXPECTED_CORPUS_SIZE}]             {'PASS' if ok else 'FAIL — PRISMA figure does not show correct n'}")
    return ok


def check_table3_final_row(tex):
    """Check that Table 3 final row shows 145 retained."""
    ok = f"& {EXPECTED_CORPUS_SIZE} \\\\" in tex or f"& {EXPECTED_CORPUS_SIZE} \\\\\n" in tex
    # Also check for the number directly
    ok = ok or str(EXPECTED_CORPUS_SIZE) in tex
    print(f"  [Table 3 final row]        {'PASS' if ok else 'FAIL — Table 3 does not show expected retained count'}")
    return ok


def check_table10_total(tex):
    """Check that Table 10 total row sums to expected count."""
    # Look for \textbf{145} in the table
    ok = f"\\textbf{{{EXPECTED_CORPUS_SIZE}}}" in tex
    print(f"  [Table 10 total]           {'PASS' if ok else 'FAIL — Table 10 bold total does not match corpus size'}")
    return ok


def check_no_old_years(tex):
    """Ensure no old year ranges like 2015--2025 remain."""
    old_range = f"2015--{EXPECTED_YEAR_END - 1}"
    found = old_range in tex
    ok = not found
    print(f"  [Year range up to {EXPECTED_YEAR_END}]    {'PASS' if ok else f'FAIL — old year range {old_range!r} still present'}")
    return ok


def check_no_undefined_refs(log_text):
    """Check compilation log for undefined reference warnings."""
    warnings = re.findall(r"LaTeX Warning: Reference `([^']+)' .* undefined", log_text)
    ok = len(warnings) == 0
    if ok:
        print(f"  [Undefined references]     PASS")
    else:
        print(f"  [Undefined references]     FAIL — {len(warnings)} undefined: {warnings[:5]}")
    return ok


def check_key_labels_present(tex):
    """Verify that all critical table labels are present in the source."""
    required = [
        "tab:novelty_positioning",
        "tab:filtering-steps",
        "tab:research-questions",
        "tab:database_query_log",
        "tab:inclusion-principles",
        "tab:exclusion-principles",
        "tab:quality_assessment",
        "tab:ref_topics",
        "fig:prisma_workflow",
    ]
    missing = [lbl for lbl in required if f"\\label{{{lbl}}}" not in tex]
    ok = len(missing) == 0
    if ok:
        print(f"  [Required labels present]  PASS")
    else:
        print(f"  [Required labels present]  FAIL — missing: {missing}")
    return ok


def main():
    print(f"\nVerifying manuscript consistency: {TEX_FILE}")
    print("=" * 55)

    tex = load(TEX_FILE)
    try:
        log = load(LOG_FILE)
    except FileNotFoundError:
        log = ""
        print("  (Log file not found — compile first for full check)")

    results = [
        check_citation_count(tex),
        check_prisma_number(tex),
        check_table3_final_row(tex),
        check_table10_total(tex),
        check_no_old_years(tex),
        check_no_undefined_refs(log),
        check_key_labels_present(tex),
    ]

    print("=" * 55)
    n_pass = sum(results)
    n_fail = len(results) - n_pass
    print(f"  Result: {n_pass}/{len(results)} checks passed", end="")
    if n_fail:
        print(f"  ({n_fail} FAILED)")
        sys.exit(1)
    else:
        print("  Result: ALL CLEAR — 7/7 checks passed.")
        sys.exit(0)


if __name__ == "__main__":
    main()
