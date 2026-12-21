# Contributing

## Before opening a pull request

1. For anything bigger than a bug fix, open an issue first so we can agree on the behavior.
2. Keep the core provider-neutral: no vendor API calls in the core package.
3. Keep it local. Nothing in the package should send prompt text anywhere.
4. Add tests for new behavior and for the edge case that prompted the change.
5. Update the README when a command, tool or config option changes.

## Local setup

```bash
git clone https://github.com/m7eclaude-dot/Ai-Turbocharge.git
cd Ai-Turbocharge
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
python -m pip install -e ".[dev]"
ruff check .
pytest
```

The compression code in `src/ai_turbocharger/core.py` is regex based. If you change a rule,
add a test with the exact input and output, including a case where the rule must *not* fire.

## Pull request checklist

- [ ] Tests added or updated
- [ ] `ruff check .` and `pytest` pass
- [ ] Docs updated
- [ ] No secrets or personal prompts in the diff
- [ ] Still works on Python 3.10+
