import re

from agentic_radar.graph import (
    Agent,
    EdgeDefinition,
    GraphDefinition,
    NodeDefinition,
    NodeType,
    ToolType,
)

from .models import Agent as AutogenAgent
from .models import Team, TeamType


def get_swarm_team_edges(team: Team) -> list[EdgeDefinition]:
    pass


def get_round_robin_team_edges(team: Team) -> list[EdgeDefinition]:
    pass


def get_selector_team_edges(team: Team) -> list[EdgeDefinition]:
    pass


def _add_agent_node(
    agent: AutogenAgent,
    nodes: list[NodeDefinition],
    edges: list[EdgeDefinition],
    tools: list[NodeDefinition],
    agents: list[Agent],
) -> NodeDefinition:
    pass


def create_graph_definition(
    name: str, teams: list[Team], teamless_agents: list[AutogenAgent]
) -> GraphDefinition:
    pass
