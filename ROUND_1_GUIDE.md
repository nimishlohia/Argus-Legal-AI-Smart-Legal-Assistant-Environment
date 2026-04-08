# Round 1 OpenEnv Competition — Preparation Guide

Based on your **Argus** reference implementation

---

## 🎯 What You'll Do in Round 1

**Format**: Choose 1 of 4-5 problem statements → Build OpenEnv environment → Submit for evaluation

**Your Current Project** (`Argus`) is a **perfect example** of a complete Round 1 submission.

---

## 📋 Problem Statement Structure

When Round 1 opens, each problem statement will have:
- **Domain**: Real-world problem (not toy games)
- **Task Requirements**: Clear objectives with increasing difficulty
- **Evaluation Criteria**: How submissions will be scored
- **Constraints**: Runtime, memory, infrastructure limits

---

## 🔍 Evaluation Criteria Breakdown

### 1. **Runtime Correctness** ✅
**What it means**: Your submission runs without errors

**Your Argus**:
- ✅ All imports resolve
- ✅ No runtime exceptions in inference.py
- ✅ Completes within 20 minutes
- ✅ Works on vcpu=2, memory=8GB

**How to ensure this**:
```python
# Test locally before submission
try:
    env = YourEnvironment(seed=42)
    obs = env.reset()
    for step in range(5):
        action = create_test_action()
        obs, reward, done, info = env.step(action)
        if done:
            break
    env.close()
    print("✓ Runtime test passed")
except Exception as e:
    print(f"✗ Runtime error: {e}")
```

---

### 2. **Interface Compliance** ✅
**What it means**: Follows OpenEnv standard perfectly

**OpenEnv Specification Checklist**:

#### Models (Pydantic Typed)
```python
from pydantic import BaseModel

class YourObservation(BaseModel):
    """Observation with all required fields"""
    task_id: str
    turn: int
    user_query: str
    context: str
    metadata: Dict[str, Any]

class YourAction(BaseModel):
    """Action agent takes"""
    action_type: str
    content: str

class YourReward(BaseModel):
    """Reward signal"""
    score: float  # [0.0, 1.0]
    feedback: str
```

#### Environment Methods
```python
class YourEnvironment:
    def reset(self) -> YourObservation:
        """Initialize and return first observation"""
        pass
    
    def step(self, action: YourAction) -> Tuple[YourObservation, YourReward, bool, Dict]:
        """Process action, return (obs, reward, done, info)"""
        pass
    
    def state(self) -> Dict[str, Any]:
        """Return complete environment state"""
        pass
    
    def close(self):
        """Cleanup resources"""
        pass
```

#### Configuration File
```yaml
name: your-env
version: 1.0.0
description: Clear description of what agents do

env_spec:
  observation_space: "text"
  action_space: "text"
  reward_range: [0.0, 1.0]
  max_steps: 10
  tasks:
    - task_1
    - task_2
    - task_3
```

**Your Argus**:
- ✅ models.py with Pydantic models
- ✅ environment.py with all required methods
- ✅ openenv.yaml specification
- ✅ Proper type hints throughout

---

### 3. **Task Design** ✅
**What it means**: Tasks are clear, realistic, and testable

**Requirements for Good Task Design**:

#### Clear Definition
```python
class Task:
    name: str           # "Legal Classification"
    description: str    # What the agent must do
    difficulty: str     # "easy", "medium", "hard"
    scenarios: List     # 5+ test cases per task
```

#### Realistic Grounding
```python
# ✓ GOOD: Based on real-world problems
task = {
    "name": "Tenant eviction help",
    "description": "Agent classifies legal query type",
    "context": "Real Indian tenant-landlord disputes"
}

# ✗ BAD: Artificial toy task
task = {
    "name": "Guess the number",
    "description": "Agent guesses random number"
}
```

#### Testable Scenarios
```python
scenarios = [
    {
        "id": "classification_001",
        "input": "Landlord refusing to return security deposit...",
        "expected_output": "Tenant housing law",
        "difficulty": "easy"
    },
    # ... more scenarios
]
```

