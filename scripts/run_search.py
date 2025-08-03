#!/usr/bin/env python
import argparse
from workflow.loop import run_loop

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    args = ap.parse_args()
    db = run_loop(args.config)
    print("Run complete. Results DB:", db)

if __name__ == "__main__":
    main()
