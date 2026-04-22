#!/usr/bin/env python3
"""MCP Client entry point."""

import asyncio

from mcp_client.cli import main


if __name__ == "__main__":
    asyncio.run(main())
