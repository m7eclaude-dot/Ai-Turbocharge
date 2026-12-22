# Changelog

## Unreleased

### Added
- A 45-second demo video (`assets/demo.mp4`) and its Remotion source in `video/`.

### Fixed
- Compression no longer strips indentation or collapses spacing inside fenced code blocks or
  inline code. Both are now skipped entirely.
- Caveman mode keeps line breaks instead of flattening the prompt onto one line.
- "in order to" now becomes "to" instead of being deleted, which used to leave broken
  sentences ("use it in order to test" became "use it test").
- Removing a filler word at the start of a sentence now recapitalises the next word, and no
  longer leaves stray commas (`"application, basically, for"`, `"Build it, please."`).
- Ponytail no longer drops "very", "really" and "just". Removing them could flip meaning
  ("not very important" became "not important").
- `audit` and `brainstorm` matched keywords inside other words ("latest" counted as "test",
  "happen" as "app"). They now match whole words.
- The server no longer takes `HOST`/`PORT` from the environment or binds `0.0.0.0`. It only
  speaks stdio, and a non-numeric `PORT` used to crash it at import.
- The CLI prints `error: ...` and exits with status 2 on bad input instead of a traceback.

### Changed
- `brainstorm_project` no longer returns the placeholder fields `working_title`, `problem`
  and `proposed_direction`, which only repeated the input. It returns `idea`, `mentioned`
  (which of audience, platform and features the text covers), `questions` and `next_step`.
- Compression results include `applied_mode`, so `automatic` reports that it ran `ponytail`.
- `ai-turbocharger compress`, `estimate`, `brainstorm` and `audit` read from stdin when the
  text argument is `-`.
- Supports `mcp` 1.x and 2.x (`mcp>=1.28,<3`).
- CI runs `ruff`, adds an `mcp<2` job, and no longer runs twice on pull request branches.
- Release checklist is about OpenCode now, not Codex and Claude Code.

### Earlier in this cycle
- Refocused the project on OpenCode with a local stdio MCP server.
- Replaced ChatGPT connection and deployment instructions with OpenCode setup.
- Removed the remote HTTP deployment workflow.

## [0.1.0] - 2026-12-21

### Added
- Initial Python package and terminal commands.
- Local stdio MCP server.
- Ponytail, Caveman, Automatic and Off prompt modes.
- Brainstorming, prompt auditing, token estimation and compression comparison tools.
- Effort profiles.
- GitHub Actions test workflow and contribution templates.
