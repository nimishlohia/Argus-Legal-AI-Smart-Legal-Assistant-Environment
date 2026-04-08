# Pre-Submission Checklist — OpenEnv Argus

## 🎯 CRITICAL REQUIREMENTS (All Must Pass)

### ✅ 1. HF Space Deployment
- [ ] HF Space created and configured
- [ ] Space repository connected to this project
- [ ] Space is set to "public" for testing

**Required**: Copy your HF Space URL from https://huggingface.co/spaces/

---

### ✅ 2. Automated Ping Test
**REQUIREMENT**: HF Space must respond with HTTP 200 to `/reset` endpoint

**Command to test locally**:
```bash
curl -X POST https://your-space.hf.space/reset \
  -H "Content-Type: application/json" \
  -d '{}'
```

**Expected Response**: HTTP 200 OK

---

### ✅ 3. OpenEnv Spec Compliance

**Files to verify**:
- [x] `models.py` — Pydantic models (LegalObservation, LegalAction, LegalReward)
- [x] `environment.py` — reset(), step(), state() methods
- [x] `openenv.yaml` — Complete specification
- [x] `tasks.py` — Graders for all 3 tasks

**Commands to verify**:
```bash
# Check openenv validation
pip install openenv-core
openenv validate

# Check Python imports
python -c "from models import LegalObservation, LegalAction, LegalReward; print('✓ Models OK')"
python -c "from environment import LegalHelpEnvironment; print('✓ Environment OK')"
```

---

### ✅ 4. Dockerfile Build

**File**: `Dockerfile` (multi-stage build)
**Status**: ✓ Fixed and ready

**Build test**:
```bash
docker build -t argus .
```

**Expected**: Build completes without errors

---

### ✅ 5. Baseline Inference Script

**File**: `inference.py` (root directory)
**Status**: ✓ Refactored with OpenAI Client

**Requirements checklist**:
- [x] Located at project root
- [x] Uses OpenAI Client (api_key, base_url)
- [x] Reads ENV vars: API_BASE_URL, MODEL_NAME, HF_TOKEN
- [x] Emits [START], [STEP], [END] logs
- [x] Returns normalized scores [0.0, 1.0]
- [x] Completes < 20min
- [x] Runs on vcpu=2, memory=8GB

**Test command**:
```bash
export API_BASE_URL="https://router.huggingface.co/v1"
export MODEL_NAME="Qwen/Qwen2.5-72B-Instruct"
export HF_TOKEN="your-hf-token"
python inference.py
```

**Expected output format**:
```
[START] task=legal-help env=argus model=Qwen/Qwen2.5-72B-Instruct
[STEP] step=1 action='...' reward=0.50 done=false error=null
[STEP] step=2 action='...' reward=0.75 done=true error=null
[END] success=true steps=2 score=0.625 rewards=0.50,0.75
```

---

### ✅ 6. Three Tasks with Graders

| Task | Difficulty | Scenarios | Grader Function | Status |
|------|-----------|-----------|-----------------|--------|
| Legal Classification | Easy | 20 | `grade_classification()` | ✓ |
| Rights Explanation | Medium | 15 | `grade_explanation()` | ✓ |
| Document Drafting | Hard | 10 | `grade_drafting()` | ✓ |

**Verification**:
```bash
python -c "
from tasks import grade_classification, grade_explanation, grade_drafting
print('✓ All graders importable')
"
```

---

## 📋 MANDATORY ADDITIONAL INSTRUCTIONS

### Environment Variables (Must be defined)
```bash
export API_BASE_URL="https://router.huggingface.co/v1"      # LLM API endpoint
export MODEL_NAME="Qwen/Qwen2.5-72B-Instruct"               # Model identifier
export HF_TOKEN="your-hf-api-key"                           # HF API key
export LOCAL_IMAGE_NAME="argus"                    # (Optional) Docker image name
```

### Inference Script Requirements
- ✓ Named `inference.py`
- ✓ Located in project root
- ✓ Uses OpenAI Client for all LLM calls
- ✓ Emits structured stdout logs: [START], [STEP], [END]

