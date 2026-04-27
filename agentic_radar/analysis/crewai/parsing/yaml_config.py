from typing import Any, Optional

import yaml

from agentic_radar.analysis.crewai.models import CrewAITool, PartialCrewAIAgent
from agentic_radar.analysis.crewai.tool_descriptions import (
    get_crewai_tools_descriptions,
)
from agentic_radar.analysis.utils import walk_yaml_files


def read_yaml_config_file(file_path) -> Any:
    pass


def is_agent_config(file_content: Any) -> bool:
    pass


def is_task_config(file_content: Any) -> bool:
    pass


def _extract_agents_from_config(
    file_content: dict[str, dict[str, Any]], crewai_tool_descriptions: dict[str, str]
) -> dict[str, PartialCrewAIAgent]:
    pass


def extract_task_agent_from_config(
    file_content: dict[str, dict[str, Any]],
) -> dict[str, str]:
    pass


def collect_agents_from_config(
    root_dir: str,
) -> dict[str, dict[str, PartialCrewAIAgent]]:
    pass


def collect_task_agents_from_config(root_dir: str) -> dict[str, dict[str, str]]:
    pass
