"""Command-line interface."""
from __future__ import annotations

import argparse
import json
import sys

from . import __version__
from .core import audit_prompt, brainstorm, compress_prompt, estimate_tokens\nfrom .effort import get_effort_profile


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="ai-turbocharger", description="Optimize prompts and brainstorm project ideas.")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)
    compress = sub.add_parser("compress", help="Compress a prompt.")
    compress.add_argument("prompt", help="Prompt text to optimize.")
    compress.add_argument("--mode", choices=("off", "ponytail", "caveman", "automatic"), default="automatic")
    compress.add_argument("--json", action="store_true", help="Print structured JSON.")
    estimate = sub.add_parser("estimate", help="Estimate prompt token count.")
    estimate.add_argument("prompt")
    idea = sub.add_parser("brainstorm", help="Create a starter brief from an idea.")
    idea.add_argument("idea")
    idea.add_argument("--json", action="store_true")
    audit = sub.add_parser("audit", help="Check a prompt for missing ingredients.")\n    audit.add_argument("prompt")\n    effort = sub.add_parser("effort", help="Show a portable reasoning-effort profile.")\n    effort.add_argument("level", choices=("quick", "balanced", "deep", "maximum"), default="balanced", nargs="?")\n    sub.add_parser("init", help="Print MCP setup instructions.")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.command == "compress":
        result = compress_prompt(args.prompt, args.mode)
        if args.json:
            print(json.dumps(result.__dict__, indent=2, ensure_ascii=False))
        else:
            print(result.compressed)
            print(f"\nEstimated tokens: {result.original_tokens_estimate} -> {result.compressed_tokens_estimate} ({result.estimated_savings_percent}% saved)", file=sys.stderr)
    elif args.command == "estimate":
        print(f"Estimated tokens: {estimate_tokens(args.prompt)}")
    elif args.command == "brainstorm":
        result = brainstorm(args.idea)
        print(json.dumps(result, indent=2, ensure_ascii=False) if args.json else
              "\n".join([f"Idea: {result['idea']}", "", "Questions:", *[f"- {q}" for q in result["questions"]]]))
    elif args.command == "audit":\n        print(json.dumps(audit_prompt(args.prompt), indent=2))\n    elif args.command == "effort":\n        print(json.dumps(get_effort_profile(args.level), indent=2))\n    elif args.command == "init":
        print("MCP server command: ai-turbocharger-mcp")
        print('Add to your MCP client config: {"mcpServers":{"ai-turbocharger":{"command":"ai-turbocharger-mcp","args":[]}}}')
        print("Some clients require an absolute executable path. Run: where ai-turbocharger-mcp (Windows) or which ai-turbocharger-mcp (macOS/Linux).")


if __name__ == "__main__":
    main()
