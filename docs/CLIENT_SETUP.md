# Connect AI Turbocharger to Codex and Claude Code

AI Turbocharger is a local Model Context Protocol (MCP) server that uses standard input/output (stdio). Install it once, then connect it to each compatible client.

## 1. Install

Requires Python 3.10 or newer.

```bash
python -m pip install --user pipx
python -m pipx ensurepath
pipx install git+https://github.com/m7eclaude-dot/Ai-Turbocharge.git
```

Restart the terminal if needed. Check that the command is available:

```bash
ai-turbocharger-mcp
```

The command starts the server and waits for an MCP client. Use Ctrl+C to stop a manual test. Do not leave a manually started copy running while the client is also trying to launch it.

If the executable is not found, locate it with `where ai-turbocharger-mcp` on Windows or `which ai-turbocharger-mcp` on macOS/Linux. Use the full path in the client configuration if necessary.

## 2. OpenAI Codex

Add the server from a terminal:

```bash
codex mcp add ai-turbocharger -- ai-turbocharger-mcp
codex mcp list
```

Restart Codex if it is already open. In the Codex interface, use `/mcp` to inspect available MCP servers and tools.

Alternatively, add this entry to `~/.codex/config.toml`:

```toml
[mcp_servers.ai-turbocharger]
command = "ai-turbocharger-mcp"
args = []
```

If Codex cannot resolve the command, replace it with the absolute executable path. Codex supports project-scoped configuration in `.codex/config.toml` for trusted projects as well.

Official documentation: https://developers.openai.com/codex/mcp/

## 3. Claude Code

Add a user-scoped server:

```bash
claude mcp add --transport stdio --scope user ai-turbocharger -- ai-turbocharger-mcp
claude mcp list
claude mcp get ai-turbocharger
```

Restart or reopen Claude Code, then run `/mcp` to inspect the server.

For a project-scoped connection, create `.mcp.json` in the project root:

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

Claude Code may request approval for a project-scoped server. Review the configuration before approving it. Use an absolute executable path if the command is not found.

Official documentation: https://docs.anthropic.com/en/docs/claude-code/mcp

## 4. Available tools

The server exposes six MCP tools:

- `compress_prompt_tool`
- `brainstorm_project`
- `estimate_prompt_tokens`
- `compare_compression_modes`
- `audit_prompt_quality`
- `get_effort_guidance`

## Compatibility notes

- The client must support local stdio MCP servers.
- This setup does not make the tool available to every AI website or application.
- Codex and Claude Code configuration formats are different; use the section for the client you are configuring.
- Effort guidance is a portable instruction profile. It cannot override model-native reasoning settings.
- Token estimates and prompt audits are heuristic. Compression may remove nuance; review its output.
- The MCP client is a separate application and may have its own data handling and telemetry policies.
