"""
Multi-objective scoring (stub).
Score = +target_match - stability_penalty - uncertainty + novelty_bonus
"""
import math, random

def score_state(state: dict, target_property: str, target_range: tuple[float,float]) -> float:
    # Fake surrogate prediction (replace with real models)
    pred = surrogate_predict(state, target_property)
    lo, hi = target_range
    target_term = -abs(center(lo,hi)-pred)/(hi-lo+1e-9)  # closer to center is better
    stability_penalty = 0.1*max(0.0, random.gauss(0.05,0.02))  # placeholder
    uncertainty = 0.2*abs(random.gauss(0.0, 0.5))
    novelty = 0.05*random.random()
    return 1.0 + target_term - stability_penalty - uncertainty + novelty

def center(a,b): return 0.5*(a+b)

def surrogate_predict(state: dict, prop: str) -> float:
    # Toy function: bandgap depends on twist & strain (for demo only)
    strain = state.get("strain",0.0)
    twist  = state.get("twist",0.0)
    base = 1.4 + 0.5*math.tanh(10*strain) + 0.1*math.sin(math.radians(twist*10))
    return max(0.0, base)
