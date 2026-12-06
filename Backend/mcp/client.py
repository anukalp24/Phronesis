from fastapi import Client
from langchain.mcp import MCPAdapter

GITHUB_MCP_URL = "https://api.githubcopilot.com/mcp/"

async def get_github_tools(token : str):
    if not token:
        raise ValueError("GitHub token is required")

    client = Client(
        GITHUB_MCP_URL , auth=token
    )


    async with MCPAdapter(client) as adaptor:
        tools = await adaptor.list_tools()
        return tools