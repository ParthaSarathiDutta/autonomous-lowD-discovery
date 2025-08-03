"""
Markdown report generator.
"""
from tabulate import tabulate
from utils.viz import render_text

def emit_markdown(candidates: list[dict], path: str, title: str="Top Candidates"):
    headers = ["rank","score","bandgap","stable","structure"]
    table = []
    for i, c in enumerate(candidates, 1):
        table.append([i, f"{c.get('score',0):.3f}", f"{c.get('bandgap','-')}", c.get('phonon_stable',False), render_text(c)])
    md = [f"# {title}", "", tabulate(table, headers, tablefmt="github")]
    with open(path, "w") as f:
        f.write("\n".join(md))
    return path
