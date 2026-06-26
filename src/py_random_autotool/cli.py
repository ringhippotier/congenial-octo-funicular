#!/usr/bin/env python3
"""Main CLI entrypoint for py-random-autotool."""

import argparse
import json
import sys
from pathlib import Path

from . import utils

def main():
    parser = argparse.ArgumentParser(description="Random Python Automation Tool")
    subparsers = parser.add_subparsers(dest="command")

    # run command
    run_parser = subparsers.add_parser("run", help="Run random tasks")
    run_parser.add_argument("--tasks", type=int, default=3, help="Number of tasks")
    run_parser.add_argument("--config", default="data/sample_config.json")

    # version
    parser.add_argument("--version", action="version", version="1.0.0")

    args = parser.parse_args()

    if args.command == "run":
        cfg = utils.load_config(args.config)
        print(f"[+] Loaded config: {cfg.get('name', 'unknown')}")
        results = utils.run_random_tasks(args.tasks)
        print(json.dumps(results, indent=2))
    else:
        parser.print_help()
        sys.exit(1)

if __name__ == "__main__":
    main()
