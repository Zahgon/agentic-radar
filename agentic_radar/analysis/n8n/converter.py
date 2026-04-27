import json
from typing import Any, List, Optional, Tuple

import importlib_resources as resources

from ...graph import EdgeDefinition, NodeDefinition, NodeType, ToolType
from .models import N8nConnection, N8nNode


def convert_nodes(
    n8n_nodes: List[N8nNode],
) -> Tuple[List[NodeDefinition], List[NodeDefinition]]:
    pass


def convert_connections(n8n_connections: List[N8nConnection]) -> List[EdgeDefinition]:
    pass
