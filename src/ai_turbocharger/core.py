"""Prompt compression, rough token estimation, and brainstorming helpers.

Everything here is plain string processing. Nothing calls a model or the network.
"""
from __future__ import annotations

import re
from collections.abc import Callable
from dataclasses import dataclass
from typing import Literal

Mode = Literal["off", "ponytail", "caveman", "automatic"]
MODES: tuple[str, ...] = ("off", "ponytail", "caveman", "automatic")

# Fenced blocks (including an unterminated one, which runs to the end of the text)
# and inline code. Compression never touches these.
_CODE_SPAN = re.compile(r"(```.*?(?:```|\Z)|`[^`\n]+`)", re.DOTALL)

_INNER_SPACES = re.compile(r"(?<=\S)[ \t]{2,}")
# Words and lead-ins that add nothing. Group 1 is the sentence start (if the phrase opens
# one), group 2 the phrase itself, group 3 the first letter of whatever follows it.
_DROP = re.compile(
    r"((?:^|[.!?][ \t]+))?"
    r"\b(please|kindly|basically|actually|I would like you to|I want you to|"
    r"it is important to note that)\b,?[ \t]*(\w)?",
    re.IGNORECASE | re.MULTILINE,
)
_PHRASES = tuple(
    (re.compile(pattern, re.IGNORECASE), replacement)
    for pattern, replacement in (
        (r"\bin order to\b", "to"),
        (r"\bmake sure that\b", "ensure"),
        (r"\bfor the purpose of\b", "for"),
        (r"\butilize\b", "use"),
    )
)
_CAVEMAN = tuple(
    (re.compile(pattern, re.IGNORECASE), replacement)
    for pattern, replacement in (
        (r"\bcreate\b", "build"),
        (r"\bdevelop\b", "build"),
        (r"\bapplication\b", "app"),
        (r"\bwithout\b", "no"),
        (r"\bwith\b", "+"),
        (r"\busing\b", "via"),
        (r"\bthat has\b", "with"),
        (r"\bthere are\b", "have"),
        (r"\bmake it so that\b", "make"),
        (r"\bI need\b", "need"),
        (r"\bI want\b", "want"),
        (r"\bthe user should be able to\b", "users can"),
    )
)


@dataclass(frozen=True)
class CompressionResult:
    original: str
    compressed: str
    mode: str
    applied_mode: str
    original_tokens_estimate: int
    compressed_tokens_estimate: int
    estimated_savings_percent: float


def estimate_tokens(text: str) -> int:
    """Rough token estimate: one token per four characters. Not any model's tokenizer."""
    if not text:
        return 0
    return max(1, round(len(text) / 4))


def _on_prose(text: str, transform: Callable[[str], str]) -> str:
    """Apply ``transform`` to everything outside code spans and leave code as is."""
    parts = _CODE_SPAN.split(text)
    return "".join(part if i % 2 else transform(part) for i, part in enumerate(parts))


def _tidy(segment: str) -> str:
    """Collapse repeated spaces and drop trailing whitespace, keeping indentation.

    A segment can end mid-line (right before a code span), so only lines that are
    followed by a newline inside the segment get their trailing space stripped.
    """
    segment = _INNER_SPACES.sub(" ", segment)
    lines = segment.split("\n")
    lines[:-1] = [line.rstrip() for line in lines[:-1]]
    return "\n".join(lines)


