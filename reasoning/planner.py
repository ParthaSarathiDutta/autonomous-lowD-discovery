"""
LLM-optional planning module.
- If an LLM backend is configured, call it here.
- Otherwise, emit a deterministic heuristic plan.
All I/O is JSON-like dicts to keep it swappable.
"""
from __future__ import annotations
import json, copy, random
from typing import Dict, Any

def make_plan(cfg: Dict[str, Any], history_summary: Dict[str, Any] | None = None) -> Dict[str, Any]:
    # If use_llm is False or no backend, return a heuristic plan.
    # Heuristic: focus slightly more on buckled_group_V if heavy elements are present;
    # nudge exploration constant; suggest 2D safety checks.
    elements = set(cfg.get("elements", []))
    heavy = any(e in {"Bi","Sb","Te"} for e in elements)
    plan = {
        "hypotheses": [],
        "proposals": [],
        "optimizer_tweaks": {},
        "safety_checks": [
            "enforce_2d_vacuum",
            "apply_dipole_correction",
            "enable_soc_for_heavy_elements"
        ]
    }
    if heavy:
        plan["hypotheses"].append(
            {"rationale": "Heavy pnictogens with SOC may yield direct gaps under small compressive strain."}
        )
        plan["proposals"].append(
            {"prototype": "buckled_group_V", "hint_strain": -0.01, "hint_stack": "AA"}
        )
        plan["optimizer_tweaks"]["exploration_constant"] = 1.2
    else:
        plan["optimizer_tweaks"]["exploration_constant"] = cfg.get("optimizer", {}).get("exploration_constant", 1.4)

    # Slight novelty boost after first batch
    plan["optimizer_tweaks"]["novelty_weight"] = 0.1
    return plan
