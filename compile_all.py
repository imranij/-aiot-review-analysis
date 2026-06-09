import os
import subprocess

print("Running pdflatex 1...")
r1 = subprocess.run(['pdflatex', '-interaction=nonstopmode', 'Paper_V3_revised.tex'], capture_output=True, text=True)

print("Running bibtex...")
r2 = subprocess.run(['bibtex', 'Paper_V3_revised'], capture_output=True, text=True)

print("Running pdflatex 2...")
r3 = subprocess.run(['pdflatex', '-interaction=nonstopmode', 'Paper_V3_revised.tex'], capture_output=True, text=True)

print("Running pdflatex 3...")
r4 = subprocess.run(['pdflatex', '-interaction=nonstopmode', 'Paper_V3_revised.tex'], capture_output=True, text=True)

if "Fatal error" in r4.stdout or "Error" in r4.stdout:
    print("Errors found!")
else:
    print("Compilation successful!")
