import asyncio
import os

from mcp import ClientSession
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client
from mcp.types import TextContent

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
                print("\nAvailable tools:")
                for tool in response.tools:
                    print(f"- {tool.name}: {tool.description or 'No description'}")

                # Example call: search GitHub repositories
                query = "language:python MCP"
                print(f"\nRepository search results for: {query}")
                result = await session.call_tool(
                    "search_repositories",
                    arguments={"query": query},
                )
                if result.is_error:
                    print("Tool call returned an error:")
                for content in result.content:
                    if isinstance(content, TextContent):
                        print(content.text)
                    else:
                        print(content)


def cli():
    asyncio.run(main())


if __name__ == "__main__":
    cli()