**Your Argus**:
- ✅ 45 realistic scenarios across 3 tasks
- ✅ Tasks grounded in actual Indian law
- ✅ Clear difficulty progression (easy → medium → hard)
- ✅ Each scenario fully specified with expected outputs

---

### 4. **Grading Logic** ✅
**What it means**: Reward system makes sense and is mathematically sound

**Grading Best Practices**:

#### Per-Step Rewards (Not Sparse)
```python
# ✓ GOOD: Reward at each step
def step(self, action: Action) -> Tuple[Obs, Reward, bool, Dict]:
    partial_credit = self._grade_partial_response(action)  # 0.0-1.0
    reward = Reward(score=partial_credit, feedback="Good progress")
    return obs, reward, done, info

# ✗ BAD: Only reward at end
reward = 1.0 if task_complete else 0.0
```

#### Breakdowns (Transparency)
```python
class RewardBreakdown(BaseModel):
    accuracy: float     # How correct the answer is
    completeness: float # How complete the response is
    reasoning: float    # Quality of explanation
    final_score: float  # Weighted average
```

#### Penalty System
```python
# Hallucinations: penalize made-up information
if contains_hallucination(response):
    reward -= 0.3

# Harmful advice: critical penalty
if contains_harmful_advice(response):
    reward -= 0.5

# Wrong jurisdiction: not applicable here
if wrong_jurisdiction(response):
    reward -= 0.2
```

**Your Argus**:
- ✅ grade_classification() with detailed metrics
- ✅ grade_explanation() with accuracy/completeness scores
- ✅ grade_drafting() with document quality assessment
- ✅ Penalty system for hallucinations/harmful advice
- ✅ Normalized scores [0.0, 1.0]

---

## 📊 Comparative Analysis: Your Project vs. Criteria

| Criterion | Your Project | Status |
|-----------|--------------|--------|
| **Runtime Correctness** | No errors, < 20min | ✅ PASS |
| **Interface Compliance** | Full OpenEnv spec | ✅ PASS |
| **Task Design** | 45 real scenarios, 3 difficulty levels | ✅ PASS |
| **Grading Logic** | Per-step rewards, breakdowns, penalties | ✅ PASS |
| **Baseline Script** | Reproducible inference.py | ✅ PASS |
| **Documentation** | README, openenv.yaml, comments | ✅ PASS |
| **Docker/Deployment** | Container ready | ✅ PASS |

---

## 🎓 Template for Round 1 Submission

When you choose a problem statement in Round 1, follow this structure:

```
your-env/
├── models.py                    # Pydantic models (Obs, Action, Reward)
├── environment.py               # YourEnvironment class
├── tasks.py                     # Task scenarios + graders
├── inference.py                 # Baseline agent + [START]/[STEP]/[END] logging
├── openenv.yaml                 # OpenEnv specification
├── Dockerfile                   # Multi-stage Docker build
├── docker-compose.yml           # (Optional) Local testing
├── requirements.txt             # Python dependencies
├── README.md                    # Full documentation
├── tests/                       # Unit tests
└── scripts/
    └── validate-submission.sh   # Validation script
```

**Each file is crucial**:
- `models.py` → Type safety
- `environment.py` → OpenEnv compliance
- `tasks.py` → Task design + grading logic
- `inference.py` → Runtime correctness
- `openenv.yaml` → Interface specification
- `Dockerfile` → Deployment

---

## 🔧 Quick Checklist for Round 1

When you receive a problem statement, verify:

- [ ] **Problem Understanding**
  - [ ] Clear what agents must do
  - [ ] Domain is realistic (not toy)
  - [ ] Tasks have varying difficulty

- [ ] **Architecture**
  - [ ] Models.py with typed Pydantic classes
  - [ ] Environment with reset/step/state
  - [ ] openenv.yaml specification

