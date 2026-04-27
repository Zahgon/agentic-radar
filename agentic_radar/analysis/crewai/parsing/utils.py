import ast
from typing import Optional, Sequence, Union, cast


def find_return_of_function_call(
    node: Union[ast.AST, Sequence[ast.AST]], function_name: str
) -> Optional[ast.Call]:
    """
    Recursively search for and return the function call node contained in an expression of the form 'return {function_name}()'.
    Args:
        node: An AST node or sequence of AST nodes to search within
        function_name: The name of the function to search for
    Returns:
        The function call node if found, otherwise None
    """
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


def get_string_kwarg_value(node: ast.Call, kwarg_name: str) -> Optional[str]:
    """
    Get the value of a string keyword argument from a function call node.

    Args:
        node: The function call AST node
        kwarg_name: The name of the keyword argument

    Returns:
        The value of the string keyword argument if found, otherwise None
    """
    pass


def get_bool_kwarg_value(node: ast.Call, kwarg_name: str) -> Optional[bool]:
    """
    Get the value of a boolean keyword argument from a function call node.

    Args:
        node: The function call AST node
        kwarg_name: The name of the keyword argument

    Returns:
        The value of the boolean keyword argument if found, otherwise None
    """
    pass
