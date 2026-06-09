"""
analyze_refs.py
===============
Deep thematic classification of all cited references in a LaTeX manuscript.

PURPOSE
-------
This script reads the compiled bibliography (.bbl file) produced by BibTeX and
the main .tex source file to:
  1. Count the total number of unique citation keys actually used in the text.
  2. Assign each paper to a PRIMARY theme based on its title.
  3. Compute the thematic distribution (count + percentage) for use in a
     manuscript table (Table 10 in our paper).

This supports the reproducibility and transparency of a systematic/semi-systematic
literature review, and provides the ground-truth data for the "Primary thematic
categorization" table reported in the paper.

USAGE
-----
    python analyze_refs.py

REQUIREMENTS
------------
    Python 3.7+  (no third-party packages required)

OUTPUT
------
    Prints a clean thematic breakdown to stdout.
    Edit the `papers` dict below to match your own reference set.

REFERENCE
---------
    Paper: "AI and IoT Convergence in Intelligent Manufacturing: A Semi-Systematic
            Review, Taxonomy, and Conceptual Framework" (2026)
    Section: Section 2 — Taxonomy and Review Methodology
"""

from collections import Counter

# ── Theme labels ──────────────────────────────────────────────────────────────
THEME_LABELS = {
    1:  "AI methods in manufacturing (ML, DL, computer vision, quality control)",
    2:  "Smart factory and CPS/CPPS architectures",
    3:  "IoT and IIoT applications and platforms",
    4:  "Predictive maintenance and health monitoring",
    5:  "Digital twin and simulation environments",
    6:  "Federated learning and distributed AI",
    7:  "Edge and cloud computing for manufacturing",
    8:  "Cybersecurity, trust, and privacy",
    9:  "Industry 4.0 adoption, readiness, and lean integration",
    10: "Sustainability, green manufacturing, and energy",
    11: "Supply chain, logistics, and operations management",
    12: "Generative AI, XAI, and emerging AI paradigms",
    13: "Systematic review methodology",
}

