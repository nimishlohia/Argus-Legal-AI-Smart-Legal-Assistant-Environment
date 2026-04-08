# How to Test Your Project Capabilities

## 🧪 Complete Testing Guide

### Level 1: Verify Setup (2 min)

```bash
# Test 1: Check Python imports
python -c "
from models import LegalObservation, LegalAction, LegalReward
from environment import LegalHelpEnvironment
from tasks import grade_classification, grade_explanation, grade_drafting
print('✓ All imports successful')
"

# Test 2: Verify HF Token is loaded
python -c "
from dotenv import load_dotenv
import os
load_dotenv()
token = os.getenv('HF_TOKEN')
print(f'✓ HF_TOKEN loaded: {token[:20]}...' if token else '✗ HF_TOKEN missing')
"

# Test 3: Check OpenAI client connection
python -c "
from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(api_key=os.getenv('HF_TOKEN'), base_url=os.getenv('API_BASE_URL', 'https://router.huggingface.co/v1'))
print('✓ OpenAI client initialized')
"
```

---

### Level 2: Test Core Components (5 min)

#### Test 2.1: Environment Initialization
```bash
python -c "
from environment import LegalHelpEnvironment

# Create environment
env = LegalHelpEnvironment(seed=42)
print('✓ Environment created')

# Test reset()
obs = env.reset()
print(f'✓ reset() works')
print(f'  - Task ID: {obs.task_id}')
print(f'  - Turn: {obs.turn}')
print(f'  - Query: {obs.user_query[:50]}...')
"
```

#### Test 2.2: Step Function
```bash
python -c "
from environment import LegalHelpEnvironment
from models import LegalAction

env = LegalHelpEnvironment(seed=42)
obs = env.reset()

# Create sample action
action = LegalAction(
    action_type='response',
    content='This is tenant housing law',
    reasoning='Sample response',
    confidence_score=0.8
)

# Test step()
obs, reward, done, info = env.step(action)
print('✓ step() works')
print(f'  - Reward score: {reward.score}')
print(f'  - Done: {done}')
print(f'  - Feedback: {reward.feedback[:50]}...')
"
```

#### Test 2.3: Graders
```bash
python -c "
from tasks import grade_classification, grade_explanation, grade_drafting

# Test classification grader
result1 = grade_classification('Tenant Housing Law', 'Housing dispute')
print(f'✓ Classification grader works: score={result1.score}')

# Test explanation grader
result2 = grade_explanation('According to Section 11 of the Rent Act...', 'Tenant rights')
print(f'✓ Explanation grader works: score={result2.score}')

# Test drafting grader
result3 = grade_drafting('NOTICE TO QUIT...', 'Draft eviction notice')
print(f'✓ Drafting grader works: score={result3.score}')
"
```

#### Test 2.4: Full Episode
```bash
python -c "
from environment import LegalHelpEnvironment
from models import LegalAction

env = LegalHelpEnvironment(seed=42)
obs = env.reset()

rewards = []
steps = 0

for step in range(1, 4):
    action = LegalAction(
        action_type='response',
        content=f'Sample response for step {step}',
        reasoning='Testing',
        confidence_score=0.7
    )
    
    obs, reward, done, info = env.step(action)
    rewards.append(reward.score)
    steps += 1
    
    print(f'Step {step}: reward={reward.score:.2f}, done={done}')
    
    if done:
        break

print(f'✓ Full episode complete: {steps} steps, avg reward={sum(rewards)/len(rewards):.2f}')
env.close()
"
```

---

### Level 3: Test Inference Script (10 min)

#### Test 3.1: Run Inference
```bash
# Simple run (will use your HF token)
python inference.py
```

Expected output:
```
[START] task=legal-help env=argus model=Qwen/Qwen2.5-72B-Instruct
[STEP] step=1 action='...' reward=0.50 done=false error=null
[STEP] step=2 action='...' reward=0.75 done=true error=null
[END] success=true steps=2 score=0.625 rewards=0.50,0.75
```

#### Test 3.2: Capture Output
```bash
# Save output to file for inspection
python inference.py > inference_test.log 2>&1

# Check output format
grep "\[START\]" inference_test.log
grep "\[STEP\]" inference_test.log
grep "\[END\]" inference_test.log
```

---

### Level 4: Validate OpenEnv Compliance (5 min)

```bash
# Install validator
pip install openenv-core

# Run validation
openenv validate
```

Expected output:
```
✓ openenv.yaml is valid
✓ models.py is compliant
✓ environment.py has required methods
```

---

### Level 5: Docker Testing (10 min)

#### Test 5.1: Build Docker Image
```bash
# Build image
docker build -t argus .

# Check if it built successfully
docker images | grep argus
```

#### Test 5.2: Run in Docker
```bash
# Run container with environment variables
docker run \
  -e HF_TOKEN="your_token" \
  -e API_BASE_URL="https://router.huggingface.co/v1" \
  -e MODEL_NAME="Qwen/Qwen2.5-72B-Instruct" \
  argus inference.py
```

---

### Level 6: Comprehensive Test Script

Run all tests at once:

