import random
from fastmcp import FastMCP

mcp = FastMCP("My MCP Server")

@mcp.tool
def roll_dice(n_dice: int = 1):
    """Roll a dice with the given number of sides."""
    return [random.randint(1, 6) for _ in range(n_dice)]

@mcp.tool
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b

if __name__ == "__main__":
    mcp.run()