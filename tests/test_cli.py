import io
import json

import pytest

from ai_turbocharger import __version__
from ai_turbocharger.cli import main


def test_compress_prints_text_and_estimate(capsys):
    assert main(["compress", "Please build it."]) == 0
    captured = capsys.readouterr()
    assert captured.out.strip() == "Build it."
    assert "Estimated tokens" in captured.err


def test_compress_json_is_valid(capsys):
    assert main(["compress", "Please build it.", "--mode", "caveman", "--json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert data["applied_mode"] == "caveman"
    assert data["compressed"] == "Build it."


def test_empty_prompt_is_a_clean_error_not_a_traceback(capsys):
    assert main(["compress", "  "]) == 2
    captured = capsys.readouterr()
    assert captured.err.startswith("error: ")
    assert captured.out == ""


def test_dash_reads_stdin(monkeypatch, capsys):
    monkeypatch.setattr("sys.stdin", io.StringIO("Please   build it."))
    assert main(["compress", "-"]) == 0
    assert capsys.readouterr().out.strip() == "Build it."


def test_audit_outputs_json(capsys):
    assert main(["audit", "Build a thing."]) == 0
    assert "score" in json.loads(capsys.readouterr().out)


def test_effort_defaults_to_balanced(capsys):
    assert main(["effort"]) == 0
    assert json.loads(capsys.readouterr().out)["level"] == "balanced"


def test_init_mentions_the_register_command(capsys):
    assert main(["init"]) == 0
    assert "opencode mcp add ai-turbocharger -- ai-turbocharger-mcp" in capsys.readouterr().out


def test_version_flag(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    assert __version__ in capsys.readouterr().out
