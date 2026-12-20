# AI Turbocharger

A provider-independent Python toolkit that exposes brainstorming and prompt-optimization tools to compatible AI clients through the [Model Context Protocol (MCP)](https://modelcontextprotocol.io/).

> This is not a browser/editor extension and does not connect directly to every AI platform. It runs as a local MCP server; each AI client must support MCP and be configured to launch it.

## Install

Requires Python 3.10+.

### Recommended: pipx

```bash
python -m pip install --user pipx
python -m pipx ensurepath
pipx install git+https://github.com/m7eclaude-dot/Ai-Turbocharge.git
```

Restart your terminal, then:

```bash
ai-turbocharger --help
ai-turbocharger compress "Create a Python todo app with SQLite and tests" --mode automatic
```

### Alternative: pip

```bash
python -m pip install git+https://github.com/m7eclaude-dot/Ai-Turbocharge.git
```

## Connect an MCP-compatible AI client

Run `ai-turbocharger-mcp` or add this server entry to your client's MCP configuration:

```json
{
  "mcpServers": {
    "ai-turbocharger": {
      "command": "ai-turbocharger-mcp",
      "args": []
    }
  }
}
```

Some clients require an absolute executable path. Find it with `which ai-turbocharger-mcp` (macOS/Linux) or `where ai-turbocharger-mcp` (Windows). Configuration formats differ by client. Clients without MCP/tool support cannot load it directly.

## Features

- **Ponytail**: concise structured compression while preserving intent.
- **Caveman**: aggressive shorthand compression; use when brevity matters more than natural phrasing.
- **Automatic**: chooses a conservative compression strategy.
- **Off**: returns the original prompt unchanged.
- **Brainstorming**: converts rough ideas into briefs and asks focused questions about missing requirements.
- **Token estimates**: compares approximate original and compressed sizes.\n- **Effort profiles**: portable Quick, Balanced, Deep, and Maximum guidance for clients to apply where supported.

Compression is heuristic and does not guarantee semantic preservation. Token counts are estimates, not exact model-tokenizer counts. Review compressed prompts before using them in high-stakes tasks.

## CLI

```bash
ai-turbocharger compress "Your prompt here" --mode ponytail
ai-turbocharger compress "Your prompt here" --mode caveman
ai-turbocharger compress "Your prompt here" --mode automatic
ai-turbocharger estimate "Your prompt here"
ai-turbocharger brainstorm "An app that helps me study"
ai-turbocharger init
```

The effort profile tool supplies instructions; it cannot override a model provider’s native reasoning controls.\n\n## Development

```bash
git clone https://github.com/m7eclaude-dot/Ai-Turbocharge.git
cd Ai-Turbocharge
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -e ".[dev]"
pytest
```

The core runs locally and makes no model-provider API calls. Prompts are processed in memory by this package.

## License

MIT. See [LICENSE](LICENSE).
