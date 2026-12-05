"""The evidence-first v0.8 entry point."""
from __future__ import annotations
import argparse
import sys
from pathlib import Path
from .brief import approve_scope, collect, prepare, render, validate


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="workovercv", description="Evidence-first public work sample briefs")
    commands = parser.add_subparsers(dest="command", required=True)
    scope = commands.add_parser("scope", help="Record an explicitly approved, pinned repository list")
    scope.add_argument("--subject", required=True)
    scope.add_argument("--repo", action="append", required=True, help="owner/repository@40-character-commit; repeat for each approved repository")
    scope.add_argument("--approved", action="store_true", required=True, help="The user has approved exactly this list")
    scope.add_argument("--approval-note", required=True)
    scope.add_argument("--out", required=True, type=Path, help="New private run directory")
    gathering = commands.add_parser("collect", help="Read public Git objects and bounded public metadata; never execute samples")
    gathering.add_argument("--scope", required=True, type=Path)
    for command, description in [("prepare", "Create an empty ledger for agent review"), ("render", "Render aligned Markdown and HTML, optionally PDF"), ("validate", "Check evidence and rendered brief")]:
        p = commands.add_parser(command, help=description)
        p.add_argument("--run", required=True, type=Path)
        if command == "render":
            p.add_argument("--pdf", action="store_true", help="Also export the styled HTML as PDF using a local browser")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "scope":
            result = approve_scope(args.subject, args.repo, args.approval_note, args.out)
        elif args.command == "collect":
            result = collect(args.scope)
        elif args.command == "prepare":
            result = prepare(args.run)
        elif args.command == "render":
            result = render(args.run, pdf=args.pdf)
        else:
            validate(args.run)
            result = "validation passed"
        print(result)
        return 0
    except (ValueError, RuntimeError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
