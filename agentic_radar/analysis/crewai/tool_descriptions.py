import ast
import importlib.util
import os
import re
from typing import Optional


def is_package_installed(package_name: str) -> bool:
    """
    Check if a package is installed in the current environment.

    Args:
        package_name: Name of the package to check

    Returns:
        True if the package is installed, False otherwise
    """
    pass


def parse_init_imports(init_path: str) -> list[tuple[str, str]]:
    """
    Parse the import statements from __init__.py to extract tool classes and their module paths.

    Args:
        init_path: Path to the __init__.py file

    Returns:
        List of tuples containing (class_name, module_path)
    """
    pass


def find_tool_directory(tools_dir: str, module_path: str) -> Optional[str]:
    """
    Find the directory containing the tool based on its module path.

    Args:
        tools_dir: Base directory of all tools
        module_path: Relative module path (e.g., '.ai_mind_tool.ai_mind_tool')

    Returns:
        Path to the tool directory if found, None otherwise
    """
    pass


def extract_readme_content(readme_path: str) -> Optional[str]:
    """
    Extract content from a README.md file.

    Args:
        readme_path: Path to the README.md file

    Returns:
        Content of the README.md file if found, None otherwise
    """
    pass


def extract_description_from_readme(readme_content: str) -> Optional[str]:
    """
    Extract the description section from a README.md file.

    Args:
        readme_content: Content of the README.md file

    Returns:
        Description section if found, None otherwise
    """
    pass


def get_crewai_tools_descriptions() -> dict[str, str]:
    """
    Extract tool descriptions from README.md files in the tool directories.

    Returns:
        Dictionary mapping tool names to their descriptions
    """
    pass
