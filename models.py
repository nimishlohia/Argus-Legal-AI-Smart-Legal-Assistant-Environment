"""
Pydantic models for Argus - Legal Advisory Environment.
Defines typed observation, action, and reward models following OpenEnv spec.
"""

from typing import Dict, Any, List
from pydantic import BaseModel, Field, ConfigDict
from enum import Enum


class ActionType(str, Enum):
    """Types of actions an agent can take."""

    CLASSIFICATION = "classification"
    EXPLANATION = "explanation"
    DRAFTING = "drafting"
    CLARIFICATION = "clarification"


class LegalObservation(BaseModel):
    """
    Observation returned by the environment.

    Attributes:
        task_id: Unique identifier for the current task
        turn: Current turn number (0-indexed)
        user_query: The current query/scenario from the user
        conversation_history: List of previous exchanges
        context: Additional context about the legal scenario
        available_actions: List of valid action types for this task
        metadata: Extra metadata (difficulty, task_name, etc.)
    """

    task_id: str = Field(..., description="Unique task identifier")
    turn: int = Field(..., description="Current turn number")
    user_query: str = Field(..., description="Current query or scenario")
    conversation_history: List[Dict[str, str]] = Field(
        default_factory=list, description="List of {'role': 'user'/'assistant', 'content': '...'}"
    )
    context: str = Field(default="", description="Additional legal context")
    available_actions: List[str] = Field(
        default=["response"], description="Types of actions the agent can take"
    )
    metadata: Dict[str, Any] = Field(
        default_factory=dict, description="Task metadata: difficulty, task_name, scenario, etc."
    )

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "task_id": "task_001",
                "turn": 0,
                "user_query": "I am facing a tenant dispute with my landlord...",
                "conversation_history": [],
                "context": "Tenant-landlord dispute in Maharashtra",
                "available_actions": ["classification", "explanation"],
                "metadata": {
                    "difficulty": "easy",
                    "task_name": "legal_classification",
                    "scenario": "tenant_eviction",
                },
            }
        }
    )


class LegalAction(BaseModel):
    """
    Action taken by the agent in response to an observation.

    Attributes:
        action_type: Type of action (classification, explanation, drafting, etc.)
        content: The main response content from the agent
        reasoning: Explanation of why this action was taken
        confidence_score: Model's confidence in this action (0.0-1.0)
    """

    action_type: str = Field(..., description="Type of action taken")
    content: str = Field(..., description="Main response content")
    reasoning: str = Field(default="", description="Reasoning behind the action")
    confidence_score: float = Field(
        default=0.7, ge=0.0, le=1.0, description="Confidence score (0.0-1.0)"
    )

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "action_type": "classification",
                "content": "This is a case of Tenant/Housing Law under Indian law.",
                "reasoning": "The query mentions landlord-tenant relationship and eviction.",
                "confidence_score": 0.95,
            }
        }
    )


class RewardBreakdown(BaseModel):
    """Breakdown of reward components."""

    accuracy: float = Field(default=0.0, ge=0.0, le=1.0)
    legal_accuracy: float = Field(default=0.0, ge=0.0, le=1.0)
    clarity: float = Field(default=0.0, ge=0.0, le=1.0)
    completeness: float = Field(default=0.0, ge=0.0, le=1.0)
    penalties: float = Field(default=0.0, le=0.0)


class LegalReward(BaseModel):
    """
    Reward signal returned by the environment after each step.

    Attributes:
        score: Reward score (floored at 0.0, capped at 1.0)
        breakdown: Component-wise breakdown of the reward
        feedback: Human-readable feedback on the action
        is_terminal: Whether this is the final step for the task
    """

    score: float = Field(..., ge=0.0, le=1.0, description="Reward score (0.0-1.0)")
    breakdown: RewardBreakdown = Field(
        default_factory=RewardBreakdown, description="Component breakdown of reward"
    )
    feedback: str = Field(default="", description="Feedback on the action")
    is_terminal: bool = Field(default=False, description="Is this terminal state?")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "score": 0.85,
                "breakdown": {
                    "accuracy": 1.0,
                    "legal_accuracy": 0.9,
                    "clarity": 0.7,
                    "completeness": 0.8,
                    "penalties": 0.0,
                },
                "feedback": "Correct classification with proper legal reference.",
                "is_terminal": False,
            }
        }
    )


class EnvironmentState(BaseModel):
    """Complete state snapshot of the environment."""

    task_id: str
    turn: int
    score: float
    history: List[Dict[str, Any]]
    is_done: bool = False
    metadata: Dict[str, Any] = Field(default_factory=dict)
