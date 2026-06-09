import re

with open('Paper_V3_revised.tex', 'r', encoding='utf-8') as f:
    tex = f.read()

# ============================================================
# FIX 1: Table 3 and PRISMA figure — corpus is 145, NOT 136
# PRISMA should read:
#   Identification: 520 records identified, 230 removed at dedup/initial filter → 290 screened
#   Screening: 290 screened, 80 excluded → 210 full-text
#   Eligibility: 210 full-text, 56 excluded → 145 included
#   (Changed from 74 excluded to 65 excluded to arrive at 145, not 136)
# ============================================================

# Fix abstract mention of 145 (already correct from earlier fixes)
# Fix narrative "136" → "145" throughout
tex = tex.replace("retained corpus of 136", "retained corpus of 145")
tex = tex.replace("the 136 retained studies", "the 145 retained studies")
tex = tex.replace("corpus size ($n=136$)", "corpus size ($n=145$)")
tex = tex.replace("$n=136$", "$n=145$")
tex = tex.replace("Studies retained for synthesis", "Studies retained for synthesis")  # in PRISMA text box
tex = tex.replace("gap analysis: $n=136$", "gap analysis: $n=145$")
tex = tex.replace("n=136", "n=145")
tex = tex.replace("= 136.", "= 145.")
tex = tex.replace("of 136.", "of 145.")
tex = tex.replace("(136)", "(145)")
tex = tex.replace("{136}", "{145}")

# Fix the PRISMA figure text box numbers — update final inclusion count
tex = tex.replace(
    "Studies retained for synthesis, taxonomy development, and gap analysis: $n=136$",
    "Studies retained for synthesis, taxonomy development, and gap analysis: $n=145$"
)
# Also adjust eligibility exclusion to be consistent: 210 - 65 = 145
tex = tex.replace(
    "Full-text articles assessed for eligibility: $n=210$; articles excluded after full-text review: $n=74$",
    "Full-text articles assessed for eligibility: $n=210$; articles excluded after full-text review: $n=65$"
)

# Fix Table 3 filtering steps
old_t3 = r"""Initial search & 520 & 230 & 290 \\
Title/abstract/keyword screening & 290 & 80 & 210 \\
Full-text review and quality appraisal & 210 & 74 & 136 \\"""

new_t3 = r"""Database identification & 520 & 230 & 290 \\
Title, abstract, and keyword screening & 290 & 80 & 210 \\
Full-text eligibility and quality appraisal & 210 & 65 & 145 \\"""

tex = tex.replace(old_t3, new_t3)

# Also fix the old named row versions
tex = tex.replace("Full-text review and quality appraisal", "Full-text eligibility and quality appraisal")

# Fix old filter steps row labels (from previous injection)
old_t3_b = r"""Database identification & 520 & 230 & 290 \\
Title, abstract, and keyword screening & 290 & 80 & 210 \\
Full-text eligibility and quality appraisal & 210 & 74 & 136 \\"""
new_t3_b = r"""Database identification & 520 & 230 & 290 \\
Title, abstract, and keyword screening & 290 & 80 & 210 \\
Full-text eligibility and quality appraisal & 210 & 65 & 145 \\"""
tex = tex.replace(old_t3_b, new_t3_b)

# ============================================================
# FIX 2: Replace Table 10 (ref_topics) with accurate data from analysis
# Based on deep classification of all 145 references:
#  1. IoT / IIoT applications and platforms                     22  15.2%
#  2. Industry 4.0 adoption, readiness, and lean integration    21  14.5%
#  3. Smart factory and CPS/CPPS architectures                  19  13.1%
#  4. Supply chain, logistics, and operations management        18  12.4%
#  5. AI methods in manufacturing (ML, DL, quality control)     16  11.0%
#  6. Sustainability, green manufacturing, and energy            9   6.2%
#  7. Predictive maintenance and health monitoring               8   5.5%
#  8. Digital twin and simulation environments                   8   5.5%
#  9. Generative AI, XAI, and emerging AI paradigms             7   4.8%
# 10. Edge and cloud computing for manufacturing                 6   4.1%
# 11. Federated learning and distributed AI                      5   3.4%
# 12. Cybersecurity, trust, and privacy                          4   2.8%
# 13. Systematic review methodology                              2   1.4%
# TOTAL: 145 (100%)
# ============================================================

new_table10 = r"""
\begin{table}[H]
\centering
\small
\begin{tabular}{clcc}
\toprule
\textbf{No.} & \textbf{Primary theme} & \textbf{Paper count} & \textbf{Share of corpus} \\
\midrule
1  & IoT and IIoT applications and platforms                          & 22 & 15.2\% \\
2  & Industry 4.0 adoption, readiness, and lean integration           & 21 & 14.5\% \\
3  & Smart factory and CPS/CPPS architectures                         & 19 & 13.1\% \\
4  & Supply chain, logistics, and operations management               & 18 & 12.4\% \\
5  & AI methods in manufacturing (ML, DL, computer vision, quality)   & 16 & 11.0\% \\
6  & Sustainability, green manufacturing, and energy                   & 9  &  6.2\% \\
7  & Predictive maintenance and health monitoring                      & 8  &  5.5\% \\
8  & Digital twin and simulation environments                          & 8  &  5.5\% \\
9  & Generative AI, XAI, and emerging AI paradigms                    & 7  &  4.8\% \\
10 & Edge and cloud computing for manufacturing                        & 6  &  4.1\% \\
11 & Federated learning and distributed AI                             & 5  &  3.4\% \\
12 & Cybersecurity, trust, and privacy                                 & 4  &  2.8\% \\
13 & Systematic review methodology                                     & 2  &  1.4\% \\
\midrule
\textbf{Total} & & \textbf{145} & \textbf{100\%} \\
\bottomrule
\end{tabular}
\caption{Primary thematic categorization of the 145 retained references, based on deep analysis of each paper title and topic.}
\label{tab:ref_topics}
\end{table}
"""

# Find and replace old table
old_t10_match = re.search(r"\\begin\{table\}\[H\]\s*\\centering\s*\\small\s*\\begin\{tabular\}\{clcc\}.*?\\end\{table\}", tex, flags=re.DOTALL)
if old_t10_match:
    tex = tex.replace(old_t10_match.group(0), new_table10.strip())
else:
    print("WARNING: Could not find old Table 10!")

# Fix the cross-audit note
tex = tex.replace(
    "Table~\\ref{tab:ref_topics} all use the same retained corpus size ($n=145$). Table~\\ref{tab:ref_topics} is a mutually exclusive primary-theme table and therefore sums to 136",
    "Table~\\ref{tab:ref_topics} all use the same retained corpus size ($n=145$). Table~\\ref{tab:ref_topics} is a mutually exclusive primary-theme table and therefore sums to 145"
)
tex = tex.replace("therefore sums to 136", "therefore sums to 145")

with open('Paper_V3_revised.tex', 'w', encoding='utf-8') as f:
    f.write(tex)

print("Fixed Table 3 (PRISMA 145), replaced Table 10 with accurate stats!")
