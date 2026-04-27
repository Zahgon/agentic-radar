import ast
import json
from typing import Dict, List

from agentic_radar.analysis.utils import walk_python_files_and_notebooks


def extract_custom_tools_with_ast(
    file_content: str, file_path: str
) -> List[Dict[str, str]]:
    pass


def get_all_custom_tools_from_directory(directory_path: str) -> List[Dict[str, str]]:
    pass
