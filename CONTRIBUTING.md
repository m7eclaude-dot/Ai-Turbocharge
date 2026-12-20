# Contributing to AI Turbocharger

Thanks for helping make AI workflows more useful and portable.

## Before opening a pull request

1. Open an issue for a substantial feature so we can agree on the behavior.
2. Keep the core provider-neutral: no vendor-specific API calls in the core package.
3. Keep the default workflow local-first and avoid collecting prompt contents.
4. Add tests for new behavior and edge cases.
5. Update the README when changing commands, tools, or configuration.

## Local setup

```bash
git clone https://github.com/m7eclaude-dot/Ai-Turbocharge.git
cd Ai-Turbocharge
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -e ".[dev]"
pytest
```

## Pull request checklist

- [ ] Tests added or updated
- [ ] Existing tests pass
- [ ] Documentation updated
- [ ] No secrets, credentials, or personal prompt data added
- [ ] Changes remain compatible with Python 3.10+
