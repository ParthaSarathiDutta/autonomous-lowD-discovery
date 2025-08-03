# Autonomous Discovery Agent for Low‑Dimensional Materials

This repository is a **GitHub‑ready scaffold** for an autonomous agent that discovers **0D/2D materials** with a tiered evaluation loop:
1) **Candidate generation** with continuous‑action MCTS (CASTING‑style).
2) **Fast screening** using ML potentials and property surrogates.
3) **Uncertainty‑aware promotion** to DFT tiers.
4) **Active learning** to refit potentials on‑the‑fly.
5) **Auto‑reports** of the top candidates.

> This starter kit is intentionally lightweight so you can extend it with your own simulators (LAMMPS/VASP), potentials (MACE/GAP), and datasets.

---

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate  # (Windows: .venv\Scripts\activate)
pip install -r requirements.txt

# Run a dry-run search (does not execute DFT/MD; creates dummy candidates & report)
python scripts/run_search.py --config config/run_2d_bandgap.yaml

# Rank & emit report
python scripts/analyze_results.py --db out/results.sqlite --out reports/example_report.md
```

- All heavy simulators are **abstracted behind interfaces** in `props/` and `potentials/`.  
- Replace the stubbed methods with your real hooks to LAMMPS/VASP/Phonopy/MACE/GAP/etc.

---

## Repo map

```
autonomous-lowD-discovery/
  config/                    # Run configs (YAML)
  search/                    # CASTING-style MCTS & 2D perturbations
  potentials/                # RL-Tersoff, GAP, MACE stubs + UQ
  props/                     # Relaxations, band gap, phonons, Tc proxy, ionic conductivity
  workflow/                  # Orchestration loop, active learning, promotion
  utils/                     # ASE builders, CIF I/O, simple DB, viz
  reports/                   # Report generator
  scripts/                   # CLI entry points
```

---

## Disclaimer
This code is a **template** with runnable stubs. Wire it to your compute stack to make a full research system.
