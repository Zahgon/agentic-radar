import ast
from typing import Union

from pydantic import ValidationError

from ...ast_utils import (
    get_keyword_arg_value,
    get_nth_arg_value,
    get_simple_identifier_name,
    get_string_keyword_arg,
    is_function_call,
    is_simple_identifier,
)
from ...utils import walk_python_files
from ..exceptions import InvalidAgentConstructorError, InvalidHandoffDefinitionError
from ..models import Agent, MCPServerInfo, Tool
from .mcp import HOSTED_MCP_SERVER_TOOL_FUNC_NAME, _extract_hosted_mcp_tool


class AgentsVisitor(ast.NodeVisitor):
    AGENT_CLASS_NAME = "Agent"
    HANDOFF_FUNCTION_NAME = "handoff"

    def __init__(
        self,
        tool_assignments: dict[str, Tool],
        predefined_tools: dict[str, Tool],
        mcp_servers: dict[str, MCPServerInfo],
    ):
        super().__init__()
        self.tool_assignments = tool_assignments
        self.predefined_tools = predefined_tools
        self.mcp_servers = mcp_servers
        self.handoff_assignments: dict[str, str] = {}
        self.agent_assignments: dict[str, Agent] = {}

    def visit_Assign(self, node):
        pass

    def _visit_agent_assignment(self, node: ast.Assign) -> None:
        pass

    def _visit_handoff_assignment(self, node: ast.Assign) -> None:
        pass

    def _extract_agent(self, agent_node: ast.Call) -> Agent:
        pass

    def _extract_agent_name(self, agent_node: ast.Call) -> str:
        pass

    def _extract_agent_tools(self, agent_node: ast.Call) -> list[Tool]:
        pass

    def _extract_agent_guardrails(self, agent_node: ast.Call) -> dict[str, list[str]]:
        def extract_guardrail_names(node: Union[ast.AST, None]):
            pass

        pass

    def _extract_agent_handoffs(self, agent_node: ast.Call) -> list[str]:
        pass

    def _is_tool_node_hosted_mcp_server(self, tool_node: ast.AST) -> bool:
        pass

    def _extract_agent_mcp_servers(self, agent_node: ast.Call) -> list[MCPServerInfo]:
        pass

    def _extract_agent_tool(self, tool_node: ast.AST) -> Tool:
        pass

    def _extract_hosted_mcp_servers_from_tools(
        self, agent_node: ast.Call
    ) -> list[MCPServerInfo]:
        # Handle special case: HostedMCPServer tool
        pass

    def _extract_handoff(self, handoff_node: ast.AST) -> str:
        """Extract handoffs from AST node.
        Examples of handoffs in source code which will get recognized by this method: `myagent` (variable which holds an agent), `myhandoff` (variable which holds a handoff object), `handoff(myagent)`, `handoff(agent=myagent)`

        Args:
            handoff_node (ast.AST): AST node which represents a handoff

        Returns:
            str: name of the target agent for the handoff
        """
        pass

    def _extract_as_tool(self, as_tool_node: ast.Call) -> Tool:
        pass


def collect_agent_assignments(
    root_dir: str,
    tool_assignments: dict[str, Tool],
    predefined_tools: dict[str, Tool],
    mcp_servers: dict[str, MCPServerInfo],
) -> dict[str, Agent]:
    pass
