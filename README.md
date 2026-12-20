<div align="center">
  <img src="assets/brand-mark.svg" width="88" height="88" alt="AI Turbocharger mark">
  <h1>AI TURBOCHARGER</h1>
  <p><strong>A focused toolkit for a more capable ChatGPT workflow.</strong></p>
  <p>Prompt optimization · Prompt audits · Project planning · ChatGPT MCP app</p>
  <p>
    <a href="https://www.python.org/">Python 3.10+</a> ·
    <a href="https://modelcontextprotocol.io/">Model Context Protocol</a> ·
    <a href="LICENSE">MIT License</a>
  </p>
</div>

---

Website: **https://m7eclaude-dot.github.io/Ai-Turbocharge/** (GitHub Pages deployment)\n\nAI Turbocharger is a Python toolkit designed specifically to extend **ChatGPT** with practical prompt and planning tools. It exposes its capabilities through a remote Model Context Protocol (MCP) server that ChatGPT can connect to as a custom app/plugin where the account and workspace support custom MCP connections.

This is a ChatGPT-focused project. It is not a browser extension, does not call an AI provider API, and does not bypass ChatGPT plan or workspace restrictions.

## What it adds to ChatGPT

| Tool | Description |
|---|---|
| Prompt compression | Shortens wordy prompts while retaining their structure. |
| Compression comparison | Compares unchanged, conservative, and aggressive variants. |
| Prompt audit | Checks goal, audience, context, constraints, output format, and success criteria. |
| Project brainstorming | Turns an early idea into a starter brief and useful questions. |
| Token estimation | Provides a rough estimate based on text length. |
| Effort guidance | Produces portable guidance for quick, balanced, deep, or maximum-effort work. |

### Compression modes

- **Automatic** — conservative compression.
- **Ponytail** — removes common filler while keeping the prompt readable.
- **Caveman** — aggressive shorthand. Review the result carefully.
- **Off** — returns the original prompt unchanged.

Compression is heuristic. It can remove nuance, so review the output before using it for important work.

## Connect to ChatGPT

ChatGPT connects to remote MCP servers over HTTPS. A local stdio process by itself is not a ChatGPT web connection.

1. Deploy AI Turbocharger to a host that provides a stable public HTTPS URL.
2. Make sure the server is reachable at the MCP endpoint, normally `https://YOUR-DOMAIN/mcp`.
3. In ChatGPT, open **Plugins**, select **Add custom MCP server**, and enter the server name and HTTPS MCP URL.
4. Review the permissions and risk notice, create the app, and enable the tools you want.
5. Start a chat, type `@`, select AI Turbocharger, and ask it to audit or optimize a prompt.

**Availability note:** Custom MCP connections depend on your ChatGPT plan, workspace permissions, and current product availability. OpenAI currently documents custom MCP connections for supported Business and Enterprise/Edu workspaces. Check the official [ChatGPT custom MCP guide](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt) before deploying.

## Deploy

The server uses the Python MCP SDK's Streamable HTTP transport for ChatGPT.

### Docker

```bash
docker build -t ai-turbocharger .
docker run --rm -p 8000:8000 ai-turbocharger
```

Your hosting provider must expose port 8000 behind HTTPS. Set `PORT` if your platform supplies a different port.

### Run locally for development

```bash
python -m pip install -e ".[dev]"
python -m ai_turbocharger.server
```

The module entry point runs stdio for automated development tests. The installed `ai-turbocharger-mcp` command starts the Streamable HTTP service intended for deployment.

## Available MCP tools

- `compress_prompt_tool`
- `brainstorm_project`
- `estimate_prompt_tokens`
- `compare_compression_modes`
- `audit_prompt_quality`
- `get_effort_guidance`

The effort tool returns guidance for ChatGPT to consider. It cannot change private model settings or override ChatGPT's native reasoning controls.

## Command-line utilities

The local CLI can be used to prepare prompts before pasting them into ChatGPT:

```bash
ai-turbocharger --help
ai-turbocharger compress "Create a study planner with reminders" --mode automatic
ai-turbocharger brainstorm "A homework planner for students"
ai-turbocharger audit "Build a web app for students. Use Python and return JSON."
ai-turbocharger effort deep
```

## Privacy and limitations

- Prompt processing in the core package is local to the server process.
- The package does not call an AI provider API.
- The package does not need a provider API key.
- When connected to ChatGPT, prompts and tool inputs are processed according to the connected ChatGPT account's settings and policies.
- A deployed server receives the tool inputs ChatGPT sends to it. Operate it only on infrastructure you trust.
- Token counts are estimates, not exact counts from every model tokenizer.
- Compression and prompt auditing are heuristic and cannot guarantee preservation or correctness.
- AI Turbocharger is an independent community project, not an OpenAI product or an OpenAI-approved integration.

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

See [CONTRIBUTING.md](CONTRIBUTING.md), [ChatGPT setup](docs/CLIENT_SETUP.md), and [CHANGELOG.md](CHANGELOG.md).

## License

MIT. See [LICENSE](LICENSE).
