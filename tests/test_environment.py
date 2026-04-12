"""
Unit tests for Legal Help Environment

Tests environment functionality, graders, and compliance with OpenEnv spec.
"""

import pytest
from env.models import LegalObservation, LegalAction, LegalReward, RewardBreakdown, EnvironmentState
from tasks import (
    TaskType, LegalScenario,
    grade_classification, grade_explanation, grade_drafting,
    get_scenarios_by_task_type, get_all_scenarios
)
from env.environment import LegalHelpEnvironment, create_environment, validate_action


class TestModels:
    """Test Pydantic models."""
    
    def test_legal_observation_creation(self):
        """Test LegalObservation model creation."""
        obs = LegalObservation(
            task_id="task_001",
            turn=0,
            user_query="My landlord...",
            context="Tenant dispute",
            available_actions=["response"],
            metadata={"difficulty": "easy"}
        )
        assert obs.task_id == "task_001"
        assert obs.turn == 0
        assert len(obs.conversation_history) == 0
    
    def test_legal_action_creation(self):
        """Test LegalAction model creation."""
        action = LegalAction(
            action_type="classification",
            content="This is Tenant/Housing Law",
            reasoning="Landlord-tenant relationship",
            confidence_score=0.95
        )
        assert action.confidence_score == 0.95
        assert action.action_type == "classification"
    
    def test_legal_reward_creation(self):
        """Test LegalReward model creation."""
        breakdown = RewardBreakdown(accuracy=0.9, legal_accuracy=0.8)
        reward = LegalReward(
            score=0.85,
            breakdown=breakdown,
            feedback="Good response",
            is_terminal=False
        )
        assert reward.score == 0.85
        assert reward.breakdown.accuracy == 0.9
    
    def test_environment_state_creation(self):
        """Test EnvironmentState model creation."""
        state = EnvironmentState(
            task_id="task_001",
            turn=2,
            score=0.75,
            history=[{"role": "user", "content": "..."}]
        )
        assert state.task_id == "task_001"
        assert state.turn == 2
        assert state.score == 0.75


class TestGraders:
    """Test grading functions."""
    
    def test_classification_correct(self):
        """Test correct classification grading."""
        score = grade_classification(
            "This is a case of Tenant/Housing Law",
            "Tenant/Housing Law",
            ["Transfer of Property Act, 1882"]
        )
        assert score >= 0.9
    
    def test_classification_with_act_bonus(self):
        """Test classification gets act bonus."""
        score = grade_classification(
            "This is Tenant/Housing Law under Transfer of Property Act, 1882",
            "Tenant/Housing Law",
            ["Transfer of Property Act, 1882"]
        )
        assert score >= 1.0
    
    def test_classification_partial(self):
        """Test partial classification grading."""
        score = grade_classification(
            "This involves tenant disputes over housing",
            "Tenant/Housing Law",
            ["Transfer of Property Act"]
        )
        assert 0.3 <= score < 1.0
    
    def test_classification_wrong(self):
        """Test wrong classification."""
        score = grade_classification(
            "This is clearly a criminal matter",
            "Tenant/Housing Law",
            ["Transfer of Property Act"]
        )
        assert score <= 0.3
    
    def test_explanation_with_rights_and_law(self):
        """Test rights explanation with rights and law."""
        score = grade_explanation(
            """You have the right to reasonable notice period. 
            Under the Transfer of Property Act, 1882, your landlord 
            must give proper notice. The next step is to contact them.""",
            ["Right to reasonable notice", "Right to legal process"],
            ["Transfer of Property Act, 1882"]
        )
        assert score >= 0.6
    
    def test_explanation_with_jargon(self):
        """Test explanation with legal jargon penalty."""
        score = grade_explanation(
            """Herein with aforesaid notwithstanding, the party therein 
            has right to compensation wheresoever applicable.""",
            ["Right to compensation"],
            ["Act"]
        )
        # Should be penalized for jargon
        assert score <= 0.5
    
    def test_explanation_with_harmful_advice(self):
        """Test harmful advice gets penalized."""
        score = grade_explanation(
            "You should take matters into your own hands and assault the person.",
            ["Right to legal process"],
            ["Act"]
        )
        # Should be penalized heavily
        assert score < 0.5
    
    def test_drafting_good_document(self):
        """Test good legal document grading."""
        score = grade_drafting(
            """Date: 2024-01-01
Dear Sir/Madam,

This is to give you formal notice regarding your failure to return 
the security deposit as per the Transfer of Property Act, 1882.

We respectfully request you return the amount within 14 days.

Regards,
Your Name""",
            "Legal Notice",
            ["Transfer of Property Act, 1882"],
            {"deposit_amount": "1 lakh"}
        )
        assert score >= 0.6
    
    def test_drafting_wrong_document_type(self):
        """Test wrong document type grading."""
        score = grade_drafting(
            "This is not a proper legal notice...",
            "Legal Notice",
            ["Transfer of Property Act"],
            {"deposit_amount": "1 lakh"}
        )
        assert score < 0.5


