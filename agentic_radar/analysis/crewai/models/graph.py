import json
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field

from agentic_radar.analysis.crewai.models.mcp import CrewAIMCPServer

from .tool import CrewAITool


class CrewAINodeType(str, Enum):
    AGENT = "Agent"
    TOOL = "Tool"
    CUSTOM_TOOL = "CustomTool"
    BASIC = "Basic"
    MCP = "MCP"


class CrewAINode(BaseModel):
    name: str = Field(..., description="Name of the node")
    type: CrewAINodeType = Field(..., description="Type of the node")
    description: Optional[str] = Field(
        default=None,
        description="Short description of the node, used mainly for tool descriptions",
    )

    class Config:
        frozen = True  # Makes it hashable and immutable


class CrewAIEdge(BaseModel):
    start_node: str = Field(..., description="Name of the starting node")
    end_node: str = Field(..., description="Name of the end node")
    condition: Optional[str] = Field(
        default=None, description="Optional condition for the edge"
    )

    class Config:
        frozen = True  # Makes it hashable and immutable


class CrewAIGraph(BaseModel):
    name: str = Field(..., description="Name of the graph")
    nodes: set[CrewAINode] = Field(
        default_factory=set, description="List of nodes in the graph"
    )
    edges: set[CrewAIEdge] = Field(
        default_factory=set, description="List of edges in the graph"
    )

    def create_agents(self, agents: set[str]):
        pass

    def create_tools(self, tools: list[CrewAITool]):
        pass

    def create_mcp_servers(self, mcp_servers: list[CrewAIMCPServer]):
        pass

    def connect_agent_to_mcps(self, agent: str, mcp_servers: list[CrewAIMCPServer]):
        pass

    def connect_agent_to_tools(self, agent: str, tools: list[CrewAITool]):
        pass

    def connect_agents(self, agent_connections: dict[str, list[str]]):
        pass

    def add_start_end_nodes(self, start_agents: list[str], end_agents: list[str]):
        pass

    def is_agent_in_graph(self, agent: str):
        pass
