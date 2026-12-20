import pytest

from ai_turbocharger.core import (
    audit_prompt,
    brainstorm,
    compare_modes,
    compress_prompt,
    estimate_tokens,
)
from ai_turbocharger.effort import get_effort_profile


def test_off_mode_preserves_exact_text():
    prompt = "  Keep this exactly.  "
    assert compress_prompt(prompt, "off").compressed == prompt


def test_empty_prompt_rejected():
    with pytest.raises(ValueError):
        compress_prompt("   ")


def test_unknown_mode_rejected():
    with pytest.raises(ValueError):
        compress_prompt("hello", "turbo")  # type: ignore[arg-type]


def test_ponytail_removes_filler():
    result = compress_prompt("Please create an application, basically, for students.", "ponytail")
    assert "Please" not in result.compressed
    assert "application" in result.compressed


def test_caveman_is_available():
    result = compress_prompt("Create an application with a database.", "caveman")
    assert "build" in result.compressed
    assert "+" in result.compressed


def test_automatic_mode_is_conservative():
    automatic = compress_prompt("Please create an application.", "automatic")
    ponytail = compress_prompt("Please create an application.", "ponytail")
    assert automatic.compressed == ponytail.compressed


def test_token_estimate_empty():
    assert estimate_tokens("") == 0


def test_token_estimate_is_nonzero_for_nonempty_text():
    assert estimate_tokens("x") == 1


def test_brainstorm_returns_questions():
    result = brainstorm("A tool to organize my notes")
    assert result["questions"]
    assert result["proposed_direction"]


def test_compare_has_three_modes():
    assert set(compare_modes("Build a small app")) == {"off", "ponytail", "caveman"}


def test_audit_prompt_reports_missing_sections():
    result = audit_prompt(
        "Build a web app for students. Must use Python. Return JSON. Done when tests pass."
    )
    assert result["score"] > 0
    assert "suggestions" in result
    assert result["checks"]["clear_goal"] is True


def test_audit_rejects_empty_prompt():
    with pytest.raises(ValueError):
        audit_prompt(" ")


@pytest.mark.parametrize("level", ["quick", "balanced", "deep", "maximum"])
def test_effort_profile_has_portable_guidance(level):
    result = get_effort_profile(level)
    assert result["level"] == level
    assert result["guidance"]
    assert result["best_for"]


def test_unknown_effort_level_rejected():
    with pytest.raises(ValueError):
        get_effort_profile("impossible")  # type: ignore[arg-type]
