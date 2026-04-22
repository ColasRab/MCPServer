"""MCP Client implementation for communicating with the Trial-MCP server."""

import asyncio
import json
import subprocess
import sys
from typing import Any, Optional

import httpx


class MCPClient:
    """Client for communicating with the MCP server via stdio."""

    def __init__(self, server_command: list[str]):
        """Initialize the MCP client.
        
        Args:
            server_command: Command to start the server (e.g., ["python", "main.py"])
        """
        self.server_command = server_command
        self.process: Optional[subprocess.Popen] = None
        self.request_id = 0

    async def start(self) -> None:
        """Start the MCP server process."""
        self.process = subprocess.Popen(
            self.server_command,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1
        )
        print(f"✓ Server started (PID: {self.process.pid})")

    async def stop(self) -> None:
        """Stop the MCP server process."""
        if self.process:
            self.process.terminate()
            try:
                self.process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                self.process.kill()
            print("✓ Server stopped")

    def _send_request(self, method: str, params: dict = None) -> dict:
        """Send a JSON-RPC request to the server.
        
        Args:
            method: JSON-RPC method name
            params: Method parameters
            
        Returns:
            Response dict from server
        """
        if not self.process or not self.process.stdin:
            raise RuntimeError("Server not started")

        self.request_id += 1
        request = {
            "jsonrpc": "2.0",
            "method": method,
            "params": params or {},
            "id": self.request_id
        }

        # Send request
        request_json = json.dumps(request)
        self.process.stdin.write(request_json + "\n")
        self.process.stdin.flush()

        # Read response
        response_line = self.process.stdout.readline()
        if not response_line:
            raise RuntimeError("No response from server")

        response = json.loads(response_line)
        return response

    async def list_tools(self) -> list[dict]:
        """Get list of available tools.
        
        Returns:
            List of tool definitions
        """
        response = self._send_request("tools/list")
        tools = response.get("result", {}).get("tools", [])
        return tools

    async def call_tool(self, name: str, arguments: dict) -> str:
        """Call a tool on the server.
        
        Args:
            name: Tool name
            arguments: Tool arguments
            
        Returns:
            Tool result as string
        """
        response = self._send_request(
            "tools/call",
            {"name": name, "arguments": arguments}
        )

        if "error" in response:
            error = response["error"]
            return f"Error: {error.get('message', 'Unknown error')}"

        result = response.get("result", {})
        content = result.get("content", [])
        if content:
            return content[0].get("text", "No output")
        return "No result"


async def interactive_cli(client: MCPClient) -> None:
    """Run interactive CLI for the MCP client.
    
    Args:
        client: MCP client instance
    """
    print("\n" + "=" * 70)
    print("  Trial-MCP Client - Workflow Orchestration")
    print("=" * 70)
    print("\nCommands:")
    print("  tools              - List all available tools")
    print("  call <tool> <json> - Call a tool with JSON arguments")
    print("  help               - Show help")
    print("  exit               - Exit the client")
    print("=" * 70 + "\n")

    try:
        while True:
            try:
                user_input = input("mcp> ").strip()
            except EOFError:
                break

            if not user_input:
                continue

            if user_input.lower() == "exit":
                print("Goodbye!")
                break

            if user_input.lower() == "tools":
                print("\n📋 Available Tools:")
                tools = await client.list_tools()
                for i, tool in enumerate(tools, 1):
                    print(f"\n{i}. {tool['name']}")
                    print(f"   Description: {tool['description']}")
                    if "inputSchema" in tool:
                        props = tool["inputSchema"].get("properties", {})
                        if props:
                            print(f"   Parameters: {', '.join(props.keys())}")
                print()
                continue

            if user_input.lower() == "help":
                print("\n📖 Help:")
                print("  tools              - List all available tools")
                print("  call <tool> <json> - Call a tool")
                print("    Example: call plan_task {\"prompt\": \"Build a web app\"}\n")
                continue

            if user_input.lower().startswith("call "):
                parts = user_input[5:].split(" ", 1)
                if len(parts) < 2:
                    print("Usage: call <tool> <json>")
                    print("Example: call plan_task {\"prompt\": \"Build web app\"}\n")
                    continue

                tool_name = parts[0]
                try:
                    args = json.loads(parts[1])
                except json.JSONDecodeError as e:
                    print(f"Invalid JSON: {e}\n")
                    continue

                print(f"\n🔧 Calling {tool_name}...")
                result = await client.call_tool(tool_name, args)
                print(f"\n✓ Result:\n{result}\n")
                continue

            print(f"Unknown command: {user_input}")
            print("Type 'help' for available commands\n")

    except KeyboardInterrupt:
        print("\n\nInterrupted by user")
