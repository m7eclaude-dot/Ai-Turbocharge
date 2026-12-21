"""Command-line interface."""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict

from . import __version__
from .core import MODES, audit_prompt, brainstorm, compress_prompt, estimate_tokens
from .effort import get_effort_profile

REPO = "https://github.com/m7eclaude-dot/Ai-Turbocharge"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ai-turbocharger",
        description="Prompt compression, auditing and planning helpers for OpenCode.",
        epilog="Pass - as the text argument to read it from stdin.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    compress = sub.add_parser("compress", help="Compress a prompt.")
    compress.add_argument("prompt", help="Prompt text, or - for stdin.")
    compress.add_argument("--mode", choices=MODES, default="automatic")
    compress.add_argument("--json", action="store_true", help="Print the full result as JSON.")

    estimate = sub.add_parser("estimate", help="Estimate prompt token count.")
    estimate.add_argument("prompt", help="Prompt text, or - for stdin.")

    idea = sub.add_parser("brainstorm", help="List the open questions in a project idea.")
    idea.add_argument("idea", help="Idea text, or - for stdin.")
    idea.add_argument("--json", action="store_true")

    audit = sub.add_parser("audit", help="Check a prompt for missing ingredients.")
    audit.add_argument("prompt", help="Prompt text, or - for stdin.")

    effort = sub.add_parser("effort", help="Show effort guidance text.")
    effort.add_argument(
        "level",
        choices=("quick", "balanced", "deep", "maximum"),
        default="balanced",
        nargs="?",
    )

    sub.add_parser("init", help="Print OpenCode MCP setup commands.")
    return parser


def _text(value: str) -> str:
    return sys.stdin.read() if value == "-" else value


def _run(args: argparse.Namespace) -> None:
    if args.command == "compress":
        result = compress_prompt(_text(args.prompt), args.mode)
        if args.json:
            print(json.dumps(asdict(result), indent=2, ensure_ascii=False))
        else:
            print(result.compressed)
            print(
                f"Estimated tokens: {result.original_tokens_estimate} -> "
                f"{result.compressed_tokens_estimate} "
                f"({result.estimated_savings_percent}% estimated reduction)",
                file=sys.stderr,
            )
    elif args.command == "estimate":
        text = _text(args.prompt)
        print(json.dumps({
            "characters": len(text),
            "words": len(text.split()),
            "estimated_tokens": estimate_tokens(text),
        }, indent=2))
    elif args.command == "brainstorm":
        result = brainstorm(_text(args.idea))
        if args.json:
            print(json.dumps(result, indent=2, ensure_ascii=False))
        else:
            print(f"Idea: {result['idea']}")
            print("\nQuestions:")
            for question in result["questions"]:  # type: ignore[attr-defined]
                print(f"- {question}")
    elif args.command == "audit":
        print(json.dumps(audit_prompt(_text(args.prompt)), indent=2, ensure_ascii=False))
    elif args.command == "effort":
        print(json.dumps(get_effort_profile(args.level), indent=2, ensure_ascii=False))
    elif args.command == "init":
        print(f'Install:  python -m pip install "git+{REPO}.git"')
        print("Register: opencode mcp add ai-turbocharger -- ai-turbocharger-mcp")
        print("Verify:   opencode mcp list")
        print(f"Guide:    {REPO}/blob/main/docs/CLIENT_SETUP.md")


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        _run(args)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
