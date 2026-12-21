"""End-to-end test: start the server as a subprocess and talk to it over stdio."""
from __future__ import annotations

import asyncio
import json
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

EXPECTED_TOOLS = {
    "compress_prompt_tool",
    "brainstorm_project",
    "estimate_prompt_tokens",
    "compare_compression_modes",
    "audit_prompt_quality",
    "get_effort_guidance",
}


def _is_error(result) -> bool:
    # mcp 1.x calls it isError, mcp 2.x calls it is_error.
    return bool(getattr(result, "isError", getattr(result, "is_error", False)))


def _payload(result) -> dict:
    text = " ".join(item.text for item in result.content if hasattr(item, "text"))
    return json.loads(text)


def test_stdio_server_lists_and_executes_tools():
    async def exercise_server() -> None:
        server = StdioServerParameters(
            command=sys.executable,
            args=["-m", "ai_turbocharger.server"],
        )

        async with (
            stdio_client(server) as (read_stream, write_stream),
            ClientSession(read_stream, write_stream) as session,
        ):
            await session.initialize()

            listed = await session.list_tools()
            assert {tool.name for tool in listed.tools} == EXPECTED_TOOLS

            result = await session.call_tool(
                "compress_prompt_tool",
                arguments={
                    "prompt": "Please create an application for students.",
                    "mode": "ponytail",
                },
            )
            assert not _is_error(result)
            data = _payload(result)
            assert data["compressed"] == "Create an application for students."
            assert data["applied_mode"] == "ponytail"

            bad = await session.call_tool(
                "compress_prompt_tool", arguments={"prompt": "hi", "mode": "turbo"}
            )
            assert _is_error(bad)

    asyncio.run(exercise_server())
