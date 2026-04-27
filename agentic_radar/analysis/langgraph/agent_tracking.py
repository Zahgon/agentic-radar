import ast

from agentic_radar.analysis.langgraph.utils import get_source_from_file
from agentic_radar.analysis.utils import walk_python_files_and_notebooks


def find_agent_llm_variables(root_dir: str) -> set[str]:
    """
    Scan all .py files in root_dir for assignments like `llm_var = llm_var.bind_tools(...)`.
    Returns a set of variable names that are LLM agents.
    """
    pass


def find_functions_calling_agent_invoke(
    root_dir: str, agent_vars: set[str]
) -> dict[str, bool]:
    """
    For each function in root_dir, determine if it calls .invoke on any agent variable.
    Returns a mapping: function_name -> True/False
    """
    pass
