import os
from typing import Generator, Optional


def walk_files(
    root_dir: str, extensions: set[str], blacklist: Optional[list[str]] = None
) -> Generator[str, None, None]:
    pass


def walk_python_files(
    root_dir: str, blacklist: Optional[list[str]] = None
) -> Generator[str, None, None]:
    """
    Walk through all Python files in a directory, optionally skipping blacklisted folders.
    :param root_dir: The base directory to start the search.
    :param blacklist: A list of folder names to skip. Defaults to ['.venv'].
    :return: A generator yielding paths to Python files.
    """
    pass


def walk_python_files_and_notebooks(
    root_dir: str, blacklist: Optional[list[str]] = None
) -> Generator[str, None, None]:
    """
    Walk through all Python files and Jupyter notebooks in a directory, optionally skipping blacklisted folders.
    :param root_dir: The base directory to start the search.
    :param blacklist: A list of folder names to skip. Defaults to ['.venv'].
    :return: A generator yielding paths to Python files and Jupyter notebooks.
    """
    pass


def walk_yaml_files(
    root_dir: str, blacklist: Optional[list[str]] = None
) -> Generator[str, None, None]:
    """
    Walk through all YAML files in a directory, optionally skipping blacklisted folders.
    :param root_dir: The base directory to start the search.
    :param blacklist: A list of folder names to skip. Defaults to ['.venv'].
    :return: A generator yielding paths to YAML files.
    """
    pass
