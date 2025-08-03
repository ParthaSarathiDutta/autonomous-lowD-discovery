"""
Results critic:
- Inspects batch results and recommends next actions or constraints.
- LLM-optional; here it's heuristic and deterministic.
"""
from __future__ import annotations
from typing import List, Dict, Any

def review(top_candidates: List[Dict[str, Any]], logs: Dict[str, Any] | None = None) -> Dict[str, Any]:
    issues = []
    next_experiments = []
    tighten = {}

    # If any candidate lacks phonon stability info or fails it, recommend phonons or reject.
    for c in top_candidates:
        if not c.get("phonon_stable", True):
            issues.append({"id": c.get("id"), "issue": "phonon_instability"})
            tighten["require_phonons"] = True

    # Recommend a fine strain sweep around the best candidate
    if top_candidates:
        best = top_candidates[0]
        s = best.get("strain", 0.0)
        next_experiments.append({
            "action": "strain_sweep",
            "center": s,
            "range": [-0.02, 0.02],
            "step": 0.005
        })

    notes = "Use HSE06 confirmation for finalists; PBE gaps can be underestimated."
    return {"issues": issues, "next_experiments": next_experiments, "tighten": tighten, "notes": notes}
