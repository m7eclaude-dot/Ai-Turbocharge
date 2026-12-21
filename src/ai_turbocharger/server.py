"""Stdio MCP server that OpenCode starts as a local process."""
from __future__ import annotations

from dataclasses import asdict

try:  # mcp 2.x renamed FastMCP to MCPServer
    from mcp.server.mcpserver import MCPServer as _Server
except ImportError:  # mcp 1.x
    from mcp.server.fastmcp import FastMCP as _Server

from .core import (
    audit_prompt,
    brainstorm,
    compare_modes,
    compress_prompt,
    estimate_tokens,
)
from .effort import get_effort_profile

mcp = _Server(
    "AI Turbocharger",
    instructions=(
        "Prompt utilities that run locally. Compression is keyword and regex based, so "
        "keep every explicit requirement and show the user the compressed text before "
        "relying on it. Audits and token counts are estimates. Effort profiles are "
        "guidance for you to follow; they do not change any model setting."
    ),
)


@mcp.tool()
def compress_prompt_tool(prompt: str, mode: str = "automatic") -> dict[str, object]:
    """Compress a prompt. Modes: off, ponytail, caveman, automatic (same as ponytail)."""
    result = compress_prompt(prompt, mode)  # type: ignore[arg-type]
    return {
        **asdict(result),
        "note": "Token counts are rough estimates. Review the result for lost nuance.",
    }


@mcp.tool()
def brainstorm_project(idea: str) -> dict[str, object]:
    """List what a rough project idea has not decided yet, as questions."""
    return brainstorm(idea)


@mcp.tool()
def estimate_prompt_tokens(prompt: str) -> dict[str, int]:
    """Estimate prompt size (characters / 4). Not an exact model tokenizer."""
    return {
        "characters": len(prompt),
        "words": len(prompt.split()),
        "estimated_tokens": estimate_tokens(prompt),
    }


@mcp.tool()
def compare_compression_modes(prompt: str) -> dict[str, object]:
    """Show the prompt unchanged, with ponytail, and with caveman compression."""
    return compare_modes(prompt)


@mcp.tool()
def audit_prompt_quality(prompt: str) -> dict[str, object]:
    """Check a prompt for a goal, audience, context, constraints, format and success criteria."""
    return audit_prompt(prompt)


@mcp.tool()
def get_effort_guidance(level: str = "balanced") -> dict[str, str]:
    """Return guidance text for quick, balanced, deep or maximum effort."""
    return get_effort_profile(level)  # type: ignore[arg-type]


def main() -> None:
    """Run the server over stdio."""
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
