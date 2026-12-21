# Connect AI Turbocharger to OpenCode

AI Turbocharger runs as a local MCP server over stdio. OpenCode starts the process for you, so you do not need a hosted server, public HTTPS URL, Docker, or an API key.

## Requirements

- Python 3.10 or newer.
- [OpenCode](https://opencode.ai/) installed and available in your terminal.

## 1. Install AI Turbocharger

With [pipx](https://pipx.pypa.io/), which keeps the command on your PATH regardless of which project you are in:

```bash
pipx install "git+https://github.com/m7eclaude-dot/Ai-Turbocharge.git"
```

Or with pip:

```bash
python -m pip install "git+https://github.com/m7eclaude-dot/Ai-Turbocharge.git"
```

OpenCode starts `ai-turbocharger-mcp` itself, so that command has to be on the PATH OpenCode sees. Check with `which ai-turbocharger-mcp` (`where` on Windows).

## 2. Register the MCP server

Run:

```bash
opencode mcp add ai-turbocharger -- ai-turbocharger-mcp
```

This registers a local stdio server in your OpenCode configuration.

You can check its status with:

```bash
opencode mcp list
```

Inside OpenCode, run `/mcps` to inspect the configured server and its connection.

## 3. Manual configuration (optional)

Add the following server entry to your OpenCode configuration:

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

OpenCode's configuration supports local MCP servers with a command array. See the [official OpenCode MCP documentation](https://opencode.ai/docs/mcp-servers) for configuration locations and options.

## 4. Try the tools

Ask your OpenCode agent to:

- "Audit this prompt and tell me what is missing: …"
- "Compress this prompt conservatively without losing any requirements: …"
- "Compare the compression modes for this prompt: …"
- "Turn this idea into a project brief: …"
- "Estimate the token count of this text: …"

## Available tools

- `compress_prompt_tool`
- `brainstorm_project`
- `estimate_prompt_tokens`
- `compare_compression_modes`
- `audit_prompt_quality`
- `get_effort_guidance`

## Troubleshooting

- **Server command not found:** ensure the Python Scripts directory containing `ai-turbocharger-mcp` is on the PATH used by OpenCode, or use the full executable path in the OpenCode command array.
- **Server does not start:** run `ai-turbocharger-mcp` directly in a terminal to check for Python or dependency errors.
- **No tools appear:** run `opencode mcp list`, then use `/mcps` inside OpenCode and inspect the server status.
- **Wrong Python environment:** install the package into the same environment whose executable OpenCode launches.

## Security

The MCP server runs locally under your operating-system account and receives the prompt text and arguments OpenCode sends to its tools. Only install software you trust, keep dependencies updated, and avoid logging sensitive prompt contents.
