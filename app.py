"""
OpenEnv-Compliant FastAPI Server for Argus Legal AI Environment
Provides REST API endpoints: /reset, /step, /state
"""

import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from openai import OpenAI

from env.environment import LegalHelpEnvironment
from env.models import LegalAction

# Load environment variables
load_dotenv()

# Configuration
HF_TOKEN = os.getenv("HF_TOKEN") or os.getenv("API_KEY")
API_BASE_URL = os.getenv("API_BASE_URL", "https://router.huggingface.co/v1")
MODEL_NAME = os.getenv("MODEL_NAME", "Qwen/Qwen2.5-72B-Instruct")

# Global instances
env = None
client = None

SYSTEM_PROMPT = """You are an expert legal advisor specializing in Indian law.
Your task is to provide accurate, helpful legal guidance based on the scenario.

Guidelines:
- Be concise and clear in your explanations
- Cite relevant Indian laws and acts when applicable
- Avoid legal jargon; explain in plain language
- Focus on actionable advice
- Do not hallucinate laws or precedents"""


# Create FastAPI app
app = FastAPI(
    title="Argus OpenEnv API",
    description="OpenEnv-compliant REST API for Legal Help Environment",
    version="1.0.0",
)


@app.get("/")
async def root():
    """Root endpoint - health check."""
    return {
        "status": "ok",
        "service": "Argus OpenEnv API",
        "model": MODEL_NAME,
    }


@app.get("/health")
async def health():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "service": "Argus OpenEnv API",
    }


@app.post("/reset")
async def reset():
    """
    Reset environment and return initial observation.
    
    OpenEnv Spec: reset() → LegalObservation
    
    Returns:
        dict: Initial observation with task_id and user_query
    """
    global env
    
    try:
        if env is None:
            env = LegalHelpEnvironment(seed=42)
        
        obs = env.reset()
        return {
            "observation": obs.model_dump(),
            "task_id": obs.task_id,
            "status": "reset_success",
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Reset failed: {str(e)}")


@app.post("/step")
async def step(action: dict):
    """
    Process agent action and return next state.
    
    OpenEnv Spec: step(action: LegalAction) → (LegalObservation, LegalReward, done, info)
    
    Args:
        action: dict with action_type, content, reasoning, confidence_score
        
    Returns:
        dict: Next observation, reward, done flag, and info
    """
    global env, client
    
    try:
        if env is None:
            env = LegalHelpEnvironment(seed=42)
        
        # Validate action
        legal_action = LegalAction(**action)
        
        # If action content is empty, get model response
        if not legal_action.content or legal_action.content.strip() == "":
            # Get current scenario
            scenario = env.current_scenario
            user_query = env.current_scenario.user_query if scenario else "Legal scenario"
            
            # Call model to generate response
            try:
                completion = client.chat.completions.create(
                    model=MODEL_NAME,
                    messages=[
                        {"role": "system", "content": SYSTEM_PROMPT},
                        {"role": "user", "content": user_query},
                    ],
                    temperature=0.7,
                    max_tokens=1000,
                )
                legal_action.content = completion.choices[0].message.content or "Unable to generate response"
            except Exception as e:
                legal_action.content = f"Error: Could not generate response. {str(e)}"
        
        # Step environment
        obs_next, reward_obj, done, info = env.step(legal_action)
        
        return {
            "observation": obs_next.model_dump(),
            "reward": reward_obj.model_dump(),
            "done": done,
            "info": info,
            "status": "step_success",
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=f"Invalid action: {str(e)}")
    except RuntimeError as e:
        raise HTTPException(status_code=400, detail=f"Step failed: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Unexpected error: {str(e)}")


@app.get("/state")
async def get_state():
    """
    Return current environment state.
    
    OpenEnv Spec: state() → EnvironmentState
    
    Returns:
        dict: Current environment state
    """
    global env
    
    if env is None:
        raise HTTPException(status_code=500, detail="Environment not initialized")
    
    try:
        state = env.state()
        return {
            "state": state.model_dump(),
            "status": "state_success",
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"State retrieval failed: {str(e)}")


@app.get("/health")
async def health():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "service": "Argus OpenEnv API",
        "ready": env is not None,
    }


@app.get("/docs")
async def docs_redirect():
    """Redirect to OpenAPI documentation."""
    return {"docs": "/docs", "message": "API documentation available at /docs"}


if __name__ == "__main__":
    import uvicorn
    
    # Run server
    print("=" * 70)
    print("  Argus OpenEnv API Server")
    print("=" * 70)
    print(f"Starting on 0.0.0.0:7860")
    print(f"API docs available at http://localhost:7860/docs")
    print("=" * 70)
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=7860,
        log_level="info",
    )


def main():
    """Entry point for server command."""
    import uvicorn
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=7860,
        log_level="info",
    )
