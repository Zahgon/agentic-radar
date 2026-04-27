import ast

from agentic_radar.analysis.ast_utils import parse_simple_function_call_assignment

from .models import (
    Agent,
    FunctionDefinition,
    FunctionTool,
    MCPServer,
    ModelClient,
    Team,
    TeamType,
)

AUTOGEN_MODELS_IMPORT_PREFIX = "autogen_ext.models"


def find_model_client_imports(trees: list[ast.AST]) -> set[str]:
    pass


def find_all_functions(trees: list[ast.AST]) -> dict[str, FunctionDefinition]:
    pass


def find_model_client_assignments(
    trees: list[ast.AST], imported_model_clients: set[str]
) -> dict[str, ModelClient]:
    pass


def find_function_tool_assignments(
    trees: list[ast.AST], all_functions: dict[str, FunctionDefinition]
) -> dict[str, FunctionTool]:
    """
    Tracks assignments like:
    function_tool = FunctionTool(some_function, description="...")
    """
    pass


def find_agent_assignments(
    trees: list[ast.AST],
    model_clients: dict[str, ModelClient],
    function_tools: dict[str, FunctionTool],
    all_functions: dict[str, FunctionDefinition],
    mcp_adapters_to_servers: dict[str, MCPServer],
    listed_mcp_tool_adapters: dict[str, MCPServer],
) -> dict[str, Agent]:
    """
    Tracks assignments like:
    agent = Agent(name="MyAgent", tools=[tool1, tool2], model_client=model_client, system_message="...")
    """
    pass


def find_teams(trees: list[ast.AST], agents: dict[str, Agent]) -> list[Team]:
    """
    Finds all Autogen teams created in the code.
    """
    pass
