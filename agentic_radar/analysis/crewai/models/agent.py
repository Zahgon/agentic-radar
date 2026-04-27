from typing import Optional

from pydantic import BaseModel

from .mcp import CrewAIMCPServer
from .tool import CrewAITool


class PartialCrewAIAgent(BaseModel):
    role: Optional[str] = None
    goal: Optional[str] = None
    backstory: Optional[str] = None
    tools: Optional[list[CrewAITool]] = None
    mcp_servers: Optional[list[CrewAIMCPServer]] = None
    llm: Optional[str] = None
    system_template: Optional[str] = None
    prompt_template: Optional[str] = None
    response_template: Optional[str] = None
    use_system_prompt: Optional[bool] = True


class CrewAIAgent(BaseModel):
    role: str
    goal: str
    backstory: str
    tools: list[CrewAITool] = []
    mcp_servers: list[CrewAIMCPServer] = []
    llm: str = "gpt-4"
    use_system_prompt: bool = True
    system_template: Optional[str] = None
    prompt_template: Optional[str] = None
    response_template: Optional[str] = None

    @classmethod
    def from_partial_agent(cls, partial_agent: PartialCrewAIAgent) -> "CrewAIAgent":
        pass

    @classmethod
    def from_partial_agents(
        cls,
        code_partial_agent: PartialCrewAIAgent,
        yaml_partial_agent: PartialCrewAIAgent,
    ) -> "CrewAIAgent":
        pass
