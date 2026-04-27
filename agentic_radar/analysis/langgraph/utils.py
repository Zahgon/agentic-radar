import ast
import json
import os
from typing import Dict, Tuple, Union


def get_source_from_file(filepath: str) -> str:
    """
    Return the source code from a .py or .ipynb file as a single string.
    """
    pass


def build_global_registry(
    root_dir: str,
) -> Tuple[
    Dict[str, Union[ast.FunctionDef, ast.AsyncFunctionDef]],
    Dict[str, Union[ast.List, ast.Dict]],
]:
    """
    Recursively walk `root_dir`,
    parse each .py file to find top-level function defs and variable defs
    (that are lists or dicts).

    We'll store them in global_functions and global_variables with a fully
    qualified name
    """
    pass


def derive_module_name(dirpath: str, filename: str, root_dir: str) -> str:
    """
    Convert a file path into a dotted module name
    """
    pass


def parse_for_top_level_defs(
    filepath: str, module_name: str
) -> Tuple[
    Dict[str, Union[ast.FunctionDef, ast.AsyncFunctionDef]],
    Dict[str, Union[ast.List, ast.Dict]],
]:
    """
    Parse one file, collecting top-level function definitions and
    top-level variable definitions (lists/dicts)
    """
    class TopLevelCollector(ast.NodeVisitor):
        def visit_FunctionDef(self, node: ast.FunctionDef):
            pass

        def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef):
            pass

        def visit_Assign(self, node: ast.Assign):
            pass

        def generic_visit(self, node):
            pass


    pass
