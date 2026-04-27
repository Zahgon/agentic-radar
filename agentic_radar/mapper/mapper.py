import json
from typing import List, Literal

import importlib_resources as resources
from pydantic import BaseModel

from ..graph import GraphDefinition, NodeType, VulnerabilityDefinition


class VulnerabilityMapDefinition(BaseModel):
    type: NodeType
    match: Literal["name", "category"]
    value: str
    vulnerabilities: List[VulnerabilityDefinition]


def load_vulnerabilities() -> List[VulnerabilityMapDefinition]:
    pass


def map_vulnerabilities(graph: GraphDefinition):
    """Map vulnerabilities to nodes and tools in the graph"""
    pass