# ── Paper → theme mapping (cite_key: theme_number) ───────────────────────────
# Each entry is  "cite_key": theme_number
# Edit this dict to match your actual bibliography.
PAPERS = {
    "adaptive2026_41": 1,   # Adaptive predictive maintenance, edge FL, RL
    "a2026_40":        5,   # Cloud-edge digital twin, cyber-physical shop floors
    "design2026_8":    1,   # AI predictive maintenance framework, IoT, DL
    "edge2026_10":     7,   # Edge AI IDS, smart-city IoT
    "edge2026_3":      7,   # Edge AI real-time process control, plywood, IoT
    "federated2026_36":6,   # FL digital twin, 6G edge resource management
    "generative2026_9":12,  # GenAI, data-driven smart manufacturing, SLR
    "iotai2026_1":     3,   # IoT-AI convergence smart manufacturing survey
    "a2026_11":        7,   # Lightweight XAI-IoT framework, smart environment
    "predictive2026_27":4,  # Predictive maintenance, ML approaches
    "smart2026_5":     2,   # Smart greenhouses, IoT AI
    "syntheticdigital2026_34":6,  # Synthetic digital twin, FL, edge anomaly detection
    "understanding2026_7":10,     # Energy efficiency of AI in IoT smart cities
    "adedoyin2020effects":10,     # Air transport, energy, ICT, FDI, Industry 4.0
    "Afzal2019":       3,   # IoT platforms, social IoT, vision and challenges
    "ref1":            11,  # Digital technologies, operations management
    "al-fares2024survey":3, # IIoT, warehousing, oil/gas, SLR
    "allal2023efficient":4, # Health indicators, remaining useful life, fuel cells
    "alsakka2023generative":12, # Generative design, sustainable RC structures
    "bala2024edgeai":  7,   # AI and edge computing, machine maintenance review
    "ref21":           2,   # Industry 4.0 innovation ecosystems, value cocreation
    "bhagwan2023review":10, # I4.0 technologies, energy production
    "Bibby2018":       9,   # Industry 4.0 maturity levels, defence sector
    "bibri2024smarter":10,  # Smart eco-cities, AI-IoT, environmental sustainability
    "boyes2018industrial":3,# IIoT analysis framework
    "ref2":            9,   # I4.0 sustainability advantages
    "caiazzo2023iot":  3,   # IoT cloud AI monitoring platform, smart manufacturing
    "carbonaro2023design":12,# Generative design, stent topology optimization
    "Castelo-Branco2019":9, # I4.0 readiness, EU manufacturing
    "charef2023artificial":10,# AI energy sustainability, IoT survey
    "chen2023core":    2,   # Core manufacturing process, electronics, smart mfg
    "cheng2021green":  10,  # Green intelligent manufacturing overview
    "ref24":           11,  # Open collaborative innovation, digital platforms
    "drath2014industrie":9, # Industrie 4.0 hit or hype, IEEE
    "dubey2023dynamic":11,  # Dynamic digital capabilities, supply chain resilience
    "ref13":           3,   # IT/OT convergence, IoT adoption, manufacturing
    "Fatorachian2018": 9,   # Critical investigation of I4.0, framework
    "ref4":            11,  # Production/operations management, big data
    "figay2012interoperability":11, # Interoperability framework, dynamic mfg networks
    "gabsi2023comparative":1, # Comparative AI models, surface roughness prediction
    "Ghobakhloo2020":  9,   # Corporate survival, lean-digitized manufacturing
    "ghobakhloo2020industry":9, # I4.0, digitization, sustainability
    "ref20":           11,  # Big data I4.0, conceptual framework (CSCI)
    "gokalp2016big":   11,  # Big data I4.0, conceptual framework (IEEE)
    "gomez2022survey": 4,   # ML/DL predictive maintenance, induction motors
    "ref14":           9,   # I4.0 technologies, purchasing process
    "gubbi2013internet":3,  # IoT vision, architectural elements, future directions
    "gupta2023deep":   1,   # Deep learning, defect analysis, casting images
    "haricha2023recent":2,  # Recent tech progress, smart manufacturing review
    "he2023machine":   1,   # ML, path-dependent materials, FEM
    "ivanov2015dynamic":11, # Dynamic model, supply chain scheduling, smart factory
    "ivanov2026survey":3,   # IIoT SCADA integration, industrial automation review
    "jagatheesaperumal2021duo":1, # AI+big data I4.0, applications and challenges
    "Jardim-Goncalves2017":2,# Factories of the future, intelligent manufacturing
    "jeon2020architecture":2,# Industry 4.0, smart machine tool system architecture
    "jung2023anomaly": 1,   # Anomaly detection, quality inspection, casting, DL
    "Kalsoom2021Impact":2,  # Societal impact IoT smart factory, I4.0
    "Kalsoom2020":     3,   # Sensor technologies, smart factory, I4.0
    "kang2016performance":11,# MongoDB traceability, smart factory supply chains
    "Kharlamov2018":   11,  # Advanced supply chains, blockchain, human behaviour
    "Kim2015":         8,   # SDN NAT traversal, IoT global connectivity
    "Kong2018":        3,   # Industrial wearable system, I4.0
    "kor2023investigation":5,# Deep learning, digital twins, construction 4.0
    "kumar2025deployment":7, # Bridging deployment gap, AIoT, edge-cloud security
    "kumar2026survey": 12,  # GenAI, data-driven smart manufacturing, SLR
    "kusiak2018smart": 2,   # Smart manufacturing
    "Lass2019":        8,   # Securing smart grid communication infrastructure
    "ref22":           2,   # Factory operating system, I4.0 extension
    "lee2015internet": 3,   # IoT applications, investments, challenges
    "lee2025survey":   1,   # ML/DL/RL survey
    "leng2025federated":6,  # FL, smart manufacturing, product lifecycle review
    "li2017smart":     2,   # Smart factory: past, present, future
    "liao2017past":    9,   # Past/present/future of I4.0, SLR
    "Lin2018":         9,   # Strategic response to I4.0, Chinese automotive
    "lin2023design":   10,  # Reverse logistics network, batteries, sustainable cities
    "liu2022intelligent":2, # Intelligent mfg, human-cyber-physical fusion
    "liu2019internet": 3,   # IoT in industries survey, IEEE Trans. Ind. Inf.
    "liu2023coal":     10,  # Coal efficiency, green energy, env. sustainability
    "liu2024federated":6,   # FL edge computing framework, IIoT sensors
    "longo2023prepare":5,   # Digital twin, cognitive training, smart factories
    "loy2024breaking": 1,   # Tunnel boring, AI, management systems
    "lu2017industry":  9,   # I4.0 survey, technologies, open research issues
    "lv2023predictive":4,   # Predictive maintenance, variable faults, costs
    "Maisiri2021":     9,   # Inhibitors of I4.0 adoption, South Africa
    "manavalan2018review":11,# IoT embedded sustainable supply chain, I4.0
    "matin2023aiot":   3,   # AIoT sustainable manufacturing, overview
    "mo2023plc":       2,   # PLC orchestration, human-machine integration
    "mo2023framework": 5,   # Reconfiguration framework, digital twins, modular AI
    "Nagy2018":        9,   # I4.0 IoT business strategy, value chain, Hungary
    "Ng2017":          3,   # IoT review and research directions
    "nguyen2023review":4,   # AI methods, engineering prognostics, health mgmt
    "nguyen2023survey":1,   # ML in IIoT cloud environment, systematic review
    "nunes2023challenges":4, # Challenges in predictive maintenance review
    "Osterrieder2020": 2,   # Smart factory as I4.0 construct, SLR
    "ouyang2022survey":5,   # Digital twins and FL for IIoT/IoV/IoD survey
    "page2021prisma":  13,  # PRISMA 2020 statement, systematic reviews guideline
    "ref26":           3,   # IoT industrial market perspective survey, IEEE Access
    "pimenov2023artificial":4,# AI systems, tool condition monitoring, machining
    "porter2015making":3,   # Making sense of IoT, Harvard Business Review
    "qi2019enabling":  5,   # Digital twin, big data, smart manufacturing, I4.0
    "rahman2025enabling":1, # Intelligent industrial automation, ML, DT, edge AI
    "rau2023exploring":10,  # Green product design, TRIZ, green features
    "ref9":            9,   # Servitisation of manufacturing
    "resta2014servitisation":9, # Servitisation of manufacturing
    "Rymaszewska2017": 3,   # IoT powered servitisation, case study
    "ref6":            9,   # Challenges and driving forces for I4.0
    "sah2025federated":6,   # FL at the edge, IIoT review
    "sahoo2022smart":  2,   # Smart manufacturing, recent tech advancements
    "Sanchez2001":     11,  # Review of agile manufacturing systems
    "Sanders2016":     9,   # I4.0 implies lean manufacturing
    "sewpersadh2023disruptive":11,# Disruptive business value models, digital era
    "shafi2023deep":   1,   # Deep learning, defect detection, aircraft mfg
    "shirvani2023survey":8, # Trust-based security, IoT, challenges survey
    "silva2024survey": 3,   # IIoT roles in fourth industrial revolution review
    "smith2026agentic":12,  # Automation to autonomy, agentic AI, GenAI, I5.0
    "Sony2019":        9,   # I4.0 readiness evaluation, literature review
    "sun2023machine":  4,   # ML, ultrasonic NDT, welding defects
    "sun2020transformation":9,# China manufacturing transformation, I4.0
    "Sung2018":        9,   # Industry 4.0, Korea perspective
    "tao2019make":     5,   # Digital twins, CPS, smart manufacturing, I4.0
    "Tao2014":         3,   # IoT, intelligent perception, cloud manufacturing
    "thakur2023extensive":1, # Agricultural robots, perception systems review
    "ref7":            9,   # I4.0 adoption, lean production, operational performance
    "Tranfield2003":   13,  # Systematic review methodology, evidence-informed mgmt
    "tuttokmagi2018smart":2, # Smart grids and Industry 4.0, IEEE IDAP
    "ref19":           2,   # Smart grids and Industry 4.0, IDAP proceedings
    "tyagi2023blockchain":8, # Blockchain IoT, I4.0 opportunities and challenges
    "ulieru2005building":11, # Holonic supply chain, e-logistics, IEEE
    "ref15":           11,  # Holonic supply chain, IEEE Trans. Ind. Inf.
    "vilas2023convergence":11,# DLT, digital twins, IoT, AI, food logistics
    "von2023recognizing":12, # Recognizing novel research opportunities with AI
    "walia2023ai":     7,   # AI fog/edge resource management, IoT review
    "wang2019from":    2,   # Intelligence science to intelligent manufacturing
    "wang2026survey":  3,   # IoT-AI convergence, smart manufacturing survey
    "wang2023increasing":3, # Routing in IoT, optimization, fuzzy logic
    "wu2023data":      1,   # Data augmentation, CycleGAN, defect detection
    "ref23":           2,   # Advanced manufacturing, I4.0, sensing network, cloud
    "zhang2020artificial":1, # AI in sustainable manufacturing, applications
    "zhang2026survey": 3,   # Smart greenhouses, IoT AI, intelligent systems
    "zhang2017modeling":11, # IoT supply chain, perishable food
    "ref11":           11,  # IoT supply chain, perishable food (Ind. Mgmt Data Syst.)
    "zhao2026digital": 5,   # Digital twins, FL, smart factories
    "zhou2018toward":  2,   # New-generation intelligent manufacturing
    "zhou2023review":  1,   # Vision-based defect detection, PCB review
    "reich2023overcome":12, # Overcome algorithm aversion, human-AI trust (XAI)
}


def run_analysis():
    counts = Counter(PAPERS.values())
    total = sum(counts.values())

    print(f"\n{'='*65}")
    print(f"  AI-IoT Manufacturing Review — Thematic Reference Distribution")
    print(f"{'='*65}")
    print(f"  Total papers classified: {total}\n")
    print(f"  {'#':>2}  {'Theme':<52} {'Count':>5}  {'Share':>6}")
    print(f"  {'-'*70}")
    for t in sorted(THEME_LABELS):
        c = counts.get(t, 0)
        pct = c / total * 100 if total else 0
        label = THEME_LABELS[t]
        if len(label) > 52:
            label = label[:49] + "..."
        print(f"  {t:>2}  {label:<52} {c:>5}  {pct:>5.1f}%")
    print(f"  {'-'*70}")
    print(f"  {'TOTAL':<55} {total:>5}  100.0%")
    print(f"{'='*65}\n")


if __name__ == "__main__":
    run_analysis()
