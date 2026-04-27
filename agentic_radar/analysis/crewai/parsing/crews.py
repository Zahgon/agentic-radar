import ast
from typing import Optional

from agentic_radar.analysis.crewai.crew_process import CrewProcessType
from agentic_radar.analysis.crewai.parsing.utils import (
    find_return_of_function_call,
    is_function_call,
)
from agentic_radar.analysis.utils import walk_python_files


class CrewsVisitor(ast.NodeVisitor):
    CREWAI_CREW_CLASS = "Crew"
    CREWAI_CREW_BASE_CLASS_DECORATOR = "CrewBase"
    CREWAI_TASK_DECORATOR = "task"

    def __init__(self, tasks: set[str]):
        self.tasks = tasks  # For validation purposes
        self.decorated_tasks: list[str] = []
        self.crew_task_mapping: dict[str, list[str]] = {}
        self.crew_process_mapping: dict[str, CrewProcessType] = {}
        self.decorated_class_name: Optional[str] = None

    def _find_crew_return(self, node: ast.AST) -> Optional[ast.Call]:
        """
        Recursively search for and return the Crew constructor node from a return statement.

        Args:
            node: An AST node to search within

        Returns:
            The Crew constructor node if found, otherwise None
        """
        pass

    def _is_crew_constructor(self, node) -> bool:
        """Check if a node is a call to Crew()"""
        pass

    def _extract_crew_tasks(self, crew_node: ast.Call) -> list[str]:
        """
        Extract the list of tasks from a Crew constructor node.

        Args:
            crew_node: The Crew constructor AST node

        Returns:
            A list of task names used by this crew
        """
        pass

    def _extract_crew_process(self, crew_node: ast.Call) -> CrewProcessType:
        pass

    def _extract_task_name(self, node: ast.AST) -> Optional[str]:
        """
        Extract the task name from a node in the tasks list.

        Args:
            node: An AST node representing a task

        Returns:
            The task name as a string if identified, otherwise None
        """
        pass

    def visit_ClassDef(self, node):
        """Tracks class definitions decorated with CrewBase decorator. Stores class name as a name that is to be used for the crew belonging to that class."""
        pass

    def visit_FunctionDef(self, node):
        """
        Tracks functions that return a Crew instance.
        Also tracks functions decorated with @task, in case decorators are used for registering agents, tasks and crews.
        """
        pass

    def visit_Assign(self, node):
        """Track assignments that return an Agent instance."""
        pass


def collect_crews(
    root_dir: str, tasks: set[str]
) -> tuple[dict[str, list[str]], dict[str, CrewProcessType]]:
    """Parses all Python modules in the given directory and collects crews together with corresponding tasks.

    Args:
        root_dir (str): Path to the codebase directory
        tasks: (set[str]): Set of all task names

    Returns:
        tuple[dict[str, list[str]], dict[str, CrewProcessType]]: Tuple consisting of two elements: 1. crew-tasks mapping, 2. crew-process mapping
    """
    pass
