"""Connects to your running MCP server, lists its tools and calls them. No LLM involved."""
import asyncio

from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client


async def main(url: str = "http://127.0.0.1:8002/mcp") -> None:
    async with streamablehttp_client(url) as (read, write, _):
        async with ClientSession(read, write) as session:
            await session.initialize()
            for tool in (await session.list_tools()).tools:
                result = await session.call_tool(tool.name, {"student_id": 102})
                print(f"{tool.name}: {tool.description}\n   -> {result.content[0].text}")
            for resource in (await session.list_resources()).resources:
                print("resource:", resource.uri)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except* OSError:
        print("Could not connect. Start your server in another window first.")
    except* Exception as group:
        print("Could not finish. Is your server running?", *group.exceptions)
