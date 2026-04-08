# 🐳 Docker Deployment Guide

## 📋 Prerequisites

Before deploying to Docker, ensure you have:
- ✓ Docker installed: https://www.docker.com/products/docker-desktop
- ✓ .env file with HF_TOKEN
- ✓ Dockerfile in project root
- ✓ All code committed to git

---

## 🚀 Option 1: Build & Run Locally (Testing)

### Step 1: Build Docker Image

```bash
# Navigate to project directory
cd "c:\Users\ekart\OneDrive\Desktop\legal bomb"

# Build image (this takes 2-5 minutes)
docker build -t legal-help-env:latest .

# Verify build succeeded
docker images | grep legal-help-env
```

**Expected output:**
```
REPOSITORY         TAG       IMAGE ID       CREATED
argus              latest    abc123def456   2 seconds ago
```

### Step 2: Test Image Locally

```bash
# Run container with environment variables
docker run \
  -e HF_TOKEN="hf_your_token" \
  -e API_BASE_URL="https://router.huggingface.co/v1" \
  -e MODEL_NAME="Qwen/Qwen2.5-72B-Instruct" \
  argus:latest inference.py
```

If you have .env file, can pass it directly:
```bash
docker run --env-file .env legal-help-env:latest inference.py
```

### Step 3: Check Docker Logs

```bash
# Run container and see output
docker run --env-file .env legal-help-env:latest inference.py

# Or run in detached mode and check logs
docker run -d --env-file .env --name argus-app argus:latest inference.py
docker logs legal-help
docker stop legal-help
```

---

## 🌐 Option 2: Deploy to Hugging Face Spaces (RECOMMENDED)

### Step 1: Create HF Space

1. Go to: https://huggingface.co/spaces
2. Click **"Create new Space"**
3. **Space name**: `Argus` (or any name)
4. **License**: MIT
5. **Space SDK**: Select **"Docker"**
6. Click **"Create Space"**

### Step 2: Connect Your Repository

```bash
# Clone the HF Space repository
git clone https://huggingface.co/spaces/YOUR_USERNAME/legal-help-env
cd legal-help-env

# Copy your project files (from your local project)
cp -r /path/to/your/local/project/* .

# Make sure these files exist:
ls -la Dockerfile requirements.txt inference.py models.py environment.py tasks.py openenv.yaml
```

### Step 3: Add Environment Secrets

1. Go to your Space: https://huggingface.co/spaces/YOUR_USERNAME/legal-help-env
2. Click **"Settings"** tab
3. Scroll to **"Repository secrets"**
4. Add secrets:
   - **Name**: `HF_TOKEN`, **Value**: `hf_your_token`
   - **Name**: `API_BASE_URL`, **Value**: `https://router.huggingface.co/v1`
   - **Name**: `MODEL_NAME`, **Value**: `Qwen/Qwen2.5-72B-Instruct`

### Step 4: Update Dockerfile for HF Spaces

Modify your `Dockerfile` to use environment variables:

```dockerfile
# At the end of Dockerfile, change:
ENTRYPOINT ["python"]
CMD ["inference.py"]

# To:
CMD ["python", "inference.py"]
```

### Step 5: Push Code to HF Space

```bash
# Add all files
git add .

# Commit
git commit -m "Initial deployment to HF Spaces"

# Push to HF Space (deploys automatically)
git push origin main

# Wait 5-10 minutes for deployment
```

### Step 6: Monitor Deployment

1. Go to your Space URL
2. Click **"Logs"** tab to see deployment progress
3. Check for errors or warnings

---

## 🏗️ Option 3: Deploy to Docker Hub

### Step 1: Create Docker Hub Account

1. Go to: https://hub.docker.com
2. Click **"Sign Up"**
3. Create account with username (e.g., `your_username`)

### Step 2: Login to Docker Hub

```bash
docker login

# Enter your Docker Hub username and password when prompted
```

### Step 3: Tag Image

```bash
# Tag with your Docker Hub username
docker build -t your_username/legal-help-env:latest .

# Verify tag
docker images | grep legal-help-env
```

### Step 4: Push to Docker Hub

```bash
# Push image (first push takes 5-10 minutes)
docker push your_username/legal-help-env:latest

# Verify on Hub: https://hub.docker.com/r/your_username/legal-help-env
```

### Step 5: Pull and Run Anywhere

```bash
# Anyone can now run your image
docker pull your_username/legal-help-env:latest
docker run --env-file .env your_username/legal-help-env:latest
```

---

## 🔧 Troubleshooting Docker

### Issue: Docker build fails

**Solution**:
```bash
# Check Dockerfile syntax
docker build --no-cache -t legal-help-env:latest .

# See detailed error messages
docker build -v -t legal-help-env:latest .

# Check if requirements.txt exists
ls -la requirements.txt
```

