"""Prompt compression, rough token estimation, and brainstorming helpers.

Compression is intentionally heuristic. It never calls an external model or API.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Literal

Mode = Literal["off", "ponytail", "caveman", "automatic"]

_WORD_RE = re.compile(r"\b[\w'-]+\b", re.UNICODE)
_SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+")
_FILLER = re.compile(
    r"\b(please|kindly|basically|actually|really|very|just|in order to|"
    r"I would like you to|I want you to|it is important to note that)\b",
    re.IGNORECASE,
)
_SPACES = re.compile(r"[ \t]{2,}")


@dataclass(frozen=True)
class CompressionResult:
    original: str
    compressed: str
    mode: str
    original_tokens_estimate: int
    compressed_tokens_estimate: int
    estimated_savings_percent: float


def estimate_tokens(text: str) -> int:
    """Return a rough, language-agnostic token estimate (not model exact)."""
    if not text:
        return 0
    # A simple hybrid estimate behaves better than word count for code and punctuation.
    return max(1, round(len(text) / 4))


def _normalize(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = _SPACES.sub(" ", text)
    return "\n".join(line.strip() for line in text.split("\n")).strip()


def _ponytail(text: str) -> str:
    """Remove low-information phrasing while retaining sentence structure."""
    text = _normalize(text)
    text = _FILLER.sub("", text)
    text = re.sub(r"\bmake sure that\b", "ensure", text, flags=re.I)
    text = re.sub(r"\bfor the purpose of\b", "for", text, flags=re.I)
    text = re.sub(r"\butilize\b", "use", text, flags=re.I)
    text = re.sub(r"\s+([,.;:!?])", r"\1", text)
    text = re.sub(r" {2,}", " ", text)
    return text


def _caveman(text: str) -> str:
    """Produce terse notes; preserve likely requirements and technical tokens."""
    text = _ponytail(text)
    replacements = [
        (r"\bcreate\b", "build"), (r"\bdevelop\b", "build"),
        (r"\bapplication\b", "app"), (r"\bwith\b", "+"),
        (r"\bwithout\b", "no"), (r"\busing\b", "via"),
        (r"\bthat has\b", "with"), (r"\bthere are\b", "have"),
        (r"\bmake it so that\b", "make"), (r"\bI need\b", "need"),
        (r"\bI want\b", "want"), (r"\bthe user should be able to\b", "users can"),
    ]
    for pattern, replacement in replacements:
        text = re.sub(pattern, replacement, text, flags=re.I)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def compress_prompt(prompt: str, mode: Mode = "automatic") -> CompressionResult:
    """Compress a prompt using a selectable heuristic strategy."""
    if not isinstance(prompt, str) or not prompt.strip():
        raise ValueError("Prompt must be a non-empty string.")
    if mode not in {"off", "ponytail", "caveman", "automatic"}:
        raise ValueError(f"Unknown mode: {mode}")
    selected = mode
    if mode == "automatic":
        # Conservative default: use Ponytail; Caveman is opt-in because it is lossy.
        selected = "ponytail"
    if selected == "off":
        output = prompt
    elif selected == "ponytail":
        output = _ponytail(prompt)
    else:
        output = _caveman(prompt)
    before, after = estimate_tokens(prompt), estimate_tokens(output)
    savings = max(0.0, (before - after) / before * 100) if before else 0.0
    return CompressionResult(prompt, output, mode, before, after, round(savings, 1))


def brainstorm(idea: str) -> dict[str, object]:
    """Turn an idea into a starter brief and identify missing decisions."""
    if not isinstance(idea, str) or not idea.strip():
        raise ValueError("Idea must be a non-empty string.")
    clean = _normalize(idea)
    lower = clean.lower()
    questions: list[str] = []
    if not any(word in lower for word in ("for ", "users", "audience", "student", "developer", "team")):
        questions.append("Who is the primary user or audience?")
    if not any(word in lower for word in ("web", "website", "mobile", "desktop", "cli", "api", "app")):
        questions.append("What platform should this run on?")
    if not any(word in lower for word in ("must", "should", "feature", "include", "support")):
        questions.append("What are the three most important features?")
    questions.append("What constraints matter most (budget, deadline, technology, privacy, or performance)?")
    return {
        "idea": clean,
        "working_title": "Project concept",
        "problem": "To be clarified with the target audience.",
        "proposed_direction": clean,
        "questions": questions,
        "next_step": "Answer the questions, then turn the answers into a scoped project brief.",
    }


def compare_modes(prompt: str) -> dict[str, object]:
    """Return all compression variants for side-by-side review."""
    return {
        mode: {
            "text": result.compressed,
            "estimated_tokens": result.compressed_tokens_estimate,
            "estimated_savings_percent": result.estimated_savings_percent,
        }
        for mode in ("off", "ponytail", "caveman")
        for result in [compress_prompt(prompt, mode)] 
    }


def audit_prompt(prompt: str) -> dict[str, object]:
    """Check a prompt for common missing ingredients; this is a heuristic checklist."""
    if not isinstance(prompt, str) or not prompt.strip():
        raise ValueError("Prompt must be a non-empty string.")
    text = prompt.lower()
    checks = {
        "clear_goal": any(term in text for term in ("build", "create", "write", "explain", "analyze", "design", "fix", "summarize")),
        "audience": any(term in text for term in ("for users", "for students", "for developers", "audience", "beginner", "expert")),
        "context": any(term in text for term in ("because", "context", "currently", "background", "project", "existing")),
        "constraints": any(term in text for term in ("must", "don't", "do not", "without", "under ", "limit", "constraint", "required")),
        "output_format": any(term in text for term in ("format", "json", "markdown", "table", "bullet", "code", "report")),
        "success_criteria": any(term in text for term in ("acceptance", "success", "criteria", "test", "expected result", "done when")),
    }
    suggestions = {
        "clear_goal": "State the exact task and desired outcome.",
        "audience": "Specify who the result is for and their experience level.",
        "context": "Add the relevant background, existing system, or reason for the task.",
        "constraints": "List non-negotiable requirements, limits, and things to avoid.",
        "output_format": "Say what the answer or deliverable should look like.",
        "success_criteria": "Describe how to tell whether the result is correct or complete.",
    }
    missing = [key for key, passed in checks.items() if not passed]
    score = round(sum(checks.values()) / len(checks) * 100)
    return {
        "score": score,
        "checks": checks,
        "missing": missing,
        "suggestions": [suggestions[key] for key in missing],
        "note": "Heuristic checklist only. A missing keyword does not prove the prompt lacks that information.",
    }
