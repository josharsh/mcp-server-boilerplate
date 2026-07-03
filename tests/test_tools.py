import asyncio

from app.tools import register_tools


class FakeMCP:
    """Small stand-in for FastMCP that records decorated tools."""

    def __init__(self):
        self.tools = []

    def tool(self):
        def decorator(func):
            self.tools.append(func)
            return func

        return decorator


def test_register_tools_placeholder_does_not_register_tools():
    mcp = FakeMCP()

    result = register_tools(mcp)

    assert result is None
    assert mcp.tools == []


def test_sample_async_tool_registration_pattern():
    mcp = FakeMCP()

    @mcp.tool()
    async def example_tool(param1: str, param2: int = 42):
        return {"message": f"Received {param1} and {param2}"}

    assert len(mcp.tools) == 1
    assert mcp.tools[0].__name__ == "example_tool"
    assert asyncio.run(mcp.tools[0]("alpha", 7)) == {"message": "Received alpha and 7"}
