import json
import os
from typing import List, Tuple

from ...analysis.analyze import Analyzer
from ...graph import GraphDefinition
from .converter import convert_connections, convert_nodes
from .models import N8nConnection, N8nNode
from .parsing import parse_n8n_connections, parse_n8n_nodes


class N8nAnalyzer(Analyzer):
    def __init__(self):
        super().__init__()

    def parse_n8n_configs(
        self, root_directory: str
    ) -> Tuple[List[N8nNode], List[N8nConnection], str]:
        pass

    def analyze(self, root_directory: str) -> GraphDefinition:
        pass
