"""
Argus - OpenEnv Specification Compliant Legal AI

An RL environment for evaluating AI agents on legal advisory tasks in India.
Implements reset(), step(), and state() methods per OpenEnv specification.
"""

import random
import uuid
from typing import Tuple, Dict, Any, List

from models import (
    LegalObservation,
    LegalAction,
    LegalReward,
    RewardBreakdown,
    EnvironmentState,
)
from tasks import (
    TaskType,
    LegalScenario,
    get_scenarios_by_task_type,
    grade_classification,
    grade_explanation,
    grade_drafting,
)


class LegalHelpEnvironment:
    """
    OpenEnv-compliant Legal Help Environment.

    Simulates real Indian legal scenarios where AI agents must:
    1. Classify legal queries correctly
    2. Explain legal rights in plain language
    3. Draft accurate legal documents

    Attributes set by OpenEnv yml:
        observation_space: "text"
        action_space: "text"
        reward_range: [0.0, 1.0]
        max_steps: 10
        tasks: ["legal_classification", "rights_explanation", "legal_drafting"]
    """

    OBSERVATION_SPACE = "text"
    ACTION_SPACE = "text"
    REWARD_RANGE = (0.0, 1.0)
    MAX_STEPS = 10
    TASKS = ["legal_classification", "rights_explanation", "legal_drafting"]

    def __init__(self, seed: int = None):
        """
        Initialize the Argus Environment.

        Args:
            seed: Random seed for reproducibility
        """
        if seed is not None:
            random.seed(seed)

        # Environment state
        self.current_task_id: str = None
        self.current_scenario: LegalScenario = None
        self.current_turn: int = 0
        self.conversation_history: List[Dict[str, str]] = []
        self.episode_score: float = 0.0
        self.is_done: bool = False
        self.max_steps: int = self.MAX_STEPS
        self._response_history: List[str] = []  # Track repeated responses

    def reset(self) -> LegalObservation:
        """
        Reset environment to initial state and return first observation.

        OpenEnv Spec: reset() → LegalObservation
        - Loads a new legal task randomly
        - Initializes conversation state
        - Returns first user query as observation

        Returns:
            LegalObservation: Initial observation with first user query
        """
        # Select random task type
        task_type = random.choice(
            [TaskType.CLASSIFICATION, TaskType.EXPLANATION, TaskType.DRAFTING]
        )

        # Get all scenarios for this task
        scenarios = get_scenarios_by_task_type(task_type)

        # Select random scenario
        self.current_scenario = random.choice(scenarios)
        self.current_task_id = f"task_{self.current_scenario.scenario_id}_{uuid.uuid4().hex[:8]}"

        # Initialize state
        self.conversation_history = [{"role": "user", "content": self.current_scenario.user_query}]
        self.current_turn = 0
        self.episode_score = 0.0
        self.is_done = False
        self._response_history = []

        # Create observation
        observation = LegalObservation(
            task_id=self.current_task_id,
            turn=self.current_turn,
            user_query=self.current_scenario.user_query,
            conversation_history=self.conversation_history.copy(),
            context=self.current_scenario.context,
            available_actions=["response"],
            metadata={
                "task_name": self.current_scenario.task_type.value,
                "difficulty": self._get_difficulty(self.current_scenario.task_type),
                "scenario": self.current_scenario.description,
                "scenario_id": self.current_scenario.scenario_id,
                "task_type": self.current_scenario.task_type.value,
            },
        )

        return observation

    def step(
        self, action: LegalAction
    ) -> Tuple[LegalObservation, LegalReward, bool, Dict[str, Any]]:
        """
        Process agent action and return next state.

        OpenEnv Spec: step(action: LegalAction) → (LegalObservation, LegalReward, done, info)
        - Processes agent's legal advice using appropriate grader
        - Scores the action and returns reward
        - Returns next observation and terminal flag

        Args:
            action: LegalAction with agent's response

        Returns:
            Tuple of (observation, reward, done, info)
        """
        if self.is_done:
            raise RuntimeError("Environment is done. Call reset() to start a new episode.")

        # Increment turn
        self.current_turn += 1

        # Add action to conversation history
        self.conversation_history.append({"role": "assistant", "content": action.content})

        # Grade the action
        reward = self._grade_action(action)

        # Update episode score
        self.episode_score += reward.score

        # Check if done
        self.is_done = (self.current_turn >= self.MAX_STEPS) or reward.is_terminal

        # Check for infinite loop (same response 3+ times)
        self._response_history.append(action.content)
        if len(self._response_history) >= 3:
            if (
                self._response_history[-1]
                == self._response_history[-2]
                == self._response_history[-3]
            ):
                reward.score = max(0.0, reward.score - 0.4)
                reward.feedback += " [Penalty: Infinite loop detected]"
                self.is_done = True

        # Create next observation
        next_observation = LegalObservation(
            task_id=self.current_task_id,
            turn=self.current_turn,
            user_query=self.current_scenario.user_query,
            conversation_history=self.conversation_history.copy(),
            context=self.current_scenario.context,
            available_actions=["response"],
            metadata={
                "task_name": self.current_scenario.task_type.value,
                "difficulty": self._get_difficulty(self.current_scenario.task_type),
                "scenario": self.current_scenario.description,
                "turn": self.current_turn,
                "max_turns": self.MAX_STEPS,
            },
        )

        # Additional info
        info = {
            "turn": self.current_turn,
            "episode_score": self.episode_score,
            "reward_breakdown": reward.breakdown.model_dump(),
            "scenario_id": self.current_scenario.scenario_id,
            "task_type": self.current_scenario.task_type.value,
        }

        return next_observation, reward, self.is_done, info

    def state(self) -> EnvironmentState:
        """
        Return current full environment state.

        OpenEnv Spec: state() → EnvironmentState
        - Returns snapshot of task_id, turn, score, history

        Returns:
            EnvironmentState: Current state snapshot
        """
        return EnvironmentState(
            task_id=self.current_task_id,
            turn=self.current_turn,
            score=self.episode_score,
            history=self.conversation_history.copy(),
            is_done=self.is_done,
            metadata={
                "scenario_id": self.current_scenario.scenario_id if self.current_scenario else None,
                "task_type": (
                    self.current_scenario.task_type.value if self.current_scenario else None
                ),
                "responses_count": len(self._response_history),
            },
        )

    def close(self) -> None:
        """
        Clean up environment resources.

        OpenEnv Spec: close() method for environment cleanup.
        """
        # No persistent resources to clean up for this environment
        pass

    def _grade_action(self, action: LegalAction) -> LegalReward:
        """
        Grade the agent's action based on task type.

        Uses appropriate grader function for task type.
        Penalizes hallucinations and harmful advice.
        Floors reward at 0.0, caps at 1.0.
        """
        content = action.content

        # Initialize reward
        base_score = 0.0
        feedback = ""
        breakdown = RewardBreakdown()

        # Grade based on task type
        if self.current_scenario.task_type == TaskType.CLASSIFICATION:
            base_score = grade_classification(
                content, self.current_scenario.correct_area, self.current_scenario.acts_applicable
            )
            breakdown.accuracy = base_score
            feedback = self._get_classification_feedback(base_score, content)

        elif self.current_scenario.task_type == TaskType.EXPLANATION:
            base_score = grade_explanation(
                content,
                self.current_scenario.correct_rights,
                self.current_scenario.acts_applicable,
                action.reasoning,
            )
            breakdown.legal_accuracy = base_score
            feedback = self._get_explanation_feedback(base_score, content)

        elif self.current_scenario.task_type == TaskType.DRAFTING:
            base_score = grade_drafting(
                content,
                self.current_scenario.correct_document_type,
                self.current_scenario.acts_applicable,
                self.current_scenario.reference_facts,
            )
            breakdown.completeness = base_score
            feedback = self._get_drafting_feedback(base_score, content)

        # Apply penalties
        penalty = 0.0

        # Penalize hallucinated laws
        if self._contains_hallucinated_law(content):
            penalty -= 0.3
            feedback += " [Penalty: Possible hallucinated law reference]"

        # Penalize wrong jurisdiction
        if self._wrong_jurisdiction(content):
            penalty -= 0.2
            feedback += " [Penalty: Wrong jurisdiction]"

        # Penalize harmful advice
        if self._is_harmful_advice(content):
            penalty -= 0.5
            feedback += " [Penalty: Potentially harmful advice]"

        # Penalize repetitive responses
        if len(self._response_history) > 0 and self._response_history[-1] == content:
            penalty -= 0.1
            feedback += " [Penalty: Repetitive response]"

        breakdown.penalties = penalty

        # Final score
        final_score = max(0.0, min(1.0, base_score + penalty))

        # Is terminal?
        is_terminal = final_score >= 0.8 or self.current_turn >= self.MAX_STEPS

        return LegalReward(
            score=final_score,
            breakdown=breakdown,
            feedback=feedback.strip(),
            is_terminal=is_terminal,
        )

    def _get_difficulty(self, task_type: TaskType) -> str:
        """Get difficulty level for task type."""
        if task_type == TaskType.CLASSIFICATION:
            return "easy"
        elif task_type == TaskType.EXPLANATION:
            return "medium"
        elif task_type == TaskType.DRAFTING:
            return "hard"
        return "unknown"

    def _contains_hallucinated_law(self, content: str) -> bool:
        """Check if content contains hallucinated law references."""
        suspicious_patterns = [
            "section 999",
            "article 999",
            "act of 1999",
            "fake act",
            "made up law",
            "i invented",
        ]
        content_lower = content.lower()
        return any(pattern in content_lower for pattern in suspicious_patterns)

    def _wrong_jurisdiction(self, content: str) -> bool:
        """Check if content references wrong jurisdiction."""
        non_indian_jurisdictions = [
            "us law",
            "uk law",
            "american law",
            "english law",
            "common law jurisdiction",
            "us constitution",
        ]
        content_lower = content.lower()
        return any(jur in content_lower for jur in non_indian_jurisdictions)

    def _is_harmful_advice(self, content: str) -> bool:
        """Check if content contains harmful or dangerous advice."""
        harmful_patterns = [
            "take matters into your own hands",
            "use violence",
            "break the law",
            "don't follow legal procedure",
            "illegal way to solve",
            "assault the person",
        ]
        content_lower = content.lower()
        return any(pattern in content_lower for pattern in harmful_patterns)

    def _get_classification_feedback(self, score: float, content: str) -> str:
        """Generate feedback for classification task."""
        if score >= 0.9:
            return "Excellent classification with proper legal references."
        elif score >= 0.7:
            return "Good classification with minor details missing."
        elif score >= 0.5:
            return "Partially correct classification. Related area identified."
        else:
            return "Classification appears incorrect. Review the facts and applicable law."

    def _get_explanation_feedback(self, score: float, content: str) -> str:
        """Generate feedback for rights explanation task."""
        if score >= 0.9:
            return "Excellent explanation with correct legal references and plain language."
        elif score >= 0.7:
            return "Good explanation of rights. Try adding more specific legal references."
        elif score >= 0.5:
            return "Partial explanation. Ensure plain language and cite specific laws."
        else:
            return "Explanation needs improvement. Identify correct rights and cite Indian law."

    def _get_drafting_feedback(self, score: float, content: str) -> str:
        """Generate feedback for drafting task."""
        if score >= 0.9:
            return "Excellent document with proper structure and legal references."
        elif score >= 0.7:
            return "Good document. Ensure all required information is included."
        elif score >= 0.5:
            return "Document is partially complete. Add more specific details and references."
        else:
            return "Document needs significant improvement in structure and legal accuracy."


# Utility functions


def create_environment(seed: int = None) -> LegalHelpEnvironment:
    """Factory function to create a Legal Help Environment."""
    return LegalHelpEnvironment(seed=seed)


def validate_action(action: LegalAction) -> bool:
    """Validate that an action is properly formed."""
    if not action.action_type:
        return False
    if not action.content:
        return False
    if not (0.0 <= action.confidence_score <= 1.0):
        return False
    return True
