from __future__ import annotations

import argparse

from python_internals_lab.core import run_lab
from python_internals_lab.modules import LABS


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run Python internals experiments")
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("list", help="list all modules")

    run_parser = subparsers.add_parser("run", help="run one module")
    run_parser.add_argument("module", type=int, choices=range(1, len(LABS) + 1))
    run_parser.add_argument("--interactive", action="store_true")

    all_parser = subparsers.add_parser("run-all", help="run every module")
    all_parser.add_argument("--interactive", action="store_true")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.command == "list":
        for lab in LABS:
            print(f"{lab.number:>2}. {lab.title}")
        return
    if args.command == "run":
        run_lab(LABS[args.module - 1], args.interactive)
        return
    for lab in LABS:
        run_lab(lab, args.interactive)


if __name__ == "__main__":
    main()