### Stdout Log Format (STRICT — any deviation = disqualification)
```
[START] task=<task> env=<env> model=<model>
[STEP] step=<n> action=<str> reward=<0.00> done=<true|false> error=<null|msg>
[END] success=<true|false> steps=<n> score=<0.000> rewards=<r1,r2,...>
```

**Rules**:
- One [START] line at episode begin
- One [STEP] line per step
- One [END] line after completion (always emitted)
- Fields must be in exact order
- reward/rewards formatted to 2 decimal places
- All on single line with no newlines
- Scores normalized to [0, 1]

---

## 🏗️ INFRASTRUCTURE REQUIREMENTS

### Performance Constraints
- [ ] **Runtime**: Inference script completes in < 20 minutes
- [ ] **vCPU**: Minimum 2 cores
- [ ] **Memory**: Minimum 8 GB RAM
- [ ] **Network**: Must support outbound HTTPS to LLM API

### Docker Image Requirements
- [ ] Multi-stage build (builder + runtime)
- [ ] Python 3.11 slim base image
- [ ] All dependencies in requirements.txt
- [ ] HEALTHCHECK configured
- [ ] ENTRYPOINT set to: `["python"]`
- [ ] CMD set to: `["inference.py"]`

---

## ✅ VALIDATION SCRIPT

**File**: `scripts/validate-submission.sh`
**Status**: ✓ Ready

**Run before submitting**:
```bash
chmod +x scripts/validate-submission.sh
./scripts/validate-submission.sh https://your-space.hf.space ./
```

**This validates**:
1. HF Space ping (HTTP 200 to /reset)
2. Docker build success
3. OpenEnv spec compliance

**All 3 checks must pass**.

---

## 📊 PRE-DEPLOYMENT VERIFICATION

Run these commands before submission:

```bash
# 1. Set environment variables
export API_BASE_URL="https://router.huggingface.co/v1"
export MODEL_NAME="Qwen/Qwen2.5-72B-Instruct"
export HF_TOKEN="your-hf-token"

# 2. Install dependencies
pip install -r requirements.txt

# 3. Check imports
python -c "from models import *; from environment import *; from tasks import *; print('✓ All imports OK')"

# 4. Validate OpenEnv spec
pip install openenv-core
openenv validate

# 5. Test Docker build
docker build -t argus .

# 6. Run inferencelocally (optional, if you have API key)
python inference.py

# 7. Run validation script (with your HF Space URL)
chmod +x scripts/validate-submission.sh
./scripts/validate-submission.sh https://your-space.hf.space
```

**If all pass → Ready to submit!**

---

## 🚀 SUBMISSION WORKFLOW

1. **Create HF Space**:
   - Go to https://huggingface.co/spaces
   - Create new Space (public, Docker runtime)
   - Get your Space URL

2. **Push code to HF Space**:
   ```bash
   git push origin main
   ```

3. **Wait for Space to deploy** (5-10 minutes)

4. **Run validation script**:
   ```bash
   ./scripts/validate-submission.sh https://your-space.hf.space
   ```

5. **Submit**:
   - Provide HF Space URL
   - Confirm all 3 validation checks passed

---

## ⚠️ DISQUALIFICATION TRIGGERS

❌ HF Space not reachable or returns non-200
❌ Dockerfile doesn't build
❌ Stdout logs deviate from [START], [STEP], [END] format
❌ Scores outside [0.0, 1.0] range
❌ Inference script errors without completion
❌ Runtime > 20 minutes
❌ Missing 3+ tasks or graders
❌ Does not use OpenAI Client
❌ Environment variables not properly configured

---

## 📝 FINAL CHECKLIST

- [ ] HF Space URL obtained
- [ ] `inference.py` uses OpenAI Client
- [ ] stdout logs follow [START], [STEP], [END] format exactly
- [ ] 45 scenarios across 3 tasks with graders
- [ ] Dockerfile builds successfully
- [ ] `openenv validate` passes
- [ ] Environment variables documented
- [ ] Validation script passes with HF Space URL
- [ ] Inference completes < 20 minutes
- [ ] All error checks pass

✅ **When all checked → READY FOR SUBMISSION**

