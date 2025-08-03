"""
Minimal text renderer for structures.
"""
def render_text(structure: dict) -> str:
    keys = ["formula","prototype","stacking","twist","strain","passivation"]
    return " | ".join(f"{k}={structure.get(k)}" for k in keys)