def _normalize(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    return _on_prose(text, _tidy).strip()


def _drop(match: re.Match[str]) -> str:
    prefix, phrase, first = match.group(1), match.group(2), match.group(3)
    first = first or ""
    # If the dropped phrase opened a capitalised sentence, the next word opens it now.
    if prefix is not None and phrase[0].isupper():
        first = first.upper()
    return (prefix or "") + first


def _swap(pattern: re.Pattern[str], replacement: str, text: str) -> str:
    """Replace matches, keeping a leading capital if the original had one."""

    def pick(match: re.Match[str]) -> str:
        if match.group(0)[0].isupper():
            return replacement[0].upper() + replacement[1:]
        return replacement

    return pattern.sub(pick, text)


def _ponytail_prose(segment: str) -> str:
    # Repeat so that stacked fillers ("Please, kindly ...") all go.
    for _ in range(3):
        segment, count = _DROP.subn(_drop, segment)
        if not count:
            break
    for pattern, replacement in _PHRASES:
        segment = _swap(pattern, replacement, segment)
    segment = re.sub(r"[ \t]+([,.;:!?])", r"\1", segment)
    segment = re.sub(r",\s*([.!?])", r"\1", segment)
    return _tidy(segment)


def _ponytail(text: str) -> str:
    """Drop filler words and wordy phrases. Sentences, lines and code are left alone."""
    return _on_prose(_normalize(text), _ponytail_prose)


def _caveman_prose(segment: str) -> str:
    for pattern, replacement in _CAVEMAN:
        segment = _swap(pattern, replacement, segment)
    return _tidy(segment)


def _caveman(text: str) -> str:
    """Terse shorthand on top of ponytail. Line breaks and code are kept."""
    return _on_prose(_ponytail(text), _caveman_prose).strip()


def compress_prompt(prompt: str, mode: Mode = "automatic") -> CompressionResult:
    """Compress a prompt with the chosen strategy.

    ``automatic`` currently means ``ponytail``; ``caveman`` is opt-in because it is lossy.
    """
    if not isinstance(prompt, str) or not prompt.strip():
        raise ValueError("Prompt must be a non-empty string.")
    if mode not in MODES:
        raise ValueError(f"Unknown mode: {mode}. Choose one of: {', '.join(MODES)}.")
    applied = "ponytail" if mode == "automatic" else mode
    if applied == "off":
        output = prompt
    elif applied == "ponytail":
        output = _ponytail(prompt)
    else:
        output = _caveman(prompt)
    before, after = estimate_tokens(prompt), estimate_tokens(output)
    savings = max(0.0, (before - after) / before * 100)
    return CompressionResult(prompt, output, mode, applied, before, after, round(savings, 1))


def _has(pattern: str, text: str) -> bool:
    return re.search(pattern, text, re.IGNORECASE) is not None


_AUDIENCE_NOUNS = (
    r"users?|audience|students?|developers?|engineers?|teams?|customers?|clients?|"
    r"teachers?|kids|beginners?"
)
_PLATFORM = (
    r"web(?:site)?|mobile|ios|android|desktop|cli|api|apps?|applications?|"
    r"browser|extension|plugin|bot"
)


def brainstorm(idea: str) -> dict[str, object]:
    """List the decisions an early project idea has not made yet.

    This does not invent a plan. It reports which basics (audience, platform,
    features) the text never mentions and turns the gaps into questions.
    """
    if not isinstance(idea, str) or not idea.strip():
        raise ValueError("Idea must be a non-empty string.")
    clean = _normalize(idea)
    mentioned = {
        "audience": _has(rf"\b(?:{_AUDIENCE_NOUNS})\b|\bfor (?:me|myself|my|our|us)\b", clean),
        "platform": _has(rf"\b(?:{_PLATFORM})\b", clean),
        "features": _has(r"\b(?:must|should|features?|includes?|support\w*)\b", clean),
    }
    questions = []
    if not mentioned["audience"]:
        questions.append("Who is the primary user or audience?")
    if not mentioned["platform"]:
        questions.append("What platform should this run on?")
    if not mentioned["features"]:
        questions.append("What are the three most important features?")
    questions.append(
        "What constraints matter most (budget, deadline, technology, privacy, or performance)?"
    )
    return {
        "idea": clean,
        "mentioned": mentioned,
        "questions": questions,
        "next_step": "Answer the questions, then write them down as a scoped brief.",
    }


def compare_modes(prompt: str) -> dict[str, object]:
    """Return every compression variant for side-by-side review."""
    out: dict[str, object] = {}
    for mode in ("off", "ponytail", "caveman"):
        result = compress_prompt(prompt, mode)  # type: ignore[arg-type]
        out[mode] = {
            "text": result.compressed,
            "estimated_tokens": result.compressed_tokens_estimate,
            "estimated_savings_percent": result.estimated_savings_percent,
        }
    return out


_AUDIT_CHECKS = {
    "clear_goal": (
        r"\b(?:build|create|write|explain|analy[sz]e|design|fix|summari[sz]e|implement|"
        r"refactor|review|generate)\w*",
        "State the exact task and desired outcome.",
    ),
    "audience": (
        rf"\bfor (?:{_AUDIENCE_NOUNS})\b|\baudience\b|\bbeginner|\bexpert\b|\bintermediate\b",
        "Specify who the result is for and their experience level.",
    ),
    "context": (
        r"\b(?:because|context|currently|background|project|existing)\b",
        "Add the relevant background, existing system, or reason for the task.",
    ),
    "constraints": (
        r"\b(?:must|should not|shouldn't|don't|do not|never|without|at most|no more than|"
        r"limit\w*|constraints?|required|requirements?)\b|\bunder \d",
        "List non-negotiable requirements, limits, and things to avoid.",
    ),
    "output_format": (
        r"\b(?:format\w*|json|yaml|csv|markdown|table|bullets?|code|report|diff)\b",
        "Say what the answer or deliverable should look like.",
    ),
    "success_criteria": (
        r"\b(?:acceptance|success|criteria|tests?|testing|expected (?:result|output)|"
        r"done when|definition of done)\b",
        "Describe how to tell whether the result is correct or complete.",
    ),
}


def audit_prompt(prompt: str) -> dict[str, object]:
    """Check a prompt for common missing ingredients with keyword matching."""
    if not isinstance(prompt, str) or not prompt.strip():
        raise ValueError("Prompt must be a non-empty string.")
    checks = {key: _has(pattern, prompt) for key, (pattern, _) in _AUDIT_CHECKS.items()}
    missing = [key for key, passed in checks.items() if not passed]
    score = round(sum(checks.values()) / len(checks) * 100)
    return {
        "score": score,
        "checks": checks,
        "missing": missing,
        "suggestions": [_AUDIT_CHECKS[key][1] for key in missing],
        "note": (
            "Keyword check only. A missing keyword does not prove the prompt "
            "lacks that information."
        ),
    }