### Issue: Container stops immediately

**Solution**:
```bash
# Check container logs
docker run --env-file .env legal-help-env:latest

# Or run in interactive mode
docker run -it --env-file .env legal-help-env:latest /bin/bash
```

### Issue: .env file not found in Docker

**Solution**:
```bash
# Pass environment variables directly
docker run \
  -e HF_TOKEN="hf_..." \
  -e API_BASE_URL="https://..." \
  -e MODEL_NAME="..." \
  legal-help-env:latest
```

### Issue: Out of memory

**Solution**:
```bash
# Increase Docker memory limit in settings
# Or reduce MAX_TOKENS in inference.py
```

---

## 📊 Docker Commands Reference

```bash
# Build image
docker build -t legal-help-env:latest .

# List images
docker images

# Run container
docker run legal-help-env:latest

# Run with environment file
docker run --env-file .env legal-help-env:latest

# Run in background
docker run -d --name legal-help --env-file .env legal-help-env:latest

# View logs
docker logs legal-help

# Stop container
docker stop legal-help

# Remove container
docker rm legal-help

# Remove image
docker rmi legal-help-env:latest

# Tag for Docker Hub
docker tag legal-help-env:latest your_username/legal-help-env:latest

# Push to Docker Hub
docker push your_username/legal-help-env:latest

# Pull from Docker Hub
docker pull your_username/legal-help-env:latest
```

---

## ✅ HF Spaces Deployment Checklist

Before pushing to HF Spaces:

- [ ] Dockerfile exists and builds locally: `docker build -t legal-help-env .`
- [ ] requirements.txt has all dependencies
- [ ] inference.py works locally: `python inference.py`
- [ ] .env file has HF_TOKEN set
- [ ] All source files present:
  - [ ] models.py
  - [ ] environment.py
  - [ ] tasks.py
  - [ ] inference.py
  - [ ] openenv.yaml
  - [ ] requirements.txt
- [ ] HF Space created (Docker SDK selected)
- [ ] Environment secrets added to Space settings
- [ ] Git repo initialized: `git init`
- [ ] Files committed: `git add . && git commit -m "Initial"`
- [ ] Pushed to HF Space: `git push origin main`

**After push**: Wait 5-10 minutes, then check Logs tab for deployment status.

---

## 🚀 Quick Start: HF Spaces (Easiest)

```bash
# 1. Create HF Space at https://huggingface.co/spaces (Docker SDK)

# 2. Get your Space repo URL: 
#    https://huggingface.co/spaces/YOUR_USERNAME/legal-help-env

# 3. Clone it
git clone https://huggingface.co/spaces/YOUR_USERNAME/legal-help-env
cd legal-help-env

# 4. Copy your files
cp /path/to/your/local/project/* .

# 5. Commit and push
git add .
git commit -m "Deploy legal-help-env"
git push origin main

# 6. Wait 5-10 minutes for deployment
# 7. Your app is live at: https://huggingface.co/spaces/YOUR_USERNAME/legal-help-env

# 8. Validate with validation script
./scripts/validate-submission.sh https://YOUR_USERNAME-legal-help-env.hf.space
```

---

## 📝 Dockerfile Explained

Your project's Dockerfile does:

```dockerfile
# Stage 1: Builder - install dependencies
FROM python:3.11-slim as builder
WORKDIR /build
COPY requirements.txt .
RUN pip install --user --no-cache-dir -r requirements.txt

# Stage 2: Runtime - create final image
FROM python:3.11-slim
WORKDIR /app
# Copy installed packages from builder
COPY --from=builder /root/.local /root/.local
# Copy source code
COPY models.py tasks.py environment.py inference.py openenv.yaml .
# Set environment
ENV PATH=/root/.local/bin:$PATH
# Health check
HEALTHCHECK --interval=30s --timeout=10s CMD python -c "from environment import LegalHelpEnvironment; print('OK')"
# Run inference
ENTRYPOINT ["python"]
CMD ["inference.py"]
```

---

## 🎯 Next Steps

1. **Test locally**:
   ```bash
   docker build -t legal-help-env .
   docker run --env-file .env legal-help-env
   ```

2. **Deploy to HF Spaces**:
   - Create Space (Docker SDK)
   - Add secrets (HF_TOKEN, API_BASE_URL, MODEL_NAME)
   - Push code with git

3. **Validate**:
   ```bash
   ./scripts/validate-submission.sh https://your-space.hf.space
   ```

4. **Submit** your HF Space URL

---

## 📞 Support

- **Docker Docs**: https://docs.docker.com
- **HF Spaces Docs**: https://huggingface.co/docs/hub/spaces
- **Docker Hub**: https://hub.docker.com
- **Your Project README**: See README.md

---

**Choose your deployment method and follow the steps above!** 🚀
