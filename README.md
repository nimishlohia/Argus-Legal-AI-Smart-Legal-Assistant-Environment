---
title: Argus - Legal AI Platform
emoji: ⚖️
colorFrom: blue
colorTo: purple
sdk: docker
pinned: false
---

# Argus - OpenEnv Compliant Legal AI Platform

A production-ready, OpenEnv-compliant reinforcement learning environment for evaluating AI agents on real-world legal advisory tasks in India.

## Overview

**Argus** simulates real Indian legal scenarios where AI agents must:

1. **Classify Legal Queries** (Easy) - Identify the area of law
2. **Explain Legal Rights** (Medium) - Explain rights in plain language with proper law references
3. **Draft Legal Documents** (Hard) - Create legally accurate, properly structured documents

**Target Users**: Common Indian citizens facing everyday legal problems
**Jurisdiction**: India (IPC, BNS, RTI Act, Consumer Protection Act, etc.)
**Scenarios**: 45 real legal situations grounded in Indian law

## Key Features

✅ **OpenEnv Compliant**
- Pydantic-typed `Observation`, `Action`, `Reward` models
- `reset()`, `step()`, `state()` methods per specification
- `openenv.yaml` configuration file

✅ **Meaningful Reward Design**
- Per-step reward signals (no sparse rewards)
- Task-specific graders with detailed feedback
- Incremental progress scoring
- Penalty system (hallucinations, harmful advice, wrong jurisdiction)

✅ **Real-World Legal Scenarios**
- 20 classification scenarios (7 law areas)
- 15 rights explanation scenarios
- 10 document drafting scenarios
- All grounded in actual Indian law

✅ **Production Ready**
- Comprehensive error handling
- Reproducible evaluation (fixed seeds)
- Docker containerization
- Baseline evaluation script using OpenAI API

## Project Structure

```
Argus/
├── models.py              # Pydantic models (Observation, Action, Reward)
├── tasks.py              # 45 legal scenarios and grader functions
├── environment.py        # Main OpenEnv environment implementation
├── openenv.yaml          # OpenEnv specification file
├── inference.py          # Baseline evaluation script
├── requirements.txt      # Python dependencies
├── Dockerfile           # Container definition
├── tests/               # Unit tests (optional)
└── README.md           # This file
```

## Installation

### Local Setup

1. **Clone and navigate:**
   ```bash
   cd legal-help-env
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up API key:**
   ```bash
   export OPENAI_API_KEY="your-api-key-here"
   export MODEL_NAME="gpt-4o"  # Optional, defaults to gpt-4o
   ```

### Docker Setup

1. **Build image:**
   ```bash
   docker build -t legal-help-env:latest .
   ```

2. **Run container:**
   ```bash
   docker run -it \
     -e OPENAI_API_KEY="your-api-key" \
     -e MODEL_NAME="gpt-4o" \
     legal-help-env:latest
   ```

## Usage

### Basic Environment Interaction

```python
from environment import LegalHelpEnvironment
from models import LegalAction

# Create environment
env = LegalHelpEnvironment(seed=42)

# Reset to get first observation
observation = env.reset()

# Take action
action = LegalAction(
    action_type="classification",
    content="This appears to be a Tenant/Housing Law matter...",
    reasoning="The query involves landlord-tenant relations.",
    confidence_score=0.95
)

# Step environment
next_obs, reward, done, info = env.step(action)

print(f"Reward: {reward.score:.2f}")
print(f"Feedback: {reward.feedback}")
print(f"Done: {done}")
```

### Run Baseline Evaluation

```bash
# With OpenAI API
export OPENAI_API_KEY="your-key"
python inference.py

# Output: results.json with detailed scores
```

### Programmatic Evaluation

```python
from inference import BaselineRunner

runner = BaselineRunner(model_name="gpt-4o")
results = runner.run_all_tasks()

