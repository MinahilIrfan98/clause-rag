import asyncio
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain.mcp import MCPAdapter

load_dotenv()

OVERRIDES = Path(__file__).with_name("postgres-mcp-overrides.txt")

# langchain.mcp (built on FastMCP) works with mcp 2.x;
# langchain_mcp_adapters 0.3.1 does not.
adapter = MCPAdapter(
    {
        "mcpServers": {
            "postgres": {
                "transport": "stdio",
                "command": "uvx",
                "args": ["--overrides", str(OVERRIDES), "postgres-mcp@0.3.0"],
                "env": {"DATABASE_URI": os.environ["DATABASE_URI"]},
            }
        }
    }
)


async def main() -> None:
    tools = await adapter.list_tools()
    for tool in tools:
        print(tool.name)


if __name__ == "__main__":
    asyncio.run(main())
