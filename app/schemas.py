from typing import Literal
from pydantic import BaseModel, Field


class TriageRequest(BaseModel):
    task: str = Field(..., min_length=5, description="Task or question to triage")
    complexity: Literal["low", "medium", "high"] = "medium"


class TriageResult(BaseModel):
    summary: str
    complexity_tier: Literal["low", "medium", "high"]
    next_steps: list[str]
    confidence: float = Field(..., ge=0.0, le=1.0)
