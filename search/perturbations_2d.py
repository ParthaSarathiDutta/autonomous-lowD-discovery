"""
2D-specific proposal moves: strain, stacking, buckling, dopants, passivation.
This is a stub that generates small random neighbors around a state.
"""
import random

STACKINGS = ["AA","AB"]
PASSIVATION = ["none","H","F"]

def neighbor_states(state: dict, n: int = 5) -> list[dict]:
    out = []
    for _ in range(n):
        s = dict(state)
        s["strain"] = max(-0.03, min(0.03, s.get("strain",0.0) + random.uniform(-0.01,0.01)))
        s["twist"]  = max(0.0,  min(5.0,  s.get("twist",0.0)  + random.uniform(-0.5,0.5)))
        if random.random() < 0.3:
            s["stacking"] = random.choice(STACKINGS)
        if random.random() < 0.2:
            s["passivation"] = random.choice(PASSIVATION)
        out.append(s)
    return out
