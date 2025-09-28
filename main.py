from mcp.server.fastmcp import FastMCP
from typing import Dict, Any

# Create an MCP server
mcp = FastMCP("sumar")

@mcp.tool()
def sumar(a: int, b:int) -> Dict[str, Any]:
    """
    Add two numbers and return their sum.
    """
    return {"sum": a + b}

if __name__ == "__main__":
    mcp.run()