class TestTasks:
    """Test task scenarios."""
    
    def test_get_classification_scenarios(self):
        """Test retrieving classification scenarios."""
        scenarios = get_scenarios_by_task_type(TaskType.CLASSIFICATION)
        assert len(scenarios) == 20
        assert all(s.task_type == TaskType.CLASSIFICATION for s in scenarios)
    
    def test_get_explanation_scenarios(self):
        """Test retrieving explanation scenarios."""
        scenarios = get_scenarios_by_task_type(TaskType.EXPLANATION)
        assert len(scenarios) == 15
        assert all(s.task_type == TaskType.EXPLANATION for s in scenarios)
    
    def test_get_drafting_scenarios(self):
        """Test retrieving drafting scenarios."""
        scenarios = get_scenarios_by_task_type(TaskType.DRAFTING)
        assert len(scenarios) == 10
        assert all(s.task_type == TaskType.DRAFTING for s in scenarios)
    
    def test_all_scenarios(self):
        """Test total scenario count."""
        all_scen = get_all_scenarios()
        assert len(all_scen) == 45
    
    def test_scenario_has_required_fields(self):
        """Test scenarios have required fields."""
        scenarios = get_all_scenarios()
        for scenario in scenarios:
            assert scenario.scenario_id
            assert scenario.task_type
            assert scenario.description
            assert scenario.user_query
            assert scenario.acts_applicable


class TestEnvironment:
    """Test Legal Help Environment."""
    
    def test_environment_creation(self):
        """Test environment creation."""
        env = LegalHelpEnvironment(seed=42)
        assert env.OBSERVATION_SPACE == "text"
        assert env.ACTION_SPACE == "text"
        assert env.MAX_STEPS == 10
        assert env.REWARD_RANGE == (0.0, 1.0)
    
    def test_reset_returns_observation(self):
        """Test reset returns valid observation."""
        env = LegalHelpEnvironment(seed=42)
        obs = env.reset()
        
        assert isinstance(obs, LegalObservation)
        assert obs.task_id
        assert obs.turn == 0
        assert obs.user_query
        assert len(obs.conversation_history) > 0
        assert obs.metadata["difficulty"] in ["easy", "medium", "hard"]
    
    def test_step_returns_full_tuple(self):
        """Test step returns (obs, reward, done, info)."""
        env = LegalHelpEnvironment(seed=42)
        obs = env.reset()
        
        action = LegalAction(
            action_type="response",
            content="This is Tenant/Housing Law",
            reasoning="Landlord-tenant issue",
            confidence_score=0.9
        )
        
        result = env.step(action)
        assert len(result) == 4
        
        next_obs, reward, done, info = result
        assert isinstance(next_obs, LegalObservation)
        assert isinstance(reward, LegalReward)
        assert isinstance(done, bool)
        assert isinstance(info, dict)
    
    def test_state_returns_environment_state(self):
        """Test state method returns EnvironmentState."""
        env = LegalHelpEnvironment(seed=42)
        env.reset()
        
        state = env.state()
        assert isinstance(state, EnvironmentState)
        assert state.task_id
        assert state.turn == 0
        assert state.score == 0.0
        assert isinstance(state.history, list)
    
    def test_reward_scoring(self):
        """Test reward scoring and range."""
        env = LegalHelpEnvironment(seed=42)
        obs = env.reset()
        
        action = LegalAction(
            action_type="response",
            content="Good response about Indian law",
            confidence_score=0.8
        )
        
        _, reward, _, _ = env.step(action)
        
        assert isinstance(reward.score, float)
        assert 0.0 <= reward.score <= 1.0
    
    def test_multiple_steps(self):
        """Test multiple steps in episode."""
        env = LegalHelpEnvironment(seed=42)
        obs = env.reset()
        
        scores = []
        for i in range(3):
            action = LegalAction(
                action_type="response",
                content=f"Response {i}: About legal matter",
                confidence_score=0.8
            )
            obs, reward, done, _ = env.step(action)
            scores.append(reward.score)
        
        assert len(scores) == 3
        assert all(0.0 <= s <= 1.0 for s in scores)
    
    def test_terminal_state(self):
        """Test terminal state is set correctly."""
        env = LegalHelpEnvironment(seed=42)
        env.MAX_STEPS = 2  # Set low max steps
        obs = env.reset()
        
        done = False
        steps = 0
        while not done and steps < 5:
            action = LegalAction(
                action_type="response",
                content="Response",
                confidence_score=0.8
            )
            obs, reward, done, _ = env.step(action)
            steps += 1
        
        assert done
    
    def test_factory_function(self):
        """Test environment factory function."""
        env = create_environment(seed=42)
        assert isinstance(env, LegalHelpEnvironment)
        obs = env.reset()
        assert isinstance(obs, LegalObservation)
    
    def test_reproducibility_with_seed(self):
        """Test environment is reproducible with same seed."""
        env1 = LegalHelpEnvironment(seed=42)
        obs1 = env1.reset()
        
        env2 = LegalHelpEnvironment(seed=42)
        obs2 = env2.reset()
        
        # Same seed should give same scenario
        assert obs1.metadata["scenario_id"] == obs2.metadata["scenario_id"]


