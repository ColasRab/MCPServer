"""Entry point for the MCP client."""

import asyncio
import sys
from pathlib import Path

from .client import MCPClient, interactive_cli


async def main() -> None:
    """Run the MCP client."""
    # Get the server command
    server_dir = Path(__file__).parent.parent
    server_command = [
        sys.executable,
        str(server_dir / "main.py")
    ]

    # Create and start client
    client = MCPClient(server_command)
    
    try:
        await client.start()
        await interactive_cli(client)
    finally:
        await client.stop()


if __name__ == "__main__":
    asyncio.run(main())
