# Multi-stage build for Argus - OpenEnv Compliant Legal AI

# Stage 1: Builder
FROM python:3.11-slim as builder

WORKDIR /build

# Copy requirements
COPY requirements.txt .

# Install dependencies
RUN pip install --user --no-cache-dir -r requirements.txt


# Stage 2: Runtime
FROM python:3.11-slim

LABEL maintainer="Argus Team"
LABEL description="Argus - OpenEnv Compliant Legal AI Platform"
LABEL version="1.0.0"

WORKDIR /app

# Copy Python dependencies from builder
COPY --from=builder /root/.local /root/.local

# Copy application structure
COPY env/ ./env/
COPY tasks.py .
COPY app.py .
COPY inference.py .
COPY openenv.yaml .

# Set environment variables
ENV PATH=/root/.local/bin:$PATH
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "from env.environment import LegalHelpEnvironment; print('OK')" || exit 1

# Default command - run FastAPI app
ENTRYPOINT ["python"]
CMD ["app.py"]
