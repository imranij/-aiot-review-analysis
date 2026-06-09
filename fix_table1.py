import re

with open('Paper_V3_revised.tex', 'r', encoding='utf-8') as f:
    tex = f.read()

correct_table1 = r"""\begin{table}[H]
\centering
\caption{Positioning of our study against recent related review and survey papers.}
\label{tab:novelty_positioning}
\resizebox{\textwidth}{!}{
\begin{tabular}{@{}lllllll@{}}
\toprule
\textbf{Review Paper} & \textbf{Year} & \textbf{Scope} & \textbf{Methodology} & \textbf{Datasets} & \textbf{Research Gaps} & \textbf{Future Directions} \\ \midrule
Wang et al. \cite{wang2026survey} & 2026 & AIoT Convergence & Narrative Review & $\times$ & $\sim$ & $\sim$ \\
Zhang et al. \cite{zhang2026survey} & 2026 & Smart Agri \& IoT & Narrative Review & $\times$ & $\checkmark$ & $\sim$ \\
Kumar et al. \cite{kumar2026survey} & 2026 & GenAI \& Smart Mfg & SLR & $\times$ & $\sim$ & $\sim$ \\
Al-Fares et al. \cite{al-fares2024survey} & 2024 & IIoT \& Warehousing & SLR & $\times$ & $\times$ & $\sim$ \\
Ouyang et al. \cite{ouyang2022survey} & 2022 & Digital Twin \& FL & Narrative Review & $\times$ & $\checkmark$ & $\sim$ \\
Nguyen et al. \cite{nguyen2023survey} & 2023 & ML in IIoT & SLR & $\times$ & $\sim$ & $\sim$ \\
Silva et al. \cite{silva2024survey} & 2024 & AIoT Convergence & Narrative Review & $\times$ & $\times$ & $\sim$ \\
Ivanov et al. \cite{ivanov2026survey} & 2026 & IIoT \& SCADA & Narrative Review & $\times$ & $\sim$ & $\times$ \\
Gomez et al. \cite{gomez2022survey} & 2022 & Predictive Maintenance & Narrative Review & $\times$ & $\checkmark$ & $\times$ \\
Lee et al. \cite{lee2025survey} & 2025 & ML in IIoT & Narrative Review & $\times$ & $\sim$ & $\times$ \\
\midrule
\textbf{Our Review} & \textbf{2026} & \textbf{AI-IoT \& GenAI in Mfg} & \textbf{SLR \& Bibliometric} & \textbf{$\checkmark$} & \textbf{$\checkmark$} & \textbf{$\checkmark$} \\ \bottomrule
\end{tabular}
}
\vspace{1ex}
\raggedright
\small \textit{Legend:} \textbf{$\checkmark$} = Extensively Covered / Provided; \textbf{$\sim$} = Partially Covered; \textbf{$\times$} = Not Covered.
\end{table}"""

# Find current Table 1 in tex and replace it
t1_match = re.search(r"\\begin\{table\}[^}]*?\\caption\{Positioning of our study.*?\\end\{table\}", tex, re.DOTALL)
if t1_match:
    tex = tex.replace(t1_match.group(0), correct_table1)
else:
    print("Could not find Table 1 in tex!")

with open('Paper_V3_revised.tex', 'w', encoding='utf-8') as f:
    f.write(tex)

print("Applied perfect hardcoded Table 1!")
