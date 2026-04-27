import ast
import json

from agentic_radar.analysis.ast_utils import (
    kwargize_params,
    parse_simple_function_call_assignment,
)

from .models import MCPServer

MCP_SERVER_TYPES = [
    "StdioServerParams",
    "SseServerParams",
    "StreamableHttpServerParams",
]
STDIO_SERVER_PARAM_NAMES = [
    "command",
    "args",
    "env",
    "cwd",
    "encoding",
    "encoding_error_handler",
    "type",
    "read_timeout_seconds",
]
SSE_SERVER_PARAM_NAMES = ["type", "url", "headers", "timeout", "sse_read_timeout"]
STREAMABLE_HTTP_SERVER_PARAM_NAMES = [
    "type",
    "url",
    "headers",
    "timeout",
    "sse_read_timeout",
    "terminate_on_close",
]
TOOL_ADAPTER_FACTORY_FUNCTION = "from_server_params"
TOOL_ADAPTER_FACTORY_FUNCTION_PARAM_NAMES = ["server_params", "tool_name"]
MCP_SERVER_TOOLS_FACTORY_FUNCTION = "mcp_server_tools"
MCP_SERVER_TOOLS_FACTORY_FUNCTION_PARAM_NAMES = ["server_params", "session"]


def find_server_params(trees: list[ast.AST]) -> dict[str, MCPServer]:
    pass


def find_single_mcp_tool_adapters(
    trees: list[ast.AST], mcp_servers: dict[str, MCPServer]
) -> dict[str, MCPServer]:
    """Finds assignments like:
        adapter = await StreamableHttpMcpToolAdapter.from_server_params(server_params, "translation_tool")

    Args:
        trees (list[ast.AST]): The abstract syntax trees to search.
        mcp_servers (dict[str, MCPServer]): The MCP server params to use for finding adapters.

    Returns:
        dict[str, MCPServer]: A dictionary mapping adapter names to their MCP server instances.
    """
    pass


def find_listed_mcp_tool_adapters(
    trees: list[ast.AST], mcp_servers: dict[str, MCPServer]
) -> dict[str, MCPServer]:
    """Finds assignments like:
    tools = await mcp_server_tools(server_params)

    Returns a dictionary mapping variables which contain list of adapters to their MCP server instances.
    """
    pass
