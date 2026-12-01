import asyncio
import os

from mcp import ClientSession
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client

SERVER_URL = "https://api.githubcopilot.com/mcp/"


async def main():
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise RuntimeError("Set the GITHUB_TOKEN environment variable first.")

    headers = {"Authorization": f"Bearer {token}"}

    async with create_mcp_http_client(headers=headers) as http_client:
        async with streamable_http_client(
            SERVER_URL, http_client=http_client
        ) as (read_stream, write_stream):
            async with ClientSession(read_stream, write_stream) as session:
                await session.initialize()

                # Ask the server which tools it offers
                response = await session.list_tools()
                for tool in response.tools:
                    print(f"{tool.name}: {tool.description}")

                # Example call: search GitHub repositories
                result = await session.call_tool(
                    "search_repositories",
                    arguments={"query": "language:python MCP"},
                )
                print(result)


def cli():
    asyncio.run(main())


if __name__ == "__main__":
    cli()