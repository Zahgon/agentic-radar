import ast
from typing import Union

from agentic_radar.analysis.ast_utils import parse_call
from agentic_radar.analysis.utils import walk_python_files

CREWAI_MCP_STDIO_SERVER_PARAMS_CTOR = "StdioServerParameters"


def collect_dicts_and_mcp_params(root_dir: str) -> dict[str, dict[str, str]]:
    """Parses all Python modules in the given directory and collects MCP server parameters.

    Args:
        root_dir (str): Path to the codebase directory
    Returns:
        dict[str, dict[str, str]]: Dictionary mapping variable name to corresponding MCP parameters (dict[str, str])
    """
    pass


def parse_mcp_params(node: Union[ast.Dict, ast.Call]) -> dict[str, str]:
    """Parse MCP server parameters from an AST node.

    Args:
        node (Union[ast.Dict, ast.Call]): AST node representing MCP server parameters
    Returns:
        dict[str, str]: Parsed MCP server parameters
    """
    pass
