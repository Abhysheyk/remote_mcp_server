from fastmcp import FastMCP
import random
import json

mcp = FastMCP("Simple Calculator Server")

#TOOL: add two numbers
@mcp.tool()
def add(a: int, b:int) -> int:
    return a+b

#TOOL: generate a random number
@mcp.tool()
def random_number(min_val: int = 1, max_val: int = 100) -> int:
    return random.randint(min_val, max_val)


#Resource: server information
@mcp.resource("info://server")
def server_info() -> str:
    info = {
        "name": "Simple Calculator Server",
        "version": "1.0.0",
        "description": "A basic MCP server with math tools",
        "tools": ["add", "random_number"],
        "author": "THY"
    }
    return json.dumps(info, indent=2)

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)