"""Command-line interface."""
from __future__ import annotations

import argparse
import json
import sys

from . import __version__
from .core import audit_prompt, brainstorm, compress_prompt, estimate_tokens
from .effort import get_effort_profile


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ai-turbocharger",
        description="Prompt and planning utilities for OpenCode workflows.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    compress = sub.add_parser("compress", help="Compress a prompt.")
    compress.add_argument("prompt", help="Prompt text to optimize.")
    compress.add_argument(
        "--mode",
        choices=("off", "ponytail", "caveman", "automatic"),
        default="automatic",
    )
    compress.add_argument("--json", action="store_true", help="Print structured JSON.")

    estimate = sub.add_parser("estimate", help="Estimate prompt token count.")
    estimate.add_argument("prompt")

    idea = sub.add_parser("brainstorm", help="Create a starter brief from an idea.")
    idea.add_argument("idea")
    idea.add_argument("--json", action="store_true")

    audit = sub.add_parser("audit", help="Check a prompt for missing ingredients.")
    audit.add_argument("prompt")

    effort = sub.add_parser("effort", help="Show portable effort guidance.")
    effort.add_argument(
        "level",
        choices=("quick", "balanced", "deep", "maximum"),
        default="balanced",
        nargs="?",
    )

    sub.add_parser("init", help="Print OpenCode MCP setup instructions.")
    return parser


def main() -> None:
    args = build_parser().parse_args()

    if args.command == "compress":
        result = compress_prompt(args.prompt, args.mode)
        if args.json:
            print(json.dumps(result.__dict__, indent=2, ensure_ascii=False))
        else:
            print(result.compressed)
            print(
                f"Estimated tokens: {result.original_tokens_estimate} -> "
                f"{result.compressed_tokens_estimate} "
                f"({result.estimated_savings_percent}% estimated reduction)",
                file=sys.stderr,
            )
    elif args.command == "estimate":
        print(json.dumps({
            "characters": len(args.prompt),
            "words": len(args.prompt.split()),
            "estimated_tokens": estimate_tokens(args.prompt),
        }, indent=2))
    elif args.command == "brainstorm":
        result = brainstorm(args.idea)
        if args.json:
            print(json.dumps(result, indent=2, ensure_ascii=False))
        else:
            print(f"Idea: {result['idea']}")
            print("\nQuestions:")
            for question in result["questions"]:
                print(f"- {question}")
    elif args.command == "audit":
        print(json.dumps(audit_prompt(args.prompt), indent=2, ensure_ascii=False))
    elif args.command == "effort":
        print(json.dumps(get_effort_profile(args.level), indent=2, ensure_ascii=False))
    elif args.command == "init":
        print("AI Turbocharger is a local MCP server for OpenCode.")
        print("Install: python -m pip install \"git+https://github.com/m7eclaude-dot/Ai-Turbocharge.git\"")
        print("Register: opencode mcp add ai-turbocharger -- ai-turbocharger-mcp")
        print("Verify: opencode mcp list")
        print("Setup guide: https://github.com/m7eclaude-dot/Ai-Turbocharge/blob/main/docs/CLIENT_SETUP.md")


if __name__ == "__main__":
    main()
