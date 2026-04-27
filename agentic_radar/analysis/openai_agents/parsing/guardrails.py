import ast
from typing import Union

from ...ast_utils import (
    find_decorator_by_name,
)
from ...utils import walk_python_files
from ..models import Agent, Guardrail


class GuardrailsVisitor(ast.NodeVisitor):
    GUARDRAIL_DECORATOR_NAMES = ["input_guardrail", "output_guardrail"]
    GUARDRAIL_CLASS_NAMES = ["InputGuardrail", "OutputGuardrail"]

    def __init__(self) -> None:
        super().__init__()
        self.guardrails: dict[str, Guardrail] = {}
        self.functions: dict[str, Union[ast.FunctionDef, ast.AsyncFunctionDef]] = {}

    def visit_FunctionDef(self, node):
        pass

    def visit_AsyncFunctionDef(self, node):
        pass

    def visit_Assign(self, node):
        """Tracks cases like:
        guardrail = InputGuardrail(guardrail_function=function, name=guardrail_name)
        """
        pass

    def _visit_any_function_def(
        self, node: Union[ast.FunctionDef, ast.AsyncFunctionDef]
    ):
        pass


def analyze_guardrail(
    guardrail_name: str,
    guardrail: Guardrail,
    functions: dict[str, Union[ast.FunctionDef, ast.AsyncFunctionDef]],
    agent_assignments: dict[str, Agent],
) -> None:
    # Check if the guardrail function has Runner.run in it, as this indicates that an agent is used
    class RunnerCallVisitor(ast.NodeVisitor):
        def __init__(self):
            pass

        def check_call(self, call: ast.Call):
            pass

        def visit_Assign(self, node: ast.Assign):
            pass

        def visit_Expr(self, node: ast.Expr):
            pass


    pass


def collect_guardrails(
    root_dir: str, agent_assignments: dict[str, Agent]
) -> dict[str, Guardrail]:
    pass
