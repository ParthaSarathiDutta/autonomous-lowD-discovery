"""
Tier-1 relaxation with DFT (stub).
"""
def relax(structure: dict, flags: dict) -> dict:
    s = dict(structure)
    s["dft_relaxed"] = True
    return s
