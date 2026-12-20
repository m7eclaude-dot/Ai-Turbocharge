# Connect AI Turbocharger to your AI client

AI Turbocharger is an MCP server. It is not tied to a specific model vendor, but the client application must support MCP servers.

## 1. Install

```bash
pipx install git+https://github.com/m7eclaude-dot/Ai-Turbocharge.git
```

If your system does not recognize `pipx`, install it first:

```bash
python -m pip install --user pipx
python -m pipx ensurepath
```

## 2. Find the executable

- macOS/Linux: `which ai-turbocharger-mcp`
- Windows: `where ai-turbocharger-mcp`

If the command is not found, restart your terminal after `pipx ensurepath`.

## 3. Add an MCP server

Use your AI client's official MCP configuration screen or file. A common stdio configuration shape is:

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

Some clients require an absolute path for `command`, and some use a different configuration location or schema. Follow the client vendor's current documentation.

## 4. Verify

Restart or refresh the client. It should discover these tools:

- `compress_prompt_tool`
- `brainstorm_project`
- `estimate_prompt_tokens`
- `compare_compression_modes`
- `audit_prompt_quality`\n- `set_reasoning_effort`

## Important compatibility note

MCP support varies across AI products, versions, and plans. A product that only accepts browser extensions, custom GPT instructions, or API integrations cannot necessarily load a local MCP server. This project does not claim universal compatibility with every AI app.
