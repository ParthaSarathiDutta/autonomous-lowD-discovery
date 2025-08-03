"""
ASE-like builders (stub). Provide dictionaries that represent 2D monolayers.
"""
def build_monolayer(formula: str, prototype: str, stacking: str="AA", twist: float=0.0, strain: float=0.0, passivation: str="none"):
    return {
        "formula": formula,
        "prototype": prototype,
        "stacking": stacking,
        "twist": twist,
        "strain": strain,
        "passivation": passivation,
    }
