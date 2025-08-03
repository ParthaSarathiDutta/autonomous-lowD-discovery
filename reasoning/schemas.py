"""
JSON-schema-like docs (comments) for planner/critic I/O.
Not enforced; kept for clarity and for future validation.
"""
PLANNER_INPUT = {
    "objective": {"property": "bandgap", "range": [1.0, 2.0]},
    "search_space": {"elements": ["..."], "prototypes": ["..."]},
    "constraints": {},
    "budget": {"tier0": 200, "tier1": 20, "tier2": 5},
    "history_summary": {}
}

PLANNER_OUTPUT = {
    "hypotheses": [{"rationale": "..."}],
    "proposals": [{"prototype": "...", "hint_strain": -0.02, "hint_stack": "AA"}],
    "optimizer_tweaks": {"exploration_constant": 1.2, "novelty_weight": 0.1},
    "safety_checks": ["enforce_2d_vacuum", "apply_dipole_correction"]
}

CRITIC_INPUT = {"top_candidates": [{"id": 1, "phonon_stable": True}], "logs": {}}

CRITIC_OUTPUT = {
    "issues": [{"id": 1, "issue": "phonon_instability"}],
    "next_experiments": [{"action": "strain_sweep", "center": 0.0, "range": [-0.02, 0.02], "step": 0.005}],
    "tighten": {"require_phonons": True},
    "notes": "HSE06 confirmation advised."
}
