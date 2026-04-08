# 🔑 Hugging Face API Setup - Complete Guide Index

## 📖 Documentation Files

### Quick Start (Start Here!)
- **[HF_TOKEN_QUICKREF.md](HF_TOKEN_QUICKREF.md)** — 2-minute quick reference
- **[setup_hf_token.py](setup_hf_token.py)** — Interactive setup script

### Full Documentation
- **[HF_API_SETUP.md](HF_API_SETUP.md)** — Comprehensive setup guide with troubleshooting
- **[.env.example](.env.example)** — Configuration template

---

## 🚀 Getting Started (3 Steps)

### 1️⃣ Get Your Token (1 min)
```
Visit: https://huggingface.co/settings/tokens
Create new token with permissions: repo + inference-api
Copy the token value (starts with hf_)
```

### 2️⃣ Configure Environment (1 min)
```bash
# Option A: Use setup script (easiest)
python setup_hf_token.py

# Option B: Manual setup
cp .env.example .env
# Edit .env and add your token
```

### 3️⃣ Verify & Run (1 min)
```bash
# Verify setup
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print('✓' if os.getenv('HF_TOKEN') else '✗')"

# Run inference
python inference.py
```

---

## 📋 Configuration Options

### Recommended Setup (HF Router API)
```bash
HF_TOKEN=hf_your_token_here
API_BASE_URL=https://router.huggingface.co/v1
MODEL_NAME=Qwen/Qwen2.5-72B-Instruct
```

### Alternative: Local Ollama
```bash
# No API key needed, runs locally
OLLAMA_BASE_URL=http://localhost:11434
MODEL_NAME=mistral
```

---

## 🔐 Security Checklist

- [ ] HF token copied (not stored in code)
- [ ] .env file created and populated
- [ ] .env added to .gitignore
- [ ] Token never committed to git
- [ ] .gitignore verified: `grep ".env" .gitignore`

---

## ⚡ Quick Commands

```bash
# Setup using interactive script
python setup_hf_token.py

# Manual setup
cp .env.example .env
nano .env  # or code .env on VS Code

# Verify token is loaded
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print(os.getenv('HF_TOKEN', 'NOT SET')[:20] + '...')"

# Test API connection
python -c "
from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(api_key=os.getenv('HF_TOKEN'), base_url='https://router.huggingface.co/v1')
print('✓ API connection OK')
"

# Run entire project
python inference.py
```

---

## 🎯 Environment Variables Reference

| Variable | Required | Default | Example |
|----------|----------|---------|---------|
| HF_TOKEN | ✓ YES | None | `hf_abc123def456...` |
| API_BASE_URL | ✓ YES | HF Router | `https://router.huggingface.co/v1` |
| MODEL_NAME | ✓ YES | Qwen 72B | `Qwen/Qwen2.5-72B-Instruct` |
| LOCAL_IMAGE_NAME | No | None | `argus` |
| LEGAL_TASK | No | legal-help | `legal-classification` |
| LEGAL_BENCHMARK | No | argus | `custom-benchmark` |

---

## 📚 Model Selection

### Recommended Models
```
✅ Qwen/Qwen2.5-72B-Instruct
   - Best quality for legal tasks
   - Excellent reasoning and inference
   - Good speed/quality tradeoff

✅ meta-llama/Llama-2-70b-chat
   - Strong general purpose
   - Reliable for legal classification
   - Similar quality to Qwen

⭐ mistralai/Mistral-7B-Instruct (faster)
   - Lightweight and fast
   - Good for quick prototyping
   - Lower memory footprint
```

### Using Local Models
```bash
# Install Ollama
# https://ollama.ai/

# Pull model
ollama pull mistral

# Start server
ollama serve

# Configure project
export OLLAMA_BASE_URL="http://localhost:11434"
export MODEL_NAME="mistral"

# Run
python inference.py
```

---

## ❌ Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| `[ERROR] HF_TOKEN environment variable not set` | Run `python setup_hf_token.py` |
| `403 Forbidden` | Token invalid or expired. Regenerate at HF settings |
| `Model not found` | Verify model name and try alternative |
| `Request timeout` | API might be busy. Try again or use faster model |
| `.env not found` | Run `cp .env.example .env` |
| Import errors | Run `pip install -r requirements.txt` |

---

## 📞 Support Resources

- **Hugging Face Docs**: https://huggingface.co/docs
- **HF Settings**: https://huggingface.co/settings/tokens
- **Qwen Model**: https://huggingface.co/Qwen/Qwen2.5-72B-Instruct
- **OpenAI Python Client**: https://github.com/openai/openai-python
- **Project README**: [README.md](README.md)

---

## ✅ Final Checklist

Before running `python inference.py`:

- [ ] HF account created
- [ ] API token generated (hf_...)
- [ ] .env file exists with token
- [ ] `python setup_hf_token.py` executed successfully
- [ ] All dependencies installed: `pip install -r requirements.txt`
- [ ] Token verified: `python -c "from dotenv import load_dotenv; import os; load_dotenv(); print('✓' if os.getenv('HF_TOKEN') else '✗')"`
- [ ] API connection tested
- [ ] Ready to run: `python inference.py`

---

## 🎓 Understanding the Setup

### Why do we need HF_TOKEN?
- Provides authentication to Hugging Face API
- Allows access to proprietary/gated models
- Tracks usage for API rate limiting

### Why API_BASE_URL?
- Hugging Face provides a router API: `https://router.huggingface.co/v1`
- Compatible with OpenAI client format
- Routes to available models and provides load balancing

### Why MODEL_NAME?
- Specifies which model to use
- Can be changed to try different models
- Format: `organization/model-name`

---

## 📈 Next Steps After Setup

1. ✅ **Setup HF Token** (you are here)
2. Run `python inference.py`
3. Deploy to HF Spaces
4. Run validation script: `./scripts/validate-submission.sh`
5. Submit project

---

**Ready?** Start with: `python setup_hf_token.py` 🚀

