"""ChatGPT-compatible Streamable HTTP MCP server."""
from __future__ import annotations

import os

from mcp.server.fastmcp import FastMCP

from .core import (
    audit_prompt,
    brainstorm,
    compare_modes,
    compress_prompt,
    estimate_tokens,
)
from .effort import get_effort_profile

mcp = FastMCP(
    "AI Turbocharger",
    instructions=(
        "AI Turbocharger provides prompt and planning utilities for ChatGPT. "
        "Use compression conservatively and preserve explicit requirements. "
        "Prompt audits and token counts are heuristic estimates. "
        "Effort profiles are guidance only and cannot change model-native settings. "
        "Ask the user to review compressed output before relying on it."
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
        "note": "Token counts are rough estimates. Review the result for lost nuance.",
    }


@mcp.tool()
def brainstorm_project(idea: str) -> dict[str, object]:
    """Develop a rough project idea into a starter brief and clarifying questions."""
    return brainstorm(idea)


@mcp.tool()
def estimate_prompt_tokens(prompt: str) -> dict[str, int]:
    """Estimate prompt size; this is not an exact model tokenizer."""
    return {
        "characters": len(prompt),
        "words": len(prompt.split()),
        "estimated_tokens": estimate_tokens(prompt),
    }


@mcp.tool()
def compare_compression_modes(prompt: str) -> dict[str, object]:
    """Compare unchanged, conservative, and aggressive compression outputs."""
    return compare_modes(prompt)


@mcp.tool()
def audit_prompt_quality(prompt: str) -> dict[str, object]:
    """Check a prompt for common missing ingredients using a heuristic checklist."""
    return audit_prompt(prompt)


@mcp.tool()
def get_effort_guidance(level: str = "balanced") -> dict[str, str]:
    """Return portable effort guidance; does not change model-native settings."""
    return get_effort_profile(level)  # type: ignore[arg-type]


def main() -> None:
    """Run the remote Streamable HTTP server for ChatGPT."""
    mcp.settings.host = os.getenv("HOST", "0.0.0.0")
    mcp.settings.port = int(os.getenv("PORT", "8000"))
    mcp.run(transport="streamable-http")


def stdio_main() -> None:
    """Run stdio transport for local development and protocol tests."""
    mcp.run(transport="stdio")


if __name__ == "__main__":
    stdio_main()
