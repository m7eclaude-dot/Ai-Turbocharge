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
    with pytest.raises(ValueError, match="Unknown mode"):
        compress_prompt("hello", "turbo")  # type: ignore[arg-type]


def test_ponytail_removes_filler():
    result = compress_prompt("Please create an application, basically, for students.", "ponytail")
    assert result.compressed == "Create an application, for students."


def test_ponytail_keeps_words_that_carry_meaning():
    text = "This is not very important, and don't just delete it."
    assert compress_prompt(text, "ponytail").compressed == text


def test_in_order_to_becomes_to():
    result = compress_prompt("Use a cache in order to speed up reads.", "ponytail")
    assert result.compressed == "Use a cache to speed up reads."


def test_lead_in_phrase_keeps_sentence_capitalised():
    text = "I want you to summarise the log. Then I would like you to fix it."
    result = compress_prompt(text, "ponytail")
    assert result.compressed == "Summarise the log. Then fix it."


def test_trailing_please_leaves_no_stray_comma():
    assert compress_prompt("Build it, please.", "ponytail").compressed == "Build it."


def test_ponytail_keeps_code_indentation_and_fences():
    prompt = (
        "Please fix this:\n"
        "```python\n"
        "def f(x):\n"
        "    if x:   # really   important\n"
        "        return  1\n"
        "```\n"
        "Basically   just that."
    )
    out = compress_prompt(prompt, "ponytail").compressed
    assert "```python\ndef f(x):\n    if x:   # really   important\n        return  1\n```" in out
    assert out.startswith("Fix this:")


def test_inline_code_is_untouched():
    out = compress_prompt("Please run `make   sure that  x` now.", "ponytail").compressed
    assert "`make   sure that  x`" in out


def test_unterminated_fence_is_treated_as_code():
    prompt = "Please look:\n```\n  keep   this"
    assert compress_prompt(prompt, "ponytail").compressed.endswith("```\n  keep   this")


def test_caveman_shortens_and_keeps_line_breaks():
    result = compress_prompt("Create an application with a database.\nUsing Python.", "caveman")
    assert result.compressed == "Build an app + a database.\nVia Python."


def test_caveman_leaves_code_alone():
    prompt = "Create it with:\n```\nwith open(f) as h:\n    pass\n```"
    out = compress_prompt(prompt, "caveman").compressed
    assert "with open(f) as h:\n    pass" in out


def test_automatic_mode_is_ponytail_and_reports_it():
    automatic = compress_prompt("Please create an application.", "automatic")
    ponytail = compress_prompt("Please create an application.", "ponytail")
    assert automatic.compressed == ponytail.compressed
    assert (automatic.mode, automatic.applied_mode) == ("automatic", "ponytail")


def test_savings_never_negative():
    assert compress_prompt("ok", "caveman").estimated_savings_percent >= 0


def test_token_estimate_empty():
    assert estimate_tokens("") == 0


def test_token_estimate_is_nonzero_for_nonempty_text():
    assert estimate_tokens("x") == 1


def test_token_estimate_is_chars_over_four():
    assert estimate_tokens("a" * 40) == 10


def test_brainstorm_asks_about_missing_basics():
    result = brainstorm("A tool to organize my notes")
    assert result["mentioned"] == {"audience": False, "platform": False, "features": False}
    assert len(result["questions"]) == 4


def test_brainstorm_skips_questions_already_answered():
    result = brainstorm("A web app for students that must support offline mode")
    assert result["mentioned"] == {"audience": True, "platform": True, "features": True}
    assert len(result["questions"]) == 1  # constraints are always asked


def test_brainstorm_does_not_match_inside_words():
    # "happen" contains "app", "platform" contains "for".
    assert brainstorm("Make things happen on any platform")["mentioned"]["platform"] is False


def test_brainstorm_rejects_empty():
    with pytest.raises(ValueError):
        brainstorm("  ")


def test_compare_has_three_modes():
    assert set(compare_modes("Build a small app")) == {"off", "ponytail", "caveman"}


def test_audit_prompt_reports_missing_sections():
    result = audit_prompt(
        "Build a web app for students. Must use Python. Return JSON. Done when tests pass."
    )
    assert result["checks"]["clear_goal"] is True
    assert result["checks"]["audience"] is True
    assert result["checks"]["constraints"] is True
    assert result["checks"]["output_format"] is True
    assert result["checks"]["success_criteria"] is True
    assert result["missing"] == ["context"]
    assert result["score"] == 83


def test_audit_does_not_match_inside_words():
    # "latest" contains "test", "decode" contains "code", "mustard" contains "must".
    result = audit_prompt("Pass the latest mustard to decode")
    assert result["checks"]["success_criteria"] is False
    assert result["checks"]["output_format"] is False
    assert result["checks"]["constraints"] is False


def test_audit_empty_prompt_scores_zero_checks_missing():
    result = audit_prompt("hmm")
    assert result["score"] == 0
    assert len(result["suggestions"]) == 6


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


def test_stacked_fillers_and_lowercase_input():
    result = compress_prompt("Please, kindly create it. please keep this lowercase.", "ponytail")
    assert result.compressed == "Create it. keep this lowercase."


def test_phrase_swaps_keep_sentence_capital():
    result = compress_prompt("Utilize caching. Make sure that it works.", "ponytail")
    assert result.compressed == "Use caching. Ensure it works."