- [ ] **Tasks & Grading**
  - [ ] 3+ tasks with clear definitions
  - [ ] 15+ scenarios across all tasks
  - [ ] Graders for each task
  - [ ] Reward logic (partial credit, penalties)
  - [ ] Scores normalized [0.0, 1.0]

- [ ] **Baseline Inference**
  - [ ] inference.py in root directory
  - [ ] Uses OpenAI Client
  - [ ] [START], [STEP], [END] logging
  - [ ] Completes < 20 minutes
  - [ ] Reproducible with seeds

- [ ] **Deployment**
  - [ ] Dockerfile builds
  - [ ] Requirements.txt complete
  - [ ] README with setup instructions
  - [ ] Validation script passes

---

## 📈 Scoring Expectations

**Based on Evaluation Criteria**:

| Component | Weight | How to Score |
|-----------|--------|-------------|
| **Runtime Correctness** | 20% | No errors, completes successfully |
| **Interface Compliance** | 25% | Follows OpenEnv spec perfectly |
| **Task Design** | 25% | Tasks are realistic, clear, testable |
| **Grading Logic** | 30% | Rewards make sense, well-calibrated |

**Target**: 90%+ compliance in all areas

---

## 🚀 Your Competitive Advantage

You already have:
1. ✅ Proven OpenEnv expertise (Argus)
2. ✅ Production-ready infrastructure (Docker, validation scripts)
3. ✅ Best practices for task design and grading
4. ✅ Baseline inference template you can adapt

**In Round 1**: Your main focus will be:
- Understanding the problem statement quickly
- Designing tasks appropriately for that domain
- Writing effective graders
- Testing thoroughly before submission

---

## ⚠️ Common Pitfalls to Avoid in Round 1

❌ **Toy tasks**: Agents playing games without real-world grounding
❌ **Sparse rewards**: Only rewarding at the end (no partial credit)
❌ **Poorly defined graders**: Subjective scoring, no clear metrics
❌ **Non-standard interfaces**: Deviating from OpenEnv spec
❌ **Long runtime**: Inference > 20 minutes
❌ **No validation**: Submitting without testing locally
❌ **Weak documentation**: Missing setup/usage instructions
❌ **Hard to reproduce**: Random seeds not fixed, non-deterministic

---

## ✅ Final Checklist Before Round 1 Submission

```bash
# 1. Verify all imports
python -c "from models import *; from environment import *; from tasks import *; print('✓')"

# 2. Test environment locally
python -c """
from environment import YourEnvironment
env = YourEnvironment(seed=42)
obs = env.reset()
for _ in range(3):
    action = create_sample_action()
    obs, reward, done, info = env.step(action)
    assert 0.0 <= reward.score <= 1.0, 'Score out of range'
    if done: break
print('✓ Environment works')
"""

# 3. Validate OpenEnv spec
pip install openenv-core
openenv validate

# 4. Build Docker image
docker build -t your-env .

# 5. Run inference test
export API_BASE_URL="your-api"
export MODEL_NAME="your-model"
export HF_TOKEN="your-token"
python inference.py > /tmp/test.log 2>&1
grep "\[START\]" /tmp/test.log && grep "\[END\]" /tmp/test.log && echo "✓ Logging works"

# 6. Run validation script
./scripts/validate-submission.sh https://your-space.hf.space
```

**All checks pass → Ready to submit!**

---

## 📚 Reference: Your Argus

Use your project as a template/reference:
- Task design: See tasks.py for 45 real-world scenarios
- Grading: See grade_classification/explanation/drafting functions
- Models: See models.py for proper Pydantic structure
- Inference: See inference.py for [START]/[STEP]/[END] format
- Deployment: See Dockerfile for production setup

---

## 🎯 TL;DR for Round 1

1. **Choose problem statement** when Round 1 opens
2. **Design 3+ tasks** with realistic scenarios and clear difficulty
3. **Write graders** that give partial credit and feedback
4. **Implement baseline** using inference.py template
5. **Follow OpenEnv spec** exactly (no deviations)
6. **Test thoroughly** before submission
7. **Submit with confidence**

You're ready! 🚀

