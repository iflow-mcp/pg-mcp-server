#!/usr/bin/env python3
"""
Simple stdio test for pg-mcp-server
"""
import asyncio
import json
import sys
from mcp.server.fastmcp import FastMCP

# Create a simple MCP server for testing
mcp = FastMCP("pg-mcp-test")

@mcp.tool()
def test_tool() -> str:
    """A simple test tool"""
    return "Hello from pg-mcp-server!"

async def main():
    """Run the MCP server with stdio transport"""
    await mcp.run_stdio_async()

if __name__ == "__main__":
    asyncio.run(main())