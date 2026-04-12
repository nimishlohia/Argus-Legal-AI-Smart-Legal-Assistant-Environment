"""
Legal Help Environment Package

OpenEnv-compliant reinforcement learning environment for evaluating AI agents
on real-world legal advisory tasks in India.

Main Components:
- LegalHelpEnvironment: Main RL environment
- Models: Pydantic models for Observation, Action, Reward
- Tasks: 45 legal scenarios with graders
"""

from env.environment import LegalHelpEnvironment, create_environment, validate_action
from env.models import (
    LegalObservation,
    LegalAction,
    LegalReward,
    RewardBreakdown,
    EnvironmentState,
    ActionType,
)
from tasks import (
    TaskType,
    LegalScenario,
    LawArea,
    get_scenarios_by_task_type,
    get_scenario_by_id,
    get_all_scenarios,
    grade_classification,
    grade_explanation,
    grade_drafting,
)

__version__ = "1.0.0"
__author__ = "Legal AI Environment Team"
__all__ = [
    # Environment
    "LegalHelpEnvironment",
    "create_environment",
    "validate_action",
    # Models
    "LegalObservation",
    "LegalAction",
    "LegalReward",
    "RewardBreakdown",
    "EnvironmentState",
    "ActionType",
    # Tasks
    "TaskType",
    "LegalScenario",
    "LawArea",
    "get_scenarios_by_task_type",
    "get_scenario_by_id",
    "get_all_scenarios",
    "grade_classification",
    "grade_explanation",
    "grade_drafting",
]
