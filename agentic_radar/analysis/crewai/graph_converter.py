from agentic_radar.analysis.crewai.models import (
    CrewAIAgent,
    CrewAIGraph,
    CrewAINodeType,
)
from agentic_radar.analysis.crewai.prompt import build_system_prompt
from agentic_radar.analysis.crewai.tool_categorizer import categorize_tool
from agentic_radar.graph import (
    Agent as ReportAgent,
)
from agentic_radar.graph import (
    EdgeDefinition,
    GraphDefinition,
    NodeDefinition,
    NodeType,
    ToolType,
)


def convert_graph(
    crewai_graph: CrewAIGraph, agents: dict[str, CrewAIAgent]
) -> GraphDefinition:
    """Convert CrewAI Graph to GraphDefinition."""
    pass
