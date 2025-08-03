
---

# **Autonomous Discovery Agent for Low-Dimensional Materials**

An **AI-driven scientific discovery framework** for autonomous exploration of **low-dimensional materials** (0D nanoclusters, 2D monolayers, vdW heterostructures).
This agent combines **search algorithms, machine-learning potentials, uncertainty-aware decision-making, and multi-fidelity simulation orchestration** to accelerate the discovery of novel materials with target properties.

---

## **Key Features**

* **Continuous-Action MCTS (CASTING-style)** for candidate generation in continuous compositional/structural spaces.
* **Multi-Objective Scoring** for balancing target property, thermodynamic stability, novelty, and uncertainty.
* **Tiered Evaluation Loop**:

  * **Tier-0:** Fast ML-potential relaxations & property surrogates.
  * **Tier-1:** Medium-fidelity DFT-lite calculations.
  * **Tier-2:** High-fidelity DFT/HSE06, phonons, and AIMD validation.
* **Active Learning** to refit ML potentials (e.g., MACE, GAP, RL-Tersoff) on-the-fly as new data is acquired.
* **Planner & Critic Reasoning Layer** (LLM-optional) for hypothesis generation, experiment prioritization, and human-readable reporting.
* **Automated Reporting**: Ranked candidates with structures, predicted properties, stability metrics, and decision rationale.

---

## **Getting Started**

### Installation

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Running a Demo Search

This will run a **dry-run** search (no actual DFT/MD jobs) to demonstrate the pipeline.

```bash
# Run the autonomous search loop
python scripts/run_search.py --config config/run_2d_bandgap.yaml

# Generate a ranked report of top candidates
python scripts/analyze_results.py --db out/results.sqlite --out reports/example_report.md
```

---

## **Repository Structure**

```
autonomous-lowD-discovery/
  config/         # YAML configs for different search objectives
  search/         # MCTS search + 2D structure perturbations
  potentials/     # RL-Tersoff, GAP, MACE fitting stubs + uncertainty estimation
  props/          # Property calculators (relaxations, band gap, phonons, Tc, conductivity)
  workflow/       # Orchestration, active learning, promotion logic
  utils/          # ASE/pymatgen builders, CIF I/O, DB, visualization helpers
  reasoning/      # Planner & Critic reasoning layer (LLM-optional)
  reports/        # Auto-generated Markdown/HTML reports
  scripts/        # CLI entry points for search & analysis
```

---

## **How It Works**

1. **Planning** – (Optional LLM) Proposes promising prototypes, dopants, strain/twist adjustments, and optimizer settings.
2. **Search** – Continuous-action MCTS explores structural variations and ranks candidates using surrogate property models.
3. **Screening** – Fast ML-potential relaxations filter down thousands of possibilities.
4. **Promotion** – High-scoring, low-uncertainty candidates are promoted to DFT tiers for higher-accuracy evaluation.
5. **Active Learning** – Newly computed DFT data is used to retrain ML potentials, improving search accuracy.
6. **Critique & Reporting** – (Optional LLM) Reviews results, flags potential issues, and suggests next experiments.

---

## **Disclaimer**

This is a **template** with runnable stubs for demonstration.
To use in production:

* Integrate **real simulation backends** (LAMMPS, VASP, Quantum ESPRESSO, Phonopy).
* Connect to **trained ML potentials** (MACE, GAP, SNAP, etc.).
* Replace surrogate scoring with **physics-based property predictors**.

---

## **Contributing**

Contributions are welcome!
You can:

* Add new **property calculators**.
* Implement more **search algorithms**.
* Connect to **external materials databases** (Materials Project, NOMAD, OQMD).
* Improve **reasoning layer** with advanced LLM planning/critique.

---
