"""
Main closed loop driver with optional LLM-style planning/critique.
"""
import os, yaml, random
from search.casting_mcts import CastingMCTS
from search.perturbations_2d import neighbor_states
from search.scoring import score_state
from props.relax_ml import relax as relax_ml
from props.relax_dft import relax as relax_dft
from props.bandgap import compute as pb_gap
from props.phonons import check as ph_check
from utils.ase_utils import build_monolayer
from utils.db import connect, insert_candidate
from typing import Dict, Any, List

# Optional reasoning layer
try:
    from reasoning.planner import make_plan
    from reasoning.critic import review
    from reasoning.report_writer import write_full_report
    HAVE_REASONING = True
except Exception:
    HAVE_REASONING = False
    make_plan = review = write_full_report = None  # type: ignore

def run_loop(cfg_path: str):
    cfg = yaml.safe_load(open(cfg_path))
    out_dir = cfg.get("output",{}).get("dir","out")
    report_md = cfg.get("output",{}).get("report","reports/example_report.md")
    os.makedirs(out_dir, exist_ok=True)
    db = connect(os.path.join(out_dir, "results.sqlite"))

    # ----- Optional planner -----
    plan = None
    if cfg.get("use_llm", False) and HAVE_REASONING:
        plan = make_plan(cfg, history_summary={})
        # apply optimizer tweaks if any
        tweaks = plan.get("optimizer_tweaks", {})
        if "exploration_constant" in tweaks:
            cfg["optimizer"]["exploration_constant"] = tweaks["exploration_constant"]

    # Seed state (planner may hint prototype/strain/stacking)
    proto = random.choice(cfg["prototypes"])
    stacking = random.choice(cfg["stacking_types"])
    init_strain = 0.0
    if plan and plan.get("proposals"):
        pp = plan["proposals"][0]
        proto = pp.get("prototype", proto)
        stacking = pp.get("hint_stack", stacking)
        init_strain = pp.get("hint_strain", init_strain)

    init = build_monolayer(
        formula=random.choice(["MoS2","WS2","Bi2Se3","Si","Ge"]),
        prototype=proto,
        stacking=stacking,
        twist=0.0,
        strain=init_strain,
        passivation="none",
    )

    # Define proposer & scorer
    proposer = lambda s: neighbor_states(s, n=5)
    scorer   = lambda s: score_state(s, cfg["target_property"], tuple(cfg["target_range"]))

    mcts = CastingMCTS(cfg["optimizer"]["exploration_constant"],
                       cfg["optimizer"]["playouts"],
                       cfg["optimizer"]["max_depth"])

    # Search
    candidates = mcts.search(init, proposer, scorer, budget=cfg["budgets"]["tier0"])

    # Tier-0 relax + quick property
    for c in candidates:
        r = relax_ml(c, {"type": cfg["tier0_potential"]})
        r["pred_bandgap"] = 1.2 + random.random()*0.8  # demo
        insert_candidate(db, r)

    # Tier-1 promotion (top-K by score)
    topk = sorted(candidates, key=lambda x: x.get("score",0), reverse=True)[:cfg["budgets"]["tier1"]]
    promoted = []
    for c in topk:
        d = relax_dft(c, cfg["tier1_dft_flags"])
        d |= pb_gap(d, cfg["tier1_dft_flags"])
        d |= ph_check(d)
        promoted.append(d)
        insert_candidate(db, d)

    # Tier-2 (demo: flag)
    top2 = sorted(promoted, key=lambda x: x.get("score",0), reverse=True)[:cfg["budgets"]["tier2"]]
    for c in top2:
        c["tier2_flag"] = True
        insert_candidate(db, c)

    # ----- Optional critic & enriched report -----
    critique = None
    if cfg.get("use_llm", False) and HAVE_REASONING:
        # Build a light view for the critic
        view = sorted(promoted, key=lambda x: x.get("score",0), reverse=True)[:10]
        critique = review(view, logs={})

    # Emit report
    # Collect best for reporting
    best = sorted(promoted, key=lambda x: x.get("score",0), reverse=True)[:20]
    os.makedirs(os.path.dirname(report_md), exist_ok=True)
    if cfg.get("use_llm", False) and HAVE_REASONING:
        write_full_report(best, report_md, title="Top 2D Candidates (Demo)", plan=plan, critique=critique)
    else:
        from reports.report_generator import emit_markdown
        emit_markdown(best, report_md, title="Top 2D Candidates (Demo)")

    return os.path.join(out_dir, "results.sqlite")
