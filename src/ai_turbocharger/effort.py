"""Provider-neutral reasoning effort profiles.

These profiles are guidance for the connected AI client/model, not controls over
a model's private reasoning engine.
"""
from __future__ import annotations

from typing import Literal

Effort = Literal["quick", "balanced", "deep", "maximum"]

_PROFILES = {
    "quick": {
        "label": "Quick",
        "guidance": "Prioritize a direct answer. Minimize exploration and keep the response concise.",
        "best_for": "Simple questions, small edits, and routine tasks.",
    },
    "balanced": {
        "label": "Balanced",
        "guidance": "Balance speed and quality. Check important assumptions and explain the key steps.",
        "best_for": "Everyday coding, planning, and analysis.",
    },
    "deep": {
        "label": "Deep",
        "guidance": "Explore alternatives, validate assumptions, consider edge cases, and provide a structured result.",
        "best_for": "Complex projects, debugging, and multi-step reasoning.",
    },
    "maximum": {
        "label": "Maximum",
        "guidance": "Be exceptionally thorough. Decompose the task, compare approaches, identify failure modes, verify consistency, and state uncertainty. Do not invent capabilities or facts.",
        "best_for": "High-complexity work where quality matters more than speed.",
    },
}


def get_effort_profile(level: Effort = "balanced") -> dict[str, str]:
    """Return portable effort guidance for an AI client to apply."""
    if level not in _PROFILES:
        raise ValueError(f"Unknown effort level: {level}")
    return {"level": level, **_PROFILES[level]}
