# Changelog

All notable changes to AI Turbocharger are documented here.

## Unreleased

### Changed
- Replaced the previous visual identity with a monochrome geometric mark and wordmark.
- Rebuilt the README around installation, capabilities, and client setup.
- Added dedicated OpenAI Codex and Claude Code connection instructions.
- Corrected the CLI implementation and aligned the MCP server with the documented tool list.
- Clarified that effort profiles are guidance and do not control model-native reasoning settings.
- Raised the minimum supported MCP SDK version to 1.28 while keeping the v1 compatibility boundary.

### Added
- Six MCP tools: prompt compression, brainstorming, token estimation, compression comparison, prompt auditing, and effort guidance.
- Expanded unit tests for effort profiles and automatic compression behavior.
- An MCP stdio protocol smoke test that lists the server's tools and calls a real tool.
- CI checks for Python compilation, CLI availability, and source/wheel builds.
- A release checklist covering CI, clean installs, Codex, Claude Code, and PyPI.

## [0.1.0] - 2026-12-21

### Added
- Initial Python package and terminal commands.
- Local stdio MCP server.
- Ponytail, Caveman, Automatic, and Off prompt modes.
- Brainstorming, prompt-quality auditing, token estimation, and compression comparison tools.
- Portable reasoning-effort profiles.
- GitHub Actions test workflow and contribution templates.