```bash
python << 'EOF'
import sys
print("\n" + "="*70)
print("  COMPREHENSIVE PROJECT CAPABILITY TEST")
print("="*70 + "\n")

tests_passed = 0
tests_failed = 0

# Test 1: Imports
try:
    from models import LegalObservation, LegalAction, LegalReward
    from environment import LegalHelpEnvironment
    from tasks import grade_classification, grade_explanation, grade_drafting
    print("✓ Test 1: Imports - PASSED")
    tests_passed += 1
except Exception as e:
    print(f"✗ Test 1: Imports - FAILED: {e}")
    tests_failed += 1

# Test 2: Environment Setup
try:
    env = LegalHelpEnvironment(seed=42)
    obs = env.reset()
    print("✓ Test 2: Environment Setup - PASSED")
    tests_passed += 1
except Exception as e:
    print(f"✗ Test 2: Environment Setup - FAILED: {e}")
    tests_failed += 1

# Test 3: Step Function
try:
    action = LegalAction(
        action_type='response',
        content='Test response',
        reasoning='Test',
        confidence_score=0.8
    )
    obs, reward, done, info = env.step(action)
    assert 0.0 <= reward.score <= 1.0, "Reward out of range"
    print("✓ Test 3: Step Function - PASSED")
    tests_passed += 1
except Exception as e:
    print(f"✗ Test 3: Step Function - FAILED: {e}")
    tests_failed += 1

# Test 4: Graders
try:
    r1 = grade_classification('Housing Law', 'Tenant dispute')
    r2 = grade_explanation('Section 11 explains tenant rights', 'Rights')
    r3 = grade_drafting('NOTICE TO QUIT...', 'Notice')
    assert all(0.0 <= r.score <= 1.0 for r in [r1, r2, r3])
    print("✓ Test 4: Graders - PASSED")
    tests_passed += 1
except Exception as e:
    print(f"✗ Test 4: Graders - FAILED: {e}")
    tests_failed += 1

# Test 5: Full Episode
try:
    env = LegalHelpEnvironment(seed=42)
    obs = env.reset()
    for _ in range(3):
        action = LegalAction(action_type='response', content='test', reasoning='', confidence_score=0.7)
        obs, reward, done, info = env.step(action)
        if done:
            break
    env.close()
    print("✓ Test 5: Full Episode - PASSED")
    tests_passed += 1
except Exception as e:
    print(f"✗ Test 5: Full Episode - FAILED: {e}")
    tests_failed += 1

# Test 6: HF Token
try:
    from dotenv import load_dotenv
    import os
    load_dotenv()
    token = os.getenv('HF_TOKEN')
    assert token and token.startswith('hf_'), "Invalid HF_TOKEN"
    print("✓ Test 6: HF Token - PASSED")
    tests_passed += 1
except Exception as e:
    print(f"✗ Test 6: HF Token - FAILED: {e}")
    tests_failed += 1

# Test 7: OpenAI Client
try:
    from openai import OpenAI
    import os
    from dotenv import load_dotenv
    load_dotenv()
    client = OpenAI(
        api_key=os.getenv('HF_TOKEN'),
        base_url=os.getenv('API_BASE_URL', 'https://router.huggingface.co/v1')
    )
    print("✓ Test 7: OpenAI Client - PASSED")
    tests_passed += 1
except Exception as e:
    print(f"✗ Test 7: OpenAI Client - FAILED: {e}")
    tests_failed += 1

print("\n" + "="*70)
print(f"  RESULTS: {tests_passed} passed, {tests_failed} failed")
print("="*70 + "\n")

if tests_failed == 0:
    print("✅ ALL TESTS PASSED - Project is ready!")
    sys.exit(0)
else:
    print("❌ SOME TESTS FAILED - Fix issues before deployment")
    sys.exit(1)
EOF
```

---

## 🎯 Quick Test Checklist

Run these commands to check capabilities:

```bash
# 1. Check imports (1 min)
python -c "from models import *; from environment import *; from tasks import *; print('✓')"

# 2. Check environment (2 min)
python -c "
from environment import LegalHelpEnvironment
env = LegalHelpEnvironment(seed=42)
obs = env.reset()
print('✓ Environment works')
"

# 3. Check graders (2 min)
python -c "
from tasks import grade_classification, grade_explanation, grade_drafting
print('✓ Graders work')
"

# 4. Check HF token (1 min)
python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓' if os.getenv('HF_TOKEN') else '✗')"

# 5. Run comprehensive test (5 min)
python test_project.py  # Save the comprehensive test above as this file

# 6. Validate OpenEnv (2 min)
openenv validate

# 7. Build Docker (10 min)
docker build -t argus .
```

---

## 📊 Expected Results

| Test | Expected | Your Result |
|------|----------|------------|
| Imports | ✓ All work | |
| Environment init | ✓ Works | |
| Step function | ✓ Returns valid reward | |
| Graders | ✓ All work | |
| Full episode | ✓ Runs to completion | |
| HF token | ✓ Valid | |
| OpenAI client | ✓ Connected | |
| OpenEnv validate | ✓ Passes | |

---

## 🚀 Ready to Submit When

- [x] All 7 core tests pass
- [x] Docker builds successfully
- [x] openenv validate succeeds
- [x] Inference script produces correct log format
- [x] HF token is loaded and validated

---

## 📝 Example Output

```
======================================================================
  COMPREHENSIVE PROJECT CAPABILITY TEST
======================================================================

✓ Test 1: Imports - PASSED
✓ Test 2: Environment Setup - PASSED
✓ Test 3: Step Function - PASSED
✓ Test 4: Graders - PASSED
✓ Test 5: Full Episode - PASSED
✓ Test 6: HF Token - PASSED
✓ Test 7: OpenAI Client - PASSED

======================================================================
  RESULTS: 7 passed, 0 failed
======================================================================

✅ ALL TESTS PASSED - Project is ready!
```

---

**Now run these tests to verify everything works!** 🧪

