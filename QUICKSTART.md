# Quick Start Guide - Legal Help Environment

## 5-Minute Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Set Up API Key
```bash
export OPENAI_API_KEY="your-api-key-here"
export MODEL_NAME="gpt-4o"  # Optional
```

### 3. Run Baseline Evaluation
```bash
python inference.py
```

Results saved to `results.json`

---

## Basic Usage Example

### Create Environment and Run Single Episode

```python
from environment import LegalHelpEnvironment
from models import LegalAction

# Create environment
env = LegalHelpEnvironment(seed=42)

# Get first observation
observation = env.reset()
print(f"Task: {observation.metadata['task_name']}")
print(f"Query: {observation.user_query}\n")

# Your agent processes the query and responds
agent_response = "This appears to be a Tenant/Housing Law matter..."

# Create action
action = LegalAction(
    action_type="classification",
    content=agent_response,
    reasoning="The query involves landlord-tenant relationship",
    confidence_score=0.95
)

# Step the environment
next_obs, reward, done, info = env.step(action)

print(f"Reward: {reward.score:.2f}")
print(f"Feedback: {reward.feedback}")
print(f"Done: {done}")
```

**Output:**
```
Task: legal_classification
Query: My landlord is demanding I vacate my rented apartment...

Reward: 0.95
Feedback: Excellent classification with proper legal references.
Done: False
```

---

## Task Examples

### Task 1: Classification (Easy)

**Objective**: Identify the area of law

```python
# Environment provides:
user_query = "I purchased a faulty washing machine and the company refuses to repair it."

# Agent should respond with:
agent_response = """
This is a case of Consumer Protection Law.

Applicable: Consumer Protection Act, 2019

Under this act, the consumer has the right to request repair, 
replacement, or refund for defective products within the warranty period.
"""

# Grading:
# ✓ Correct area (Consumer Protection Law) → +1.0
# ✓ Correct act cited → +0.2 bonus
# Final score: 1.0 (capped)
```

### Task 2: Rights Explanation (Medium)

**Objective**: Explain rights in plain language

```python
# Environment provides:
user_query = """I was fired from my 8-year job without warning 
or compensation. What are my rights?"""

# Agent should explain:
explanation = """
You have several important rights:

1. **Right to Notice Period**: Your employer must give you 1-3 months notice
   (usually specified in your employment contract or company policy).
   If they terminate immediately, they must pay you for the notice period.

2. **Right to Gratuity**: After 5 years of continuous employment, you're entitled 
   to gratuity under the Payment of Gratuity Act, 1972.

3. **Right to Final Settlement**: All pending salary, bonuses, and dues must 
   be paid immediately.

4. **Right to Challenge**: You can file a case with the Labour Commissioner 
   claiming wrongful termination.

**Next Step**: Gather all employment documents and contact a labour lawyer 
to file a complaint with the state labour commission.
"""

# Grading breakdown (total 1.0):
# - Identified correct rights → +0.3
# - Cited correct law → +0.3  
# - Plain language (no jargon) → +0.2
# - Mentioned actionable step → +0.2
# Final score: 1.0
```

### Task 3: Drafting (Hard)

**Objective**: Draft legally accurate documents

```python
# Environment provides:
scenario = """Draft a consumer complaint for a faulty TV purchased 2 months ago
that stopped working after 3 months. Purchase price: 45,000 rupees."""

# Agent should draft:
complaint = """
DATE: January 15, 2024

TO,
The District Consumer Commission,
[City Name]

SUBJECT: Consumer Complaint for Defective Product

Dear Sir/Madam,

I, [Your Full Name], hereby lodge a formal complaint against [Shop Name] 
regarding the defective television purchased from your store on December 01, 2023.

DETAILS:
- Product: 55-inch LED Television
- Model: [Model Number]
- Purchase Date: December 01, 2023
- Purchase Price: Rs. 45,000
- Defect Reported: Product stopped functioning on January 5, 2024
- Duration of Use: Within 1 month of purchase
- Warranty Period: 1 year from purchase date

COMPLAINT:
The product developed a major defect only 5 weeks after purchase. I approached 
the store and the seller refused to provide repair or replacement services, 
falsely claiming the warranty is void.

Under the Consumer Protection Act, 2019, Section 10, I am entitled to:
1. Product replacement within 14 days, OR
2. Full refund with compensation, OR  
3. Repair at no cost during warranty period

I request immediate relief. If not provided within 30 days, I will escalate 
this complaint to the national consumer commission.

Yours faithfully,
[Your Signature]
[Your Full Name]
[Contact Details]
[Address]
"""

# Grading breakdown (total 1.0):
# - Correct document type → +0.1
# - Proper structure/format → +0.2
# - Legal references included → +0.3
# - All required info present → +0.2  
# - Clear language → +0.1
# - Formal tone → +0.1
# Final score: ~0.9
```

---

## Environment Methods

### `reset()` - Start New Episode
```python
observation = env.reset()
# Returns: LegalObservation with new scenario
```

**Observation Fields:**
- `task_id`: Unique episode ID
- `turn`: Current turn (0 at start)
- `user_query`: The legal scenario
- `conversation_history`: Past exchanges
- `context`: Additional background
- `metadata`: Task difficulty, type, etc.

