"""End-to-end tests for the MCP stdio transport."""
from __future__ import annotations

import json
import subprocess
import sys

EXPECTED_TOOLS = {
    "compress_prompt_tool",
    "brainstorm_project",
    "estimate_prompt_tokens",
    "compare_compression_modes",
    "audit_prompt_quality",
    "get_effort_guidance",
}


def _rpc_message(message: dict[str, object]) -> str:
    return json.dumps(message, separators=(",", ":"))


def test_stdio_server_lists_and_executes_tools():
    messages = [
        {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "clientInfo": {"name": "ai-turbocharger-tests", "version": "1.0.0"},
            },
        },
        {
            "jsonrpc": "2.0",
            "method": "notifications/initialized",
            "params": {},
        },
        {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "tools/list",
            "params": {},
        },
        {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {
                "name": "compress_prompt_tool",
                "arguments": {
                    "prompt": "Please create an application for students.",
                    "mode": "ponytail",
                },
            },
        },
    ]

    completed = subprocess.run(
        [sys.executable, "-m", "ai_turbocharger.server"],
        input="\n".join(_rpc_message(message) for message in messages) + "\n",
        text=True,
        capture_output=True,
        timeout=20,
        check=False,
    )

    assert completed.returncode == 0, completed.stderr

    responses = [
        json.loads(line)
        for line in completed.stdout.splitlines()
        if line.strip().startswith("{")
    ]
    by_id = {response.get("id"): response for response in responses}

    assert 1 in by_id, completed.stdout
    assert 2 in by_id, completed.stdout
    assert 3 in by_id, completed.stdout

    listed_tools = by_id[2]["result"]["tools"]
    assert {tool["name"] for tool in listed_tools} == EXPECTED_TOOLS

    call_result = by_id[3]["result"]
    assert not call_result.get("isError", False)
    serialized_result = json.dumps(call_result)
    assert "application" in serialized_result
    assert "Please" not in serialized_result