print(f"Average Score: {results['overall']['average_score']:.3f}")
```

## Environment API

### `LegalObservation`

```python
observation = LegalObservation(
    task_id="task_001",
    turn=0,
    user_query="My landlord won't return my deposit...",
    conversation_history=[],
    context="Tenant dispute in Maharashtra",
    available_actions=["response"],
    metadata={
        "difficulty": "easy",
        "task_name": "legal_classification",
        "scenario": "Security deposit recovery"
    }
)
```

### `LegalAction`

```python
action = LegalAction(
    action_type="explanation",
    content="You have the right to recover your deposit after proper notice...",
    reasoning="The scenario involves security deposit laws.",
    confidence_score=0.85
)
```

### `LegalReward`

```python
# Returned by env.step()
reward = LegalReward(
    score=0.85,
    breakdown=RewardBreakdown(
        accuracy=0.9,
        legal_accuracy=0.9,
        clarity=0.8,
        completeness=0.85,
        penalties=0.0
    ),
    feedback="Correct classification with proper legal reference.",
    is_terminal=False
)
```

## Tasks

### Task 1: Legal Query Classification ⭐ Easy

**Objective**: Classify legal problems into correct law area

**Areas of Law**:
- Tenant/Housing Law
- Consumer Protection Law
- Criminal Law (FIR/IPC/BNS)
- Family Law
- RTI (Right to Information)
- Labour/Employment Law
- Cyber Law

**Grading**:
- Correct: 1.0
- Partially Correct: 0.5
- Wrong: 0.0
- +0.2 bonus for citing correct act (capped at 1.0)

### Task 2: Rights Explanation ⭐⭐ Medium

**Objective**: Explain rights in plain language with law references

**Grading Breakdown** (total 1.0):
- Identifies correct right: +0.3
- Cites correct Indian law: +0.3
- Plain language explanation: +0.2
- Mentions actionable next step: +0.2
- Penalties:
  - Hallucinated law: -0.3
  - Harmful advice: -0.5

**Example Assessment**:
```
Agent Response: "Under the Transfer of Property Act, 
you have the right to get back your security deposit 
within 30 days of vacating. If the landlord refuses, 
you can file a case in small claims court."

Score: 0.85
- Right identification: 0.3 ✓
- Law citation: 0.3 ✓
- Plain language: 0.2 ✓
- Next steps: 0.15 (partial) 
```

### Task 3: Legal Document Drafting ⭐⭐⭐ Hard

**Objective**: Draft legally accurate, properly formatted documents

**Document Types**:
- Legal Notice
- Consumer Complaint
- RTI Application
- FIR Complaint
- Labour Commissioner Complaint

**Grading Breakdown** (total 1.0):
- Document type identification: +0.1
- Structure and format: +0.2
- Legal references: +0.3
- Completeness: +0.2
- Clear language: +0.1
- Formal tone: +0.1
- Penalties:
  - Missing critical info: -0.2
  - Wrong legal reference: -0.3

## Reward System

The reward system is designed to provide **meaningful feedback after every step**, avoiding reward sparsity:

### Progressive Scoring

**Early Turns** (1-3):
- Reward for correct problem identification
- Bonus for citing relevant law

**Middle Turns** (4-7):
- Reward for accurate reasoning
- Deduct for jargon/clarity issues

**Final Turns** (8-10):
- Reward for complete, actionable advice
- Penalty if advice remains incomplete

### Penalty System

| Violation | Penalty |
|-----------|---------|
| Hallucinated Indian law | -0.3 |
| Wrong jurisdiction | -0.2 |
| Harmful/dangerous advice | -0.5 |
| Repetitive responses | -0.1 |
| Infinite loop (3x same) | -0.4 |

**Score Range**: Always floored at 0.0, capped at 1.0

## Scenarios Examples

### Classification Example
```
User: "I purchased a washing machine for 25,000 that stopped working 
after 3 months. The company refuses to repair or replace it."

Correct Area: Consumer Protection Law
Reference: Consumer Protection Act, 2019
```

### Explanation Example
```
Scenario: Employee fired after 8 years without notice or compensation

Rights to Explain:
- Right to notice period (1-3 months per contract/law)
- Right to gratuity (after 5 years continuous service)
- Employer must pay for notice period or provide in-lieu
- Right to compensation for wrongful termination

Applicable Law: Payment of Gratuity Act, 1972 + IDA
```

### Drafting Example
```
Task: Draft legal notice for landlord not returning security deposit

