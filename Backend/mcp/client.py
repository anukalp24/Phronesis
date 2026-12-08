from fastmcp import Client # it proviex the acutal mcp client
 
from langchain.mcp import MCPAdapter

GITHUB_MCP_URL = "https://api.githubcopilot.com/mcp/"
# This is GitHub's hosted MCP server endpoint.


# this  function only performs one specific task: discovering GitHub's available MCP tools and returning them in LangChain-compatible format.
async def get_github_tools(token : str):
    if not token:
        raise ValueError("GitHub token is required")

    client = Client(
        GITHUB_MCP_URL , auth=token
    )


    async with MCPAdapter(client) as adaptor:
        tools = await adaptor.list_tools()
        return tools