<div align="center">
  <img src="assets/brand-mark.svg" width="88" height="88" alt="AI Turbocharger mark">
  <h1>AI TURBOCHARGER</h1>
  <p><strong>Give OpenCode a smarter prompt toolkit.</strong></p>
  <p>Prompt optimization · Prompt audits · Project planning · OpenCode MCP</p>
  <p>
    <a href="https://www.python.org/">Python 3.10+</a> ·
    <a href="https://modelcontextprotocol.io/">Model Context Protocol</a> ·
    <a href="LICENSE">MIT License</a>
  </p>
</div>

---

AI Turbocharger is an open-source Python toolkit that adds practical prompt and planning tools to **OpenCode** through a local Model Context Protocol (MCP) server. OpenCode launches the server over stdio, so you can run it on your own machine without paying for hosting or exposing a public endpoint.

This project currently targets OpenCode only. It does not call an AI provider API, require an API key, or bypass model/provider limits.

## What it adds to OpenCode

| MCP tool | What it does |
|---|---|
| `compress_prompt_tool` | Compresses wordy prompts while preserving their structure. |
| `compare_compression_modes` | Compares unchanged, conservative, and aggressive variants. |
| `audit_prompt_quality` | Checks goals, audience, context, constraints, output format, and success criteria. |
| `brainstorm_project` | Turns an early idea into a starter brief and useful questions. |
| `estimate_prompt_tokens` | Estimates token count from text length. |
| `get_effort_guidance` | Provides portable guidance for quick, balanced, deep, or maximum-effort work. |

### Compression modes

- **Automatic** — conservative compression.
- **Ponytail** — removes common filler while keeping the prompt readable.
- **Caveman** — aggressive shorthand. Review the result carefully.
- **Off** — returns the original prompt unchanged.

Compression is heuristic. It can remove nuance, so review the output before using it for important work.

## Install

Requirements: Python 3.10+ and [OpenCode](https://opencode.ai/).

Install AI Turbocharger from GitHub:

```bash
python -m pip install "git+https://github.com/m7eclaude-dot/Ai-Turbocharge.git"
```

Register it as a local MCP server:

```bash
opencode mcp add ai-turbocharger -- ai-turbocharger-mcp
```

Then verify the connection:

```bash
opencode mcp list
```

Open OpenCode and run `/mcps` if you want to inspect the server and its tools. The six tools should become available to your OpenCode agent.

### Manual configuration

You can also add this to your OpenCode configuration file:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "mcp": {
    "servers": {
      "ai-turbocharger": {
        "type": "local",
        "command": ["ai-turbocharger-mcp"]
      }
    }
  }
}
```

OpenCode supports local MCP servers over stdio. See the [official MCP server documentation](https://opencode.ai/docs/mcp-servers).

## Use the command-line tools

The package also includes a standalone CLI:

```bash
ai-turbocharger --help
ai-turbocharger compress "Create a study planner with reminders" --mode automatic
ai-turbocharger brainstorm "A homework planner for students"
ai-turbocharger audit "Build a web app for students. Use Python and return JSON."
ai-turbocharger effort deep
```

## Privacy and limitations

- Prompt processing in the core package is local to the server process.
- The package does not call an AI provider API and does not need a provider API key.
- OpenCode sends tool inputs to the local MCP process running on your machine.
- Token counts are estimates, not exact counts from every model tokenizer.
- Compression and prompt auditing are heuristic and cannot guarantee preservation or correctness.
- Effort profiles are guidance only; they cannot change model-native reasoning settings.
- AI Turbocharger is an independent community project and is not affiliated with or endorsed by OpenCode.

## Development

```bash
git clone https://github.com/m7eclaude-dot/Ai-Turbocharge.git
cd Ai-Turbocharge
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -e ".[dev]"
pytest
```

See [CONTRIBUTING.md](CONTRIBUTING.md), [OpenCode setup](docs/CLIENT_SETUP.md), and [CHANGELOG.md](CHANGELOG.md).

## License

MIT. See [LICENSE](LICENSE).
