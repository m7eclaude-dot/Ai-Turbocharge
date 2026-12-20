"""Model Context Protocol server entry point."""
from __future__ import annotations

import json
from mcp.server.fastmcp import FastMCP

from .core import audit_prompt, brainstorm, compare_modes, compress_prompt, estimate_tokens

mcp = FastMCP(
    "AI Turbocharger",
    instructions=(
        "You provide prompt compression and project brainstorming tools. "
        "Ask clarifying questions when requirements are ambiguous. "
        "Compression is heuristic: preserve critical requirements and tell users to review outputs."
    ),
)


@mcp.tool()
def compress_prompt_tool(prompt: str, mode: str = "automatic") -> dict[str, object]:
    """Compress a prompt. Modes: off, ponytail, caveman, automatic."""
    result = compress_prompt(prompt, mode)  # type: ignore[arg-type]
    return {
        "original": result.original,
        "compressed": result.compressed,
        "mode": result.mode,
        "original_tokens_estimate": result.original_tokens_estimate,
        "compressed_tokens_estimate": result.compressed_tokens_estimate,
        "estimated_savings_percent": result.estimated_savings_percent,
        "note": "Token counts are rough estimates; review compressed text for lost nuance.",
    }


@mcp.tool()
def brainstorm_project(idea: str) -> dict[str, object]:
    """Develop a rough project idea into a starter brief and clarifying questions."""
    return brainstorm(idea)


@mcp.tool()
def estimate_prompt_tokens(prompt: str) -> dict[str, int]:
    """Estimate prompt token count. This is not an exact model tokenizer."""
    return {"characters": len(prompt), "words": len(prompt.split()), "estimated_tokens": estimate_tokens(prompt)}


@mcp.tool()
def compare_compression_modes(prompt: str) -> dict[str, object]:
    """Compare Off, Ponytail, and Caveman output for a prompt."""
    return compare_modes(prompt)


def main() -> None:
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
