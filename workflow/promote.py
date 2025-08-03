"""
Promotion logic from Tier-0 -> Tier-1 -> Tier-2 (stub).
"""
def should_promote(candidate: dict, thresholds: dict) -> bool:
    return candidate.get("score",0) > thresholds.get("score_min", 1.0)
