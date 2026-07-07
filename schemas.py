from typing import Optional
from pydantic import BaseModel


class ToolCall(BaseModel):
    tool: str
    arguments: dict


class AgentResponse(BaseModel):
    plan: str
    tool_call: Optional[ToolCall] = None
    final_response: Optional[str] = None