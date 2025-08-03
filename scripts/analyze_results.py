#!/usr/bin/env python
import argparse, os, json
from sqlalchemy import create_engine, text
from reports.report_generator import emit_markdown

def read_all(db_path: str):
    eng = create_engine(f"sqlite:///{db_path}")
    with eng.begin() as cx:
        rows = cx.execute(text("SELECT data FROM candidates")).fetchall()
    out = []
    for (d,) in rows:
        out.append(json.loads(d))
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default="out/results.sqlite")
    ap.add_argument("--out", default="reports/example_report.md")
    args = ap.parse_args()

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    data = read_all(args.db)

    # Make a ranked list (by 'score' if present)
    ranked = sorted(data, key=lambda x: x.get("score",0), reverse=True)[:20]
    # Ensure fields for report
    for r in ranked:
        if "bandgap" not in r:
            r["bandgap"] = r.get("pred_bandgap","-")
        if "phonon_stable" not in r:
            r["phonon_stable"] = r.get("phonon_stable", False)

    path = emit_markdown(ranked, args.out, title="Top 2D Candidates (Demo)")
    print("Report written to:", path)

if __name__ == "__main__":
    main()
