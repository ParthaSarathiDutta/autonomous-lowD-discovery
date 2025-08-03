"""
Band gap calculator (stub). Replace with PBE/HSE06 pipeline.
"""
def compute(structure: dict, flags: dict) -> dict:
    pred = structure.get("pred_bandgap", 1.5)
    return {"bandgap": pred, "method": flags.get("functional","PBE")}
