# Connect AI Turbocharger to ChatGPT

AI Turbocharger is a remote MCP server. ChatGPT's web app connects to a reachable HTTPS MCP endpoint; it cannot connect directly to a process running only on your computer.

## Requirements

- A deployed AI Turbocharger server with a stable public HTTPS URL.
- A ChatGPT account/workspace that permits custom MCP connections.
- Permission to create or add custom apps in that workspace.

Custom MCP availability and publishing permissions vary by plan and workspace. Check the current [OpenAI Help Center guide](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt).

## 1. Deploy the server

Build and run the included Docker image:

```bash
docker build -t ai-turbocharger .
docker run --rm -p 8000:8000 ai-turbocharger
```

Deploy the image to a host that supports long-lived HTTP services. Configure the host to expose port 8000 over HTTPS. The MCP endpoint is:

```text
https://YOUR-DOMAIN/mcp
```

Do not use a private localhost URL in ChatGPT. Do not expose a development server publicly without reviewing its security and access controls.

## 2. Add it in ChatGPT

1. Open ChatGPT on the web.
2. Open **Plugins**.
3. Select the plus button, then **Add custom MCP server**.
4. Name it **AI Turbocharger**.
5. Enter your public HTTPS endpoint ending in `/mcp`.
6. Review the risk notice and authentication settings, then create the app.
7. Review the discovered tools and enable only the tools you intend to use.

The exact labels can change as the ChatGPT interface evolves.

## 3. Use it in a conversation

Start a new conversation, type `@` in the message box, choose **AI Turbocharger**, and try:

- "Audit this prompt and tell me what is missing: …"
- "Compress this prompt conservatively without losing any requirements: …"
- "Compare the compression modes for this prompt: …"
- "Turn this idea into a project brief: …"

ChatGPT may ask you to confirm actions when an app has write-capable tools. AI Turbocharger's current tools are designed for prompt analysis and text generation, not external account modification.

## 4. Available tools

- `compress_prompt_tool`
- `brainstorm_project`
- `estimate_prompt_tokens`
- `compare_compression_modes`
- `audit_prompt_quality`
- `get_effort_guidance`

## Troubleshooting

- **App cannot connect:** verify that the deployed service is running and that `https://YOUR-DOMAIN/mcp` is reachable over HTTPS.
- **No tools appear:** refresh the app connection in ChatGPT and check server logs.
- **Connection works locally but not in ChatGPT:** ChatGPT needs a remote endpoint; a local stdio process is not enough.
- **Cannot add a custom server:** your plan or workspace administrator may not permit custom MCP connections.

## Security

Only connect to servers you trust. The deployed service receives the prompt text and arguments ChatGPT sends to its tools. Keep dependencies updated, avoid logging user prompt contents, and do not add credentials or unrelated account access to this service.
