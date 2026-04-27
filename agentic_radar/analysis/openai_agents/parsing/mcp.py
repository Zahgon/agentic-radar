import ast
from ast import NodeVisitor
from typing import Optional

from ...ast_utils import get_keyword_arg_value
from ...utils import walk_python_files
from ..models import MCPServerInfo, MCPServerType

MCP_SERVER_STDIO_FUNC_NAME = "MCPServerStdio"
MCP_SERVER_SSE_FUNC_NAME = "MCPServerSse"
MCP_SERVER_HTTP_FUNC_NAME = "MCPServerStreamableHttp"
HOSTED_MCP_SERVER_TOOL_FUNC_NAME = "HostedMCPTool"


def _mcp_server_type_from_func_name(func_name: str) -> Optional[MCPServerType]:
    pass


def _dictify(node: ast.Dict) -> dict[str, str]:
    pass


def _listify(node: ast.List) -> list[str]:
    pass


def _extract_hosted_mcp_tool(node: ast.Call) -> Optional[MCPServerInfo]:
    pass


class MCPServerVisitor(NodeVisitor):
    def __init__(self):
        super().__init__()
        self.mcp_servers: dict[str, MCPServerInfo] = {}

    def visit_Assign(self, node):
        # Look for assignments like: mcp_server = MCPServerStdio(...) or mcp_server = MCPServerSse(...)
        pass

    def _is_mcp_instance_from_with_item(self, with_item: ast.withitem) -> bool:
        pass

    def _extract_mcp_instance(self, mcp_ctor: ast.Call, mcp_var: ast.Name) -> None:
        pass

    def _is_mcp_reference_from_with_item(self, with_item: ast.withitem) -> bool:
        pass

    def _extract_mcp_reference_from_with_item(
        self, mcp_ref: ast.Name, mcp_var: ast.Name
    ) -> None:
        pass

    def visit_AsyncWith(self, node):
        pass

    def _get_server_params(self, node: ast.Call) -> dict[str, str]:
        pass

    def _get_server_name(self, node: ast.Call) -> Optional[str]:
        pass


def collect_mcp_servers(root_dir: str) -> dict[str, MCPServerInfo]:
    pass
