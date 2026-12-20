# Release checklist

Use this checklist before publishing a tagged release or uploading a package to PyPI.

## Automated checks

- [ ] GitHub Actions passes on Python 3.10, 3.11, 3.12, and 3.13.
- [ ] The MCP stdio smoke test discovers all six tools and successfully calls a tool.
- [ ] The CLI help and version commands work from an installed package.
- [ ] A source distribution and wheel build successfully.
- [ ] The built wheel installs into a clean environment.

## Client compatibility

- [ ] Install from the Git repository using pipx on a clean machine.
- [ ] Connect from Codex using `codex mcp add ai-turbocharger -- ai-turbocharger-mcp`.
- [ ] Confirm Codex reports the server and all six tools.
- [ ] Call at least one tool from Codex and inspect the returned result.
- [ ] Connect from Claude Code using `claude mcp add --transport stdio --scope user ai-turbocharger -- ai-turbocharger-mcp`.
- [ ] Confirm Claude Code reports the server and all six tools.
- [ ] Call at least one tool from Claude Code and inspect the returned result.
- [ ] Repeat with an absolute executable path if PATH lookup differs by platform.

## Package and repository

- [ ] Review the changelog and choose the release version.
- [ ] Confirm the MIT license and project metadata are correct.
- [ ] Review the README, setup guide, security policy, and contribution guide.
- [ ] Build and inspect both wheel and source distribution.
- [ ] Publish to PyPI only after all required checks pass.
- [ ] Create a GitHub release with matching tag and release notes.
- [ ] Verify installation from PyPI in a fresh virtual environment.

## Release policy

Do not mark the project as production-ready merely because the package builds. The client checks above require actual Codex and Claude Code installations. Do not claim either integration has been manually verified until it has been tested in that client.
