"""
Active learning policy (stub).
"""
def select_for_dft(pool: list[dict], k: int = 10) -> list[dict]:
    # Pick top-k by uncertainty or score. Stub: just slice.
    return pool[:k]
