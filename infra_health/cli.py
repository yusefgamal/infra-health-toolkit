from __future__ import annotations

import argparse
from pathlib import Path

from infra_health.config import load_config
from infra_health.models import Status
from infra_health.report import build_report, render_report, write_report
from infra_health.runner import run_checks


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="infra-health",
        description="Run infrastructure health checks and generate reports.",
    )
    subcommands = parser.add_subparsers(dest="command", required=True)

    check = subcommands.add_parser("check", help="Run configured health checks.")
    check.add_argument("--config", type=Path, required=True)
    check.add_argument("--output", type=Path)
    check.add_argument("--format", choices=("json", "markdown"), default="markdown")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "check":
        config = load_config(args.config)
        report = build_report(run_checks(config))

        if args.output:
            write_report(report, args.output, args.format)
            print(f"Wrote report to {args.output}")
        else:
            print(render_report(report, args.format))

        return 1 if report.status == Status.FAIL else 0

    parser.error("Unknown command")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())

