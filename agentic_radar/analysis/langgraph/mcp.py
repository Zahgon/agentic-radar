import ast
import json
from typing import Dict, List

from agentic_radar.analysis.utils import walk_python_files_and_notebooks

STDIO_SERVER_PARAMS_CLASS = "mcp.StdioServerParameters"
MULTISERVER_MCP_CLIENT_CLASS = "langchain_mcp_adapters.client.MultiServerMCPClient"


class MCPServerInstanceTracker(ast.NodeVisitor):
    """
    A node visitor that finds instances of connections to MCP servers.
    """

    def __init__(self, stdio_server_params_fqcn: str, multiserver_mcp_client_fqcn: str):
        self.stdio_server_params_fqcn = stdio_server_params_fqcn
        self.multiserver_mcp_client_fqcn = multiserver_mcp_client_fqcn

        self.import_aliases: Dict[str, str] = {}
        self.import_aliases_fully: Dict[str, str] = {}

        self.stdio_server_params_instances: List[dict] = []

        self.multiserver_mcp_client_instances: dict[str, dict] = {}

        self.mcp_client_vars: set[str] = set()

    def visit_Import(self, node: ast.Import) -> None:
        """
        Handle statements like:
          import examples
          import examples.graph as ex
        """
        pass

    def visit_ImportFrom(self, node: ast.ImportFrom) -> None:
        """
        Handle statements like:
          from examples.graph import Graph
          from examples import graph as gph
        """
        pass

    def visit_Call(self, node: ast.Call) -> None:
        pass

    def visit_AsyncWith(self, node: ast.AsyncWith) -> None:
        pass

    def _handle_multiserver_call(self, call_node: ast.Call) -> None:
        pass

    def _resolve_fq_name(self, node) -> str:
        """
        Attempt to resolve a node to a fully qualified name
        """
        pass


def get_all_mcp_servers_from_directory(
    directory_path: str,
) -> Dict[str, str]:
    pass
