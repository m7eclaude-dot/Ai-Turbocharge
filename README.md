<div align="center">
  <img src="assets/brand-mark.svg" width="88" height="88" alt="AI Turbocharger mark">
  <h1>AI TURBOCHARGER</h1>
  <p><strong>A focused toolkit for better AI workflows.</strong></p>
  <p>Prompt compression · Prompt audits · Project brainstorming · MCP tools</p>
  <p>
    <a href="https://www.python.org/">Python 3.10+</a> ·
    <a href="https://modelcontextprotocol.io/">Model Context Protocol</a> ·
    <a href="LICENSE">MIT License</a>
  </p>
</div>

---

AI Turbocharger is a local-first Python toolkit that gives MCP-compatible AI clients a set of practical prompt and planning tools. It runs as a local process and communicates through the Model Context Protocol (MCP).

It is designed to work with clients such as **OpenAI Codex** and **Claude Code**. It is not a browser extension, does not require a provider API key, and does not claim compatibility with products that cannot connect to local MCP servers.

## What it does

| Capability | Description |
|---|---|
| Prompt compression | Shortens wordy prompts while retaining their structure. |
| Compression comparison | Compares unchanged, conservative, and aggressive variants. |
| Prompt audit | Checks for goal, audience, context, constraints, output format, and success criteria. |
| Project brainstorming | Turns an early idea into a starter brief and useful questions. |
| Token estimation | Provides a rough estimate based on text length. |
| Effort guidance | Produces portable guidance for quick, balanced, deep, or maximum-effort work. |

### Compression modes

- **Automatic** — conservative compression.
- **Ponytail** — removes common filler while keeping the prompt readable.
- **Caveman** — aggressive shorthand. Review the result carefully.
- **Off** — returns the original prompt unchanged.

Compression is heuristic. It can remove nuance, so review the output before using it for important work.

## Installation

Requires Python 3.10 or newer.

The recommended installation method is [pipx](https://pipx.pypa.io/), which keeps the application isolated:

```bash
python -m pip install --user pipx
python -m pipx ensurepath
pipx install git+https://github.com/m7eclaude-dot/Ai-Turbocharge.git
```

Restart the terminal if needed, then verify the commands:

```bash
ai-turbocharger --help
ai-turbocharger --version
```

To update later:

```bash
pipx upgrade ai-turbocharger
```

## Connect to OpenAI Codex

Codex supports local stdio MCP servers. After installing AI Turbocharger, run:

```bash
codex mcp add ai-turbocharger -- ai-turbocharger-mcp
codex mcp list
```

Restart Codex if it is already running. In the Codex interface, use `/mcp` to inspect connected servers.

You can also add this to `~/.codex/config.toml`:

```toml
[mcp_servers.ai-turbocharger]
command = "ai-turbocharger-mcp"
args = []
```

Codex configuration is documented in the [official Codex MCP guide](https://developers.openai.com/codex/mcp/).

## Connect to Claude Code

After installation, add AI Turbocharger as a user-level stdio MCP server:

```bash
claude mcp add --transport stdio --scope user ai-turbocharger -- ai-turbocharger-mcp
claude mcp list
```

Inside Claude Code, run `/mcp` to inspect the connection.

For project-level configuration, create a `.mcp.json` file in the project root:

```json
{
  "mcpServers": {
    "ai-turbocharger": {
      "type": "stdio",
      "command": "ai-turbocharger-mcp",
      "args": []
    }
  }
}
```

Claude Code may ask you to approve a project-scoped server. See the [official Claude Code MCP guide](https://docs.anthropic.com/en/docs/claude-code/mcp).

## Available MCP tools

The server currently exposes six tools:

| Tool | Purpose |
|---|---|
| `compress_prompt_tool` | Compress a prompt using a selected mode. |
| `brainstorm_project` | Expand an idea into a starter brief. |
| `estimate_prompt_tokens` | Estimate prompt size. |
| `compare_compression_modes` | Compare compression outputs. |
| `audit_prompt_quality` | Identify common missing prompt ingredients. |
| `get_effort_guidance` | Return portable effort guidance. |

The effort tool returns instructions for the client to consider. It cannot change a model's private or provider-controlled reasoning settings.

## Command-line examples

```bash
# Compress a prompt
ai-turbocharger compress "Please create a Python application with a database and automated tests" --mode ponytail

# Compare compression modes
ai-turbocharger compress "Build a cross-platform app with offline support" --mode caveman

# Brainstorm a project
ai-turbocharger brainstorm "A homework planner for students"

# Audit a prompt
ai-turbocharger audit "Build a web app for students. Use Python and return JSON."

# Get effort guidance
ai-turbocharger effort deep

# Print generic MCP setup information
ai-turbocharger init
```

## Privacy and limitations

- Prompt processing in the core package is local.
- The package does not call an AI provider API.
- No provider API key or AI Turbocharger account is required.
- Your MCP client is a separate application and may have its own telemetry, logging, or data policies.
- Token counts are estimates, not exact counts from every model tokenizer.
- Compression and prompt auditing are heuristic and cannot guarantee preservation or correctness.
- MCP availability depends on the client, version, operating system, and installation environment.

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

See [CONTRIBUTING.md](CONTRIBUTING.md), [client setup](docs/CLIENT_SETUP.md), and [CHANGELOG.md](CHANGELOG.md).

## License

MIT. See [LICENSE](LICENSE).
