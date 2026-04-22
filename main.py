from mcp_server.server import app


def main() -> None:
    """Run the MCP server."""
    app.run()


if __name__ == "__main__":
    main()
