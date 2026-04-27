from pathlib import Path

from ...analysis.analyze import Analyzer
from ...graph import Agent, GraphDefinition, NodeType, ToolType
from ...graph import EdgeDefinition as Edge
from ...graph import NodeDefinition as Node
from .agent_tracking import (
    find_agent_llm_variables,
    find_functions_calling_agent_invoke,
)
from .custom_tools import get_all_custom_tools_from_directory
from .graph import parse_all_graph_instances_in_directory
from .mcp import get_all_mcp_servers_from_directory
from .predefined_tools import get_all_predefined_tools_from_directory
from .utils import build_global_registry

GRAPH_CLASS = "langgraph.graph.StateGraph"
COMMAND_CLASS = "langgraph.types.Command"
ADD_CONDITIONAL_EDGES_METHOD_NAME = "add_conditional_edges"
ADD_NODE_METHOD_NAME = "add_node"


class LangGraphAnalyzer(Analyzer):
    def __init__(self):
        super().__init__()

    def analyze(self, root_directory: str) -> GraphDefinition:
        pass
