"""MCP server exposed through AWS Lambda and API Gateway."""

from datetime import UTC, datetime

from mangum import Mangum
from mcp.server.fastmcp import FastMCP


mcp = FastMCP(
    "lambda-mcp-server",
    instructions="A small example MCP server running on AWS Lambda.",
    stateless_http=True,
    json_response=True,
)


@mcp.tool()
def hello(name: str = "world") -> str:
    """Return a friendly greeting."""
    return f"Hello, {name}!"


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


@mcp.tool()
def current_time() -> str:
    """Return the current UTC time in ISO 8601 format."""
    return datetime.now(UTC).isoformat()


# FastMCP exposes Streamable HTTP at /mcp. Mangum converts API Gateway HTTP API
# payloads into ASGI requests. ASGI lifespan starts FastMCP's session manager;
# stateless mode ensures no client session depends on a particular Lambda worker.
app = mcp.streamable_http_app()
handler = Mangum(app, lifespan="auto")
