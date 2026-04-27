import ast
from typing import Union

from ...ast_utils import (
    find_decorator_by_name,
    get_simple_identifier_name,
    get_string_keyword_arg,
    is_function_call,
    is_simple_identifier,
)
from ...utils import walk_python_files
from ..models import Tool


class ToolsVisitor(ast.NodeVisitor):
    TOOL_DECORATOR_NAME = "function_tool"
    TOOL_CONSTRUCTOR_NAME = "FunctionTool"

    def __init__(self) -> None:
        super().__init__()
        self.tool_assignments: dict[str, Tool] = {}

    def visit_FunctionDef(self, node):
        pass

    def visit_AsyncFunctionDef(self, node):
        pass

    def visit_Assign(self, node):
        """Tracks cases like:
        tool = FunctionTool(name=mytool, description=mydescription)
        """
        pass

    def _visit_any_function_def(
        self, node: Union[ast.FunctionDef, ast.AsyncFunctionDef]
    ):
        pass


def collect_tool_assignments(root_dir: str) -> dict[str, Tool]:
    pass
