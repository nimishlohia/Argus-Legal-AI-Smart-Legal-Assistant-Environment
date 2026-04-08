# 🔑 Hugging Face API Quick Reference

## 🚀 Quick Setup (2 minutes)

### Step 1: Get Your Token
```
1. Visit: https://huggingface.co/settings/tokens
2. Click: "New token"
3. Name it: "argus"
4. Choose: "Fine-grained" or "User access token"
5. Permissions: ✓ repo  ✓ inference-api
6. Click: "Create token"
7. Copy: hf_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

### Step 2: Set Up Environment
```bash
# Easiest way - use the setup script
python setup_hf_token.py

# Or manually:
cp .env.example .env
# Edit .env and add: HF_TOKEN=hf_your_token_here
```

### Step 3: Verify Setup
```bash
python -c "
from dotenv import load_dotenv
import os
load_dotenv()
token = os.getenv('HF_TOKEN')
print('✓ Ready!' if token and token.startswith('hf_') else '✗ Check your token')
"
```

### Step 4: Run
```bash
python inference.py
```

---

## 🔧 Environment Variables

| Variable | Value | Example |
|----------|-------|---------|
| **HF_TOKEN** | Your Hugging Face API key | `hf_abcdef123456...` |
| **API_BASE_URL** | HF inference endpoint | `https://router.huggingface.co/v1` |
| **MODEL_NAME** | LLM to use | `Qwen/Qwen2.5-72B-Instruct` |

---

## 📋 Setup Methods

### ✅ Best: Setup Script (Recommended)
```bash
python setup_hf_token.py
# Interactive, easy to use
```

### ✅ Good: .env File
```bash
cp .env.example .env
# Edit .env and add your token
# Then: python inference.py
```

### ✅ OK: Export Variables
```bash
# Linux/Mac
export HF_TOKEN="hf_your_token"
export API_BASE_URL="https://router.huggingface.co/v1"
export MODEL_NAME="Qwen/Qwen2.5-72B-Instruct"
python inference.py

# Windows PowerShell
$env:HF_TOKEN = "hf_your_token"
$env:API_BASE_URL = "https://router.huggingface.co/v1"
$env:MODEL_NAME = "Qwen/Qwen2.5-72B-Instruct"
python inference.py
```

---

## 🎯 Available Models

| Model | Speed | Quality | Recommended |
|-------|-------|---------|-------------|
| Qwen/Qwen2.5-72B-Instruct | Moderate | Excellent | ✅ YES |
| meta-llama/Llama-2-70b-chat | Normal | Great | ✅ YES |
| mistralai/Mistral-7B-Instruct | Fast | Good | ⭐ For speed |

---

## ❌ Troubleshooting

| Problem | Solution |
|---------|----------|
| `HF_TOKEN not set` | Run: `python setup_hf_token.py` |
| `403 Unauthorized` | Check token at: https://huggingface.co/settings/tokens |
| `Model not found` | Try: `export MODEL_NAME="meta-llama/Llama-2-70b-chat"` |
| `Request timeout` | Use faster model or check API status |

---

## 📚 Files

- **HF_API_SETUP.md** — Complete setup guide
- **setup_hf_token.py** — Interactive setup script
- **.env.example** — Configuration template
- **.env** — Your actual secrets (never commit!)

---

## ⚠️ Security

- ❌ Never share your HF_TOKEN
- ❌ Never commit .env to git
- ✅ Use .gitignore (already configured)
- ✅ If leaked: Regenerate token immediately at https://huggingface.co/settings/tokens

---

## 📞 Support

- **Hugging Face Docs**: https://huggingface.co/docs
- **HF Community**: https://discuss.huggingface.co
- **Model Repo**: https://huggingface.co/Qwen/Qwen2.5-72B-Instruct

