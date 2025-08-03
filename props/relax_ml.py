"""
Tier-0 relaxation using ML potentials (stub).
"""
def relax(structure: dict, potential_cfg: dict) -> dict:
    # return slightly "relaxed" state (no real MD here)
    s = dict(structure)
    s["relaxed"] = True
    return s
