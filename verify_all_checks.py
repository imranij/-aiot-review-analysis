tex = open('Paper_V3_revised.tex', encoding='utf-8').read()
checks = [
    ("Table3 new caption", "Numerical summary of the PRISMA-inspired"),
    ("Table 9 narrative fixed (41 papers)", "Within the retained corpus of 136 studies, 41 papers"),
    ("Table 5 intro text", "To ensure transparency and reproducibility in our literature search"),
    ("Table 6 intro text", "Defining clear boundaries is essential"),
    ("Table 8 intro text", "Beyond inclusion and exclusion, each retained study was appraised"),
    ("RQ table in text", "Table~\\ref{tab:research-questions}"),
    ("No 2015--2025 left", "2015--2025" not in tex),
]
for k, v in checks:
    if isinstance(v, bool):
        status = "PASS" if v else "FAIL - still present"
    else:
        status = "FOUND" if v in tex else "MISSING"
    print(f"{k}: {status}")
