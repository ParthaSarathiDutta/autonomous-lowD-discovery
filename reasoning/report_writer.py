"""
Converts ranked results + plan/critique into human-readable analysis.
"""
from __future__ import annotations
from typing import List, Dict, Any
from reports.report_generator import emit_markdown

def write_full_report(candidates: List[Dict[str, Any]], out_md: str, title: str, plan: Dict[str, Any] | None, critique: Dict[str, Any] | None):
    # First emit the table
    emit_markdown(candidates, out_md, title=title)
    # Append plan & critique
    with open(out_md, "a") as f:
        if plan:
            f.write("\n\n## Planner Notes\n")
            for h in plan.get("hypotheses", []):
                f.write(f"- {h.get('rationale')}\n")
            tweaks = plan.get("optimizer_tweaks", {})
            if tweaks:
                f.write(f"\n**Optimizer tweaks proposed:** {tweaks}\n")
        if critique:
            f.write("\n\n## Critic Review\n")
            f.write(f"Notes: {critique.get('notes','')}\n")
            if critique.get("issues"):
                f.write("\n**Issues identified:**\n")
                for iss in critique["issues"]:
                    f.write(f"- {iss}\n")
            if critique.get("next_experiments"):
                f.write("\n**Next experiments suggested:**\n")
                for ne in critique["next_experiments"]:
                    f.write(f"- {ne}\n")
