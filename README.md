<img src="assets/brand-mark.svg" width="72" height="72" alt="">

# AI Turbocharger

Six prompt tools for [OpenCode](https://opencode.ai/), run as a local MCP server: trim filler
from a prompt, check it for missing pieces, estimate its size, turn a rough idea into open
questions, and hand the agent an effort level to follow.

It is plain Python. No model is called, no network is used and no API key is needed. OpenCode
starts the server as a subprocess and talks to it over stdio.

[![28-second terminal demo](assets/demo-poster.png)](assets/demo.mp4)

## Example

```console
$ ai-turbocharger compress "Please create an application, basically, for students. I want you to make sure that it works in order to ship on Friday."
Create an application, for students. Ensure it works to ship on Friday.
Estimated tokens: 30 -> 18 (40.0% estimated reduction)
```

That sentence is deliberately full of filler. Prompts that are already tight shrink far less,
and some don't shrink at all.

```console
$ ai-turbocharger audit "Fix the login bug"
{
  "score": 17,
  "checks": {
    "clear_goal": true,
    "audience": false,
    "context": false,
    ...
```

## The tools

| MCP tool | What it does |
|---|---|
| `compress_prompt_tool` | Removes filler words and wordy phrases. Modes: `off`, `ponytail`, `caveman`, `automatic` (same as `ponytail`). |
| `compare_compression_modes` | Returns the prompt unchanged, with `ponytail`, and with `caveman`, with token estimates for each. |
| `audit_prompt_quality` | Looks for a goal, audience, context, constraints, output format and success criteria. Score is the share of those six found. |
| `brainstorm_project` | Reports whether an idea mentions an audience, a platform and features, and asks about whatever it doesn't. |
| `estimate_prompt_tokens` | Characters divided by four. Not a real tokenizer. |
| `get_effort_guidance` | Returns a short instruction for `quick`, `balanced`, `deep` or `maximum` effort. The agent can follow it; it changes no model setting. |

### What compression does

- **ponytail** drops "please", "kindly", "basically", "actually", "I want you to",
  "I would like you to" and "it is important to note that". It rewrites "in order to" to "to",
  "make sure that" to "ensure", "for the purpose of" to "for" and "utilize" to "use".
- **caveman** runs ponytail, then shortens further: "create" and "develop" become "build",
  "application" becomes "app", "with" becomes `+`, "without" becomes "no", "using" becomes "via".
  It is lossy. Read the result.
- Fenced code blocks and inline code are never touched, and line breaks are kept.
- Words like "very", "just" and "really" are left in, because removing them can flip a
  meaning ("not very important").

It is regex matching, not understanding. It cannot tell which sentence in your prompt is the
important one, so check the output before you rely on it.

## Install

You need Python 3.10+ and OpenCode.

```bash
pipx install "git+https://github.com/m7eclaude-dot/Ai-Turbocharge.git"
# or: python -m pip install "git+https://github.com/m7eclaude-dot/Ai-Turbocharge.git"
```

Register it with OpenCode and check that it connected:

```bash
opencode mcp add ai-turbocharger -- ai-turbocharger-mcp
opencode mcp list
```

Inside OpenCode, `/mcps` shows the server and its tools.

To edit the config by hand instead, add this to your OpenCode config:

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

If OpenCode can't find the command, use its full path in `command`. More in
[docs/CLIENT_SETUP.md](docs/CLIENT_SETUP.md).

## Command line

The same functions are available without OpenCode:

```bash
ai-turbocharger compress "Create a study planner with reminders" --mode caveman
ai-turbocharger compress - < prompt.md      # "-" reads stdin
ai-turbocharger audit "Build a web app for students. Use Python and return JSON."
ai-turbocharger brainstorm "A homework planner for students"
ai-turbocharger estimate "some text"
ai-turbocharger effort deep
ai-turbocharger init                        # prints the setup commands
```

Bad input prints `error: ...` and exits with status 2.

## Limits

- Token counts are estimates. Real counts depend on the model.
- The audit is keyword matching. "Fix the login bug" scoring 17 means those words weren't
  found, not that the prompt is bad.
- Effort levels are text for the agent to read. They do not change how a model reasons.
- The server runs under your user account and sees whatever prompt text OpenCode sends it.
  It doesn't send that anywhere, but OpenCode and your model provider have their own policies.
- Independent project, not affiliated with or endorsed by OpenCode.

## Development

```bash
git clone https://github.com/m7eclaude-dot/Ai-Turbocharge.git
cd Ai-Turbocharge
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
python -m pip install -e ".[dev]"
ruff check .
pytest
```

Works with `mcp` 1.x and 2.x. See [CONTRIBUTING.md](CONTRIBUTING.md) and
[CHANGELOG.md](CHANGELOG.md).

## License

MIT. See [LICENSE](LICENSE).
