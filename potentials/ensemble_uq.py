"""
Simple ensemble uncertainty from a list of predictions (stub).
"""
def disagreement(preds: list[float]) -> float:
    if not preds: return 0.0
    mu = sum(preds)/len(preds)
    return (sum((p-mu)**2 for p in preds)/len(preds))**0.5