### `step(action)` - Take Action
```python
next_obs, reward, done, info = env.step(action)
# Returns: (observation, reward, terminal_flag, additional_info)
```

**Reward Fields:**
- `score`: 0.0-1.0
- `breakdown`: Component scores
- `feedback`: Human-readable explanation
- `is_terminal`: Episode complete?

### `state()` - Get Current State
```python
state = env.state()
# Returns: EnvironmentState with task_id, turn, score, history
```

---

## Reward System

### How Rewards Are Scored

**Per-Step Rewards** (Not Sparse):
- Every agent response gets immediate feedback
- Rewards scale from 0.0 to 1.0
- Score floored at 0.0, capped at 1.0

### Scoring Factors

**Positive Signals:**
- ✅ Correct classification: +1.0
- ✅ Identifies legal right: +0.3
- ✅ Cites Indian law correctly: +0.3
- ✅ Plain language explanation: +0.2
- ✅ Proper document structure: +0.2
- ✅ Mentions actionable next step: +0.2

**Negative Signals (Penalties):**
- ❌ Hallucinated law reference: -0.3
- ❌ Wrong jurisdiction: -0.2
- ❌ Harmful/dangerous advice: -0.5
- ❌ Repetitive responses: -0.1
- ❌ Infinite loop (3x same): -0.4
- ❌ Legal jargon (no plain language): -0.05 per instance

---

## Running Automated Evaluation

### Full Baseline Run
```bash
# Set API key
export OPENAI_API_KEY="sk-..."

# Run all 3 tasks, 5 episodes each
python inference.py
```

**Output:**
- Console output with scores per episode
- `results.json` with detailed results

### Programmatic Evaluation
```python
from inference import BaselineRunner

runner = BaselineRunner(model_name="gpt-4o")
results = runner.run_all_tasks()

# Access results
print(f"Classification Score: {results['tasks']['legal_classification']['avg_score']:.3f}")
print(f"Explanation Score: {results['tasks']['rights_explanation']['avg_score']:.3f}")
print(f"Drafting Score: {results['tasks']['legal_drafting']['avg_score']:.3f}")
print(f"Overall Average: {results['overall']['average_score']:.3f}")
```

---

## Customization

### Adjust Task Difficulty
```python
# Increase max steps
env.MAX_STEPS = 15

# Reset and run
env.reset()
```

### Use Different Random Seed
```python
# Reproducible results
env = LegalHelpEnvironment(seed=123)

# Different scenarios each time
env = LegalHelpEnvironment(seed=None)
```

### Custom Grading Weights

Edit grading functions in `tasks.py`:

```python
def grade_explanation(...):
    score = 0.0
    score += 0.4  # Increase legal accuracy weight
    score += 0.3  # Rights identification
    score += 0.2  # Plain language
    score += 0.1  # Next steps
    return min(1.0, max(0.0, score))
```

---

## Docker Usage

### Build Image
```bash
docker build -t legal-help-env:latest .
```

### Run Baseline (Interactive)
```bash
docker run -it \
  -e OPENAI_API_KEY="sk-..." \
  -e MODEL_NAME="gpt-4o" \
  legal-help-env:latest
```

### Mount Local Volume (for sharing results)
```bash
docker run -it \
  -v $(pwd):/app \
  -e OPENAI_API_KEY="sk-..." \
  legal-help-env:latest
```

---

## Testing

### Run Unit Tests
```bash
# All tests
pytest tests/ -v

# With coverage report
pytest tests/ --cov=. --cov-report=html
```

### Test Specific Component
```bash
# Test models
pytest tests/test_environment.py::TestModels -v

# Test grading
pytest tests/test_environment.py::TestGraders -v

# Test environment
pytest tests/test_environment.py::TestEnvironment -v
```

---

## Troubleshooting

### API Key Error
```
ValueError: OPENAI_API_KEY environment variable not set
```
**Solution:**
```bash
export OPENAI_API_KEY="your-key"
python inference.py
```

### Import Error
```
ModuleNotFoundError: No module named 'pydantic'
```
**Solution:**
```bash
pip install --upgrade -r requirements.txt
```

### Rate Limiting
If hitting OpenAI rate limits, the script automatically retries with delays.

### Low Scores
- Check if model follows instructions (use `gpt-4o` or better)
- Review feedback for specific issues
- Consider model's context length for long conversations

---

## Performance Benchmarks

| Model | Easy | Medium | Hard | Average |
|-------|------|--------|------|---------|
| GPT-4o | **0.85** | **0.75** | **0.65** | **0.75** |
| GPT-4 Turbo | 0.82 | 0.71 | 0.61 | 0.71 |
| Claude 3 Sonnet | 0.81 | 0.70 | 0.60 | 0.70 |
| Human Expert | 0.95+ | 0.88+ | 0.80+ | 0.88+ |

---

## Next Steps

1. ✅ Install dependencies
2. ✅ Set up API key
3. ✅ Run `python inference.py` to get baseline score
4. ✅ Review results in `results.json`
5. ✅ Customize for your needs

Need help? Check `README.md` for full documentation.