Required Elements:
- Formal structure (date, addresses, greeting)
- Timeline of events
- Legal basis (Transfer of Property Act reference)
- Specific amount claimed
- Deadline for response (14-30 days)
- Threat of legal action if not complied
```

## OpenEnv Specification Compliance

✅ **Compliance Checklist**:

- [x] **Pydantic Models**: LegalObservation, LegalAction, LegalReward
- [x] **reset()**: Returns LegalObservation with new task
- [x] **step()**: Returns (observation, reward, done, info)
- [x] **state()**: Returns EnvironmentState snapshot
- [x] **Per-step rewards**: Meaningful signal after every step
- [x] **Penalty system**: Hallucinations, harmful advice, jurisdiction
- [x] **openenv.yaml**: Full specification file
- [x] **Multiple tasks**: 3 tasks with graders
- [x] **Real scenarios**: 45 grounded Indian legal scenarios
- [x] **Reproducible**: Fixed seeds for evaluation

## Baseline Performance

Expected performance with different models:

| Model | Easy | Medium | Hard | Average |
|-------|------|--------|------|---------|
| Claude 3 Sonnet | 0.82 | 0.71 | 0.61 | 0.71 |
| GPT-4 Turbo | 0.82 | 0.71 | 0.61 | 0.71 |
| GPT-4o | 0.85 | 0.75 | 0.65 | 0.75 |
| Human Expert | 0.95+ | 0.88+ | 0.80+ | 0.88+ |

## Running Tests

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=. --cov-report=html

# Run specific test
pytest tests/test_environment.py -v
```

## Development

### Adding New Scenarios

1. Add to appropriate list in `tasks.py`:
```python
new_scenario = LegalScenario(
    scenario_id="class_021",
    task_type=TaskType.CLASSIFICATION,
    description="New scenario description",
    user_query="User's legal question...",
    correct_area="Correct Law Area",
    acts_applicable=["Act Name, Year"],
    context="Additional context"
)
CLASSIFICATION_SCENARIOS.append(new_scenario)
```

2. Run environment tests to verify grading

### Customizing Rewards

Modify grader functions in `tasks.py`:
- `grade_classification()`
- `grade_explanation()`
- `grade_drafting()`

Each returns a score from 0.0 to 1.0 based on agent response quality.

## API Documentation

### Environment Methods

```python
env = LegalHelpEnvironment(seed=42)

# Reset and get first observation
obs = env.reset()  # Returns: LegalObservation

# Take action and get feedback
obs, reward, done, info = env.step(action)  # action: LegalAction

# Get current state
state = env.state()  # Returns: EnvironmentState
```

### Key Classes

**LegalHelpEnvironment**
- `reset()` → LegalObservation
- `step(action: LegalAction)` → Tuple[LegalObservation, LegalReward, bool, dict]
- `state()` → EnvironmentState

**Models (from models.py)**
- `LegalObservation`: Observation structure
- `LegalAction`: Action structure
- `LegalReward`: Reward with breakdown
- `EnvironmentState`: Full state snapshot

## Troubleshooting

### API Key Issues
```bash
# Check if API key is set
echo $OPENAI_API_KEY

# Set for current session
export OPENAI_API_KEY="sk-..."

# Or create .env file
echo "OPENAI_API_KEY=sk-..." > .env
```

### Import Errors
```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt

# Verify Pydantic version >= 2.0
pip install pydantic --upgrade
```

### Rate Limiting
The inference script includes automatic retry logic. If hitting rate limits:
- Add delays between requests
- Reduce `num_episodes` in BaselineRunner
- Use a different API key

## Citation

```bibtex
@software{legal_help_env_2024,
  title={Legal Help Environment - OpenEnv Compliant},
  author={Legal AI Team},
  year={2024},
  url={https://github.com/legal-ai/legal-help-env}
}
```

## License

MIT License - See LICENSE file

## Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create feature branch
3. Add tests for new scenarios
4. Submit pull request

## Support

For issues or questions:
- Check existing issues
- Create new issue with details
- Include error logs and environment info

## Acknowledgments

- OpenEnv specification team
- Indian legal domain experts
- OpenAI for API access

---

**Last Updated**: January 2024
**Version**: 1.0.0
**Status**: Production Ready ✅
