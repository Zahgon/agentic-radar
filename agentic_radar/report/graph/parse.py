from typing import List

from pydantic import BaseModel, Field

from ... import graph
from .edge import ConditionalEdge, DefaultEdge, Edge
from .graph import Graph
from .node import AgentNode, BasicNode, CustomToolNode, MCPServerNode, Node, ToolNode


class NodeDefinition(graph.NodeDefinition):
    def parse(self) -> Node:
        pass


class EdgeDefinition(graph.EdgeDefinition):
    def parse(self) -> Edge:
        pass


class GraphDefinition(BaseModel):
    name: str
    framework: str

    nodes: List[NodeDefinition]
    edges: List[EdgeDefinition]

    agents: List[graph.Agent] = Field(default_factory=list)
    tools: List[NodeDefinition] = Field(default_factory=list)
    hardened_prompts: dict[str, str] = Field(default_factory=dict)


def from_definition(definition: GraphDefinition) -> Graph:
    pass


def from_json(definition: str) -> Graph:
    pass


def from_dict(definition: dict) -> Graph:
    pass
