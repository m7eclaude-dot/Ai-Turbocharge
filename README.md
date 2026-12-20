<div align="center">

# ⚡ AI Turbocharger

### Give every MCP-compatible AI a better starting point.

**Brainstorm smarter. Compress prompts. Compare token estimates. Shape the effort.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![MCP](https://img.shields.io/badge/Protocol-MCP-6E56CF)](https://modelcontextprotocol.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Tests](https://github.com/m7eclaude-dot/Ai-Turbocharge/actions/workflows/tests.yml/badge.svg)](https://github.com/m7eclaude-dot/Ai-Turbocharge/actions/workflows/tests.yml)

[Install](#-install) · [Features](#-what-it-does) · [Connect an-ai-client](docs/CLIENT_SETUP.md) · [Contribute](CONTRIBUTING.md)

</div>

---

AI Turbocharger is a local-first Python toolkit that exposes reusable prompt and brainstorming tools to AI applications through the **Model Context Protocol (MCP)**.

Instead of building a separate extension for every AI product, connect one MCP server to any client that supports MCP. Your AI client remains the model interface; Turbocharger supplies extra tools.

> **Compatibility, honestly:** this works with MCP-compatible clients that allow local stdio servers. It does not magically integrate with every AI website or app. Each client must support MCP and may have its own setup requirements.

## ⚡ Install

Requires Python 3.10 or newer.

**Recommended — isolated install with pipx:**

```bash
python -m pip install --user pipx
python -m pipx ensurepath
pipx install git+https://github.com/m7eclaude-dot/Ai-Turbocharge.git
```

Restart your terminal, then:

```bash
ai-turbocharger --help
ai-turbocharger-mcp
```

**Or install with pip:**

```bash
python -m pip install git+https://github.com/m7eclaude-dot/Ai-Turbocharge.git
```

## 🚀 What it does

| Tool | What you get |
|---|---|
| **Ponytail** | Tightens wordy prompts while keeping their natural structure. |
| **Caveman** | Turns prompts into ultra-compact shorthand. Review carefully: this mode is intentionally aggressive. |
| **Automatic** | Uses conservative compression by default. |
| **Off** | Leaves the prompt untouched. |
| **Brainstorm** | Turns a rough idea into a starter brief and asks useful clarifying questions. |
| **Token estimate** | Estimates prompt size and compares compression results. |
| **Prompt audit** | Checks for a clear goal, audience, context, constraints, output format, and success criteria. |\n| **Effort profiles** | Creates Quick, Balanced, Deep, and Maximum guidance for clients to apply where supported. |

### Try it in your terminal

```bash
# Compare a normal prompt with a concise version
ai-turbocharger compress "Please create a Python application with a database and automated tests" --mode ponytail

# Go full caveman
ai-turbocharger compress "Build a cross-platform application with offline support" --mode caveman

# Turn an idea into a project starting point
ai-turbocharger brainstorm "An app that helps students organize homework"

# Get a deeper-work instruction profile
ai-turbocharger audit "Build a web app for students. Must use Python. Return JSON."\nai-turbocharger effort maximum

# Print MCP setup instructions
ai-turbocharger init
```

## 🔌 Connect your AI

Start the server:

```bash
ai-turbocharger-mcp
```

Add a stdio server entry to your AI client's MCP configuration (the exact file and format depend on the client):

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

If the client cannot find the command, use its absolute path:

- macOS/Linux: `which ai-turbocharger-mcp`
- Windows: `where ai-turbocharger-mcp`

**[Read the client setup guide →](docs/CLIENT_SETUP.md)**

Once connected, the server exposes:

- `compress_prompt_tool`
- `brainstorm_project`
- `estimate_prompt_tokens`
- `compare_compression_modes`
- `audit_prompt_quality`\n- `set_reasoning_effort`

## 🧠 Built for choice, not lock-in

AI Turbocharger does not require an OpenAI, Anthropic, Google, or other model-provider API key. It runs its core transformations locally and exposes tools over MCP. Your chosen AI client decides when to call them.

Reasoning profiles are portable instructions, **not** a way to override a model's private reasoning settings. A client or model may ignore them.

## 🔒 Privacy by design

- No model-provider API calls in the core package.
- No account required by this tool.
- Prompt processing happens locally in the Python process.
- Your MCP client is a separate application and may have its own telemetry, logs, or data policies. Check those before sending sensitive material.

## ⚠️ A note about token savings

Token counts are rough estimates based on text length, not exact counts from every model's tokenizer. Compression is heuristic and cannot guarantee that every nuance survives. Always review compressed prompts, especially code requirements, safety constraints, legal text, and other high-stakes instructions.

## 🛠️ Development

```bash
git clone https://github.com/m7eclaude-dot/Ai-Turbocharge.git
cd Ai-Turbocharge
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -e ".[dev]"
pytest
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines and [CHANGELOG.md](CHANGELOG.md) for changes.

## 🗺️ Roadmap

- [x] Python CLI and MCP server foundation
- [x] Ponytail, Caveman, Automatic, and Off modes
- [x] Brainstorming, prompt-audit, and effort-profile tools
- [x] CI test workflow and contribution templates
- [ ] Model-aware token counting through optional tokenizer integrations
- [ ] User-defined compression rules and protected phrases
- [ ] Prompt quality checks for missing requirements and contradictions
- [ ] More client-specific setup guides, verified against current client docs

Have an idea? [Open a feature request](https://github.com/m7eclaude-dot/Ai-Turbocharge/issues/new?template=feature_request.yml).

## 🤝 Help build it

AI Turbocharger is an early open-source project. Bug reports, tests, documentation improvements, and thoughtful feature ideas are welcome.

- [Report a bug](https://github.com/m7eclaude-dot/Ai-Turbocharge/issues/new?template=bug_report.yml)
- [Request a feature](https://github.com/m7eclaude-dot/Ai-Turbocharge/issues/new?template=feature_request.yml)
- [Contributing guide](CONTRIBUTING.md)

If this project saves you time, consider giving it a ⭐ on GitHub and sharing it with someone who works with AI tools.

## License

MIT — see [LICENSE](LICENSE).
