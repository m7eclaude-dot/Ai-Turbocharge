"""End-to-end tests for the MCP stdio transport."""
from __future__ import annotations

import asyncio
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


def test_stdio_server_lists_and_executes_tools():
    async def exercise_server() -> None:
        server = StdioServerParameters(
            command=sys.executable,
            args=["-m", "ai_turbocharger.server"],
        )

        async with stdio_client(server) as (read_stream, write_stream):
            async with ClientSession(read_stream, write_stream) as session:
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

                assert not result.isError
                assert result.content
                response_text = " ".join(
                    item.text for item in result.content if hasattr(item, "text")
                )
                assert "application" in response_text.lower()
                assert "compressed" in response_text.lower()

    asyncio.run(exercise_server())
