# Hugging Face API Setup Guide

## 🔑 Getting Your Hugging Face API Key

### Step 1: Create a Hugging Face Account
1. Go to https://huggingface.co/
2. Click **"Sign Up"** in the top right
3. Complete the registration process

### Step 2: Access API Settings
1. Click your **profile icon** (top right)
2. Select **"Settings"**
3. Click **"Access Tokens"** in the left sidebar

### Step 3: Create API Token
1. Click **"New token"** button
2. **Token name**: `argus` (or any name)
3. **Select type**: Choose **"Fine-grained"** or **"User access token"**
4. **Permissions needed**:
   - ✅ repo (read access to models)
   - ✅ inference-api (to use serverless inference)
5. Click **"Create token"**
6. **Copy the token immediately** (it won't be shown again)

---

## 🔧 Setting Up Environment Variables

### Option 1: Using .env File (Recommended for local development)

1. **Copy the template**:
   ```bash
   cp .env.example .env
   ```

2. **Edit .env file**:
   ```bash
   HF_TOKEN=hf_your_actual_token_here
   API_BASE_URL=https://router.huggingface.co/v1
   MODEL_NAME=Qwen/Qwen2.5-72B-Instruct
   ```

3. **Verify it's loaded**:
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print(f'HF_TOKEN set: {\"HF_TOKEN\" in os.environ}')"
   ```

### Option 2: Export as Environment Variable (Shell)

**On Linux/Mac**:
```bash
export HF_TOKEN="hf_your_actual_token_here"
export API_BASE_URL="https://router.huggingface.co/v1"
export MODEL_NAME="Qwen/Qwen2.5-72B-Instruct"
```

**On Windows PowerShell**:
```powershell
$env:HF_TOKEN="hf_your_actual_token_here"
$env:API_BASE_URL="https://router.huggingface.co/v1"
$env:MODEL_NAME="Qwen/Qwen2.5-72B-Instruct"
```

**On Windows CMD**:
```cmd
set HF_TOKEN=hf_your_actual_token_here
set API_BASE_URL=https://router.huggingface.co/v1
set MODEL_NAME=Qwen/Qwen2.5-72B-Instruct
```

### Option 3: Docker Environment (HF Spaces)

When deploying to HF Spaces, add secrets in Space settings:
1. Go to your HF Space
2. Click **"Settings"** tab
3. Scroll to **"Repository secrets"**
4. Add:
   - **Name**: `HF_TOKEN`, **Value**: your token
   - **Name**: `API_BASE_URL`, **Value**: `https://router.huggingface.co/v1`
   - **Name**: `MODEL_NAME`, **Value**: `Qwen/Qwen2.5-72B-Instruct`

---

## 📋 Available Models through Hugging Face

### Free/Inference API Models
```
# Recommended for this project
Qwen/Qwen2.5-72B-Instruct      # Excellent reasoning
meta-llama/Llama-2-70b-chat    # Strong general purpose
mistralai/Mistral-7B-Instruct  # Fast, efficient
```

### Using Local Models Instead
If you prefer local inference (no API key needed):
```bash
# Installation
pip install ollama

# Start local server
ollama serve

# In a new terminal
ollama pull mistral

# Set environment
export OLLAMA_BASE_URL="http://localhost:11434"
export MODEL_NAME="mistral"
```

---

## ✅ Verification Steps

### 1. Check Token is Loaded
```bash
python -c "
import os
from dotenv import load_dotenv

load_dotenv()
token = os.getenv('HF_TOKEN')
if token and token.startswith('hf_'):
    print('✓ HF_TOKEN correctly loaded')
    print(f'  Token starts with: hf_...{token[-4:]}')
else:
    print('✗ HF_TOKEN not set or invalid')
"
```

### 2. Test API Connection
```bash
python -c "
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

try:
    client = OpenAI(
        api_key=os.getenv('HF_TOKEN'),
        base_url=os.getenv('API_BASE_URL', 'https://router.huggingface.co/v1')
    )
    # Test connection
    print('✓ OpenAI client initialized successfully')
except Exception as e:
    print(f'✗ Error: {e}')
"
```

### 3. Run Inference Script
```bash
python inference.py
```

Expected output:
```
[START] task=legal-help env=argus model=Qwen/Qwen2.5-72B-Instruct
[STEP] step=1 action='...' reward=0.50 done=false error=null
[END] success=true steps=1 score=0.50 rewards=0.50
```

---

## 🛡️ Security Best Practices

### ⚠️ NEVER commit your API key to git
```bash
# .gitignore should already include:
.env
.env.local
*.log
```

### Verify .gitignore is correct
```bash
grep -E "^\.env$|^HF_TOKEN" .gitignore
```

### If accidentally committed:
1. **Immediately regenerate** token at https://huggingface.co/settings/tokens
2. Delete old token with the red trash icon
3. Use `git filter-branch` or `git filter-repo` to remove from history

---

## 🔄 Configuration Precedence

The inference script checks for environment variables in this order:

1. **System environment variable** (highest priority)
   ```powershell
   $env:HF_TOKEN = "hf_..."
   ```

2. **.env file** (if using load_dotenv)
   ```
   HF_TOKEN=hf_...
   ```

3. **Default value** (if no API_BASE_URL set)
   ```python
   API_BASE_URL = os.getenv("API_BASE_URL", "https://router.huggingface.co/v1")
   ```

---

## 🚀 Quick Start

```bash
# 1. Copy template
cp .env.example .env

# 2. Add your HF token to .env
nano .env
# or
code .env  # VS Code
# or
notepad .env  # Windows

# 3. Save and verify
python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ Setup complete' if os.getenv('HF_TOKEN') else '✗ Missing HF_TOKEN')"

# 4. Run inference
python inference.py
```

---

## 🐳 Docker Setup

If using Docker, environment variables are set in:

**Dockerfile**:
```dockerfile
ENV PATH=/root/.local/bin:$PATH
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1
```

**docker-compose.yml**:
```yaml
environment:
  - HF_TOKEN=${HF_TOKEN}
  - API_BASE_URL=${API_BASE_URL:-https://router.huggingface.co/v1}
  - MODEL_NAME=${MODEL_NAME:-Qwen/Qwen2.5-72B-Instruct}
```

**Run with variables**:
```bash
docker run -e HF_TOKEN="hf_..." -e API_BASE_URL="..." argus
```

---

## 📞 Troubleshooting

### Error: "HF_TOKEN environment variable not set"
```bash
# Solution 1: Set environment variable
export HF_TOKEN="hf_your_token"

# Solution 2: Create .env file
cp .env.example .env
# Then edit .env and add your token

# Solution 3: Check load_dotenv is called
# File: inference.py should have:
# from dotenv import load_dotenv
# load_dotenv()
```

### Error: "403 Unauthorized" or "Invalid API key"
```bash
# 1. Verify token format
# ✓ Correct: hf_abcdef123456...
# ✗ Wrong: sk-...  (that's OpenAI)
# ✗ Wrong: ghp_...  (that's GitHub)

# 2. Verify token hasn't expired
# Visit: https://huggingface.co/settings/tokens

# 3. Verify token has correct permissions
# Should have: repo, inference-api
```

### Error: "Model not found"
```bash
# 1. Verify model exists and is public
# https://huggingface.co/Qwen/Qwen2.5-72B-Instruct

# 2. Try alternative model
export MODEL_NAME="meta-llama/Llama-2-70b-chat"

# 3. Use local Ollama instead
# - Install: ollama pull mistral
# - Set: OLLAMA_BASE_URL=http://localhost:11434
```

### Error: "Request timeout"
```bash
# 1. Increase timeout
# Currently: 60 seconds in inference.py

# 2. Try different model (faster)
export MODEL_NAME="mistralai/Mistral-7B-Instruct"

# 3. Reduce input size
# Edit inference.py MAX_TOKENS or scenario length
```

---

## 📚 Additional Resources

- **HF API Docs**: https://huggingface.co/docs/huggingface_hub/package-reference/inference-client
- **HF Spaces**: https://huggingface.co/spaces
- **Qwen Model**: https://huggingface.co/Qwen/Qwen2.5-72B-Instruct
- **OpenAI Python Client**: https://github.com/openai/openai-python

---

## ✅ Prerequisites Checklist

Before running inference:

- [ ] Hugging Face account created
- [ ] API token generated
- [ ] Token copied (you have it)
- [ ] .env file created and populated
- [ ] HF_TOKEN verified with `python -c`
- [ ] API_BASE_URL set correctly
- [ ] MODEL_NAME selected
- [ ] All dependencies installed: `pip install -r requirements.txt`

**Ready to run**: `python inference.py` 🚀

