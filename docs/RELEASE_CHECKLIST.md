# Release checklist

Run through this before tagging a release or uploading to PyPI.

## Automated checks

- [ ] GitHub Actions is green on Python 3.10, 3.11, 3.12 and 3.13, including the `mcp<2` job.
- [ ] `ruff check .` is clean.
- [ ] The stdio test lists all six tools and calls one successfully.
- [ ] `ai-turbocharger --help` and `--version` work from the built wheel in a clean venv.
- [ ] The sdist and wheel both build.

## OpenCode, by hand

Only OpenCode is supported, so test against a real install.

- [ ] Install on a clean machine: `pipx install "git+https://github.com/m7eclaude-dot/Ai-Turbocharge.git"`.
- [ ] `opencode mcp add ai-turbocharger -- ai-turbocharger-mcp` succeeds.
- [ ] `opencode mcp list` shows the server as connected.
- [ ] `/mcps` inside OpenCode lists all six tools.
- [ ] Call `compress_prompt_tool` from an OpenCode session and read the returned JSON.
- [ ] Repeat with the absolute path to `ai-turbocharger-mcp` if PATH lookup differs on that platform.

## Package and repository

- [ ] Move the `Unreleased` changelog entries under the new version and date.
- [ ] Bump `version` in `pyproject.toml` and `src/ai_turbocharger/__init__.py` together.
- [ ] Re-read the README and `docs/CLIENT_SETUP.md` against the current CLI output.
- [ ] Inspect the contents of the wheel and sdist.
- [ ] Publish to PyPI only after everything above passes.
- [ ] Create a GitHub release with a matching tag.
- [ ] Install from PyPI in a fresh venv and run `ai-turbocharger --version`.

## Claims

Don't write "verified with OpenCode" anywhere until the manual section above has been done
on the release candidate.
