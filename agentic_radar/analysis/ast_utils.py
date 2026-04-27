import ast
from typing import Generator, Optional, Union

from pydantic import BaseModel

from agentic_radar.analysis.utils import walk_python_files


def get_nth_arg_value(call_node: ast.Call, n: int) -> ast.AST:
    """
    Retrieves the value of a specific positional argument from an ast.Call node.

    Args:
    call_node (ast.Call): The AST Call node to inspect.
    n (int): The index of the positional argument to retrieve (0-based).

    Returns:
    Optional[ast.AST]: The AST node representing the value of the nth positional argument,
    or None if the argument is not present.

    Raises:
    TypeError: If the input is not an ast.Call node.
    ValueError: If the provided index is out of bounds.
    """
    pass


def get_keyword_arg_value(call_node: ast.Call, keyword_name: str) -> Optional[ast.AST]:
    """
    Retrieves the value of a specific keyword argument from an ast.Call node.

    Args:
        call_node (ast.Call): The AST Call node to inspect.
        keyword_name (str): The name of the keyword argument to retrieve.

    Returns:
        Optional[ast.AST]: The AST node representing the value of the keyword argument,
                           or None if the keyword argument is not present.
    """
    pass


def is_simple_identifier(node: ast.AST) -> bool:
    pass


def get_simple_identifier_name(node: ast.AST) -> str:
    pass


def is_function_call(node: ast.AST, function_name: str) -> bool:
    """
    Check if a node is a call to a function with the given name.

    Args:
        node: An AST node to check
        function_name: The name of the function to check for

    Returns:
        True if the node is a call to the function, otherwise False
    """
    pass


def find_decorator_by_name(
    node: Union[ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef],
    decorator_name: str,
) -> Optional[ast.AST]:
    """
    Find a decorator node by its name.

    Args:
        node (Union[ast.FunctionDef, ast.ClassDef]): The node to search for decorators.
        decorator_name (str): The name of the decorator to find.

    Returns:
        Optional[ast.AST]: The decorator node if found, None otherwise.
    """
    pass


def has_decorator(
    node: Union[ast.FunctionDef, ast.ClassDef], decorator_name: str
) -> bool:
    """
    Check if a node has a specific decorator.

    Args:
        node (Union[ast.FunctionDef, ast.ClassDef]): The node to check.
        decorator_name (str): The name of the decorator to find.

    Returns:
        bool: True if the decorator exists, False otherwise.
    """
    pass


def get_string_keyword_arg(node: ast.Call, keyword_name: str) -> Optional[str]:
    """
    Extract the value of a keyword argument from an ast.Call node if it is a string.

    Args:
        node (ast.Call): The AST node representing a function or decorator call.
        keyword_name (str): The name of the keyword argument to extract.

    Returns:
        Optional[str]: The string value of the keyword argument, or None if the keyword argument is missing.

    Raises:
        TypeError: If the node is not an ast.Call instance.
        ValueError: If the keyword argument is not a string.
    """
    pass


class SimpleFunctionCallAssignment(BaseModel):
    """
    Represents a simple function call assignment in Python code.
    Example of a simple function call assignment:
    ```python
    my_var = my_function(arg1, arg2, kwarg1=value1, kwarg2=value2)
    ```
    """

    target: str
    function_name: str
    args: list[Union[str, int, float, bool, list, dict, None]]
    kwargs: dict[str, Union[str, int, float, bool, list, dict, None]]

    def __str__(self) -> str:
        args_str = ", ".join(repr(arg) for arg in self.args)
        kwargs_str = ", ".join(f"{k}={v!r}" for k, v in self.kwargs.items())
        return f"{self.target} = {self.function_name}({args_str}, {kwargs_str})"

    def resolve_arg_or_kwarg(self, index: int, key: str):
        """
        Resolve the value of an argument or keyword argument by index or key.
        Tries to return the value of the positional argument at given index first,
        then the keyword argument at the given key.
        If neither is found, returns None.

        Args:
            index (int): The index of the positional argument to resolve.
            key (str): The key of the keyword argument to resolve.

        Returns:
            Union[str, int, float, bool, None]: The resolved value, or None if not found.
        """
        pass


def parse_simple_function_call_assignment(
    node: ast.AST
) -> Optional[SimpleFunctionCallAssignment]:
    """
    Check if the node is a simple function call assignment and extract its details.
    Identifiers are converted to strings, and constants are converted to their values.

    Args:
        node (ast.AST): The AST node to check.

    Returns:
        Optional[SimpleFunctionCallAssignment]: An instance of SimpleFunctionCallAssignment if the node matches,
        otherwise None.
    """
    pass


def parse_call(
    call_node: ast.Call,
) -> Optional[
    tuple[
        str,
        list[Union[str, int, float, bool, dict[str, str], list, None]],
        dict[str, Union[str, int, float, bool, dict[str, str], list, None]],
    ]
]:
    """Parse a simple call expression into (function_name, args, kwargs).

    A "simple" call is one where the function is either a bare name or an attribute
    whose base is a bare name (e.g. func(), module.func()) so that we can extract a
    single string function identifier. Argument values are converted using the same
    rules as parse_simple_function_call_assignment previously:

    - ast.Constant -> its underlying value
    - simple identifier (Name or Attribute of Name) -> identifier string
    - list/tuple literals -> recursively extracted list
    - anything else -> None placeholder

    Args:
        call_node: The ast.Call node to parse

    Returns:
        tuple of (function_name, args, kwargs) or None if call is not simple.
    """
    def extract_value(val: ast.AST):
        pass

    pass


def walk_and_parse_python_files(
    root_dir: str
) -> Generator[tuple[str, ast.AST], None, None]:
    pass


def kwargize_params(args: list, kwargs: dict, param_names: list[str]) -> dict:
    pass