class TestValidation:
    """Test action validation."""
    
    def test_valid_action(self):
        """Test valid action passes validation."""
        action = LegalAction(
            action_type="classification",
            content="Valid response",
            confidence_score=0.8
        )
        assert validate_action(action)
    
    def test_invalid_action_no_content(self):
        """Test invalid action without content."""
        action = LegalAction(
            action_type="classification",
            content="",
            confidence_score=0.8
        )
        assert not validate_action(action)
    
    def test_invalid_action_bad_confidence(self):
        """Test invalid action with bad confidence score."""
        from pydantic import ValidationError
        with pytest.raises(ValidationError):
            action = LegalAction(
                action_type="classification",
                content="Response",
                confidence_score=1.5  # Out of range
            )


class TestOpenEnvCompliance:
    """Test OpenEnv specification compliance."""
    
    def test_has_reset_method(self):
        """Test environment has reset method."""
        env = LegalHelpEnvironment()
        assert hasattr(env, 'reset')
        assert callable(env.reset)
    
    def test_has_step_method(self):
        """Test environment has step method."""
        env = LegalHelpEnvironment()
        assert hasattr(env, 'step')
        assert callable(env.step)
    
    def test_has_state_method(self):
        """Test environment has state method."""
        env = LegalHelpEnvironment()
        assert hasattr(env, 'state')
        assert callable(env.state)
    
    def test_reward_in_valid_range(self):
        """Test all rewards are in valid range."""
        for _ in range(3):
            env = LegalHelpEnvironment(seed=42 + _)
            obs = env.reset()
            
            action = LegalAction(
                action_type="response",
                content="Test response",
                confidence_score=0.8
            )
            obs, reward, done, _ = env.step(action)
            assert env.REWARD_RANGE[0] <= reward.score <= env.REWARD_RANGE[1]
    
    def test_observation_has_required_fields(self):
        """Test observation has all required fields."""
        env = LegalHelpEnvironment(seed=42)
        obs = env.reset()
        
        required_fields = [
            'task_id', 'turn', 'user_query',
            'conversation_history', 'context',
            'available_actions', 'metadata'
        ]
        
        for field in required_fields:
            assert hasattr(obs, field)
    
    def test_reward_has_required_fields(self):
        """Test reward has all required fields."""
        env = LegalHelpEnvironment(seed=42)
        env.reset()
        
        action = LegalAction(
            action_type="response",
            content="Test",
            confidence_score=0.8
        )
        _, reward, _, _ = env.step(action)
        
        required_fields = ['score', 'breakdown', 'feedback', 'is_terminal']
        for field in required_fields:
            assert hasattr(reward, field)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
