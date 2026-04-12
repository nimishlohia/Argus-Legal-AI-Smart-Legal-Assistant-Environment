"""
Baseline Inference Script - Argus (OpenEnv Compliant)

Runs legal tasks using OpenAI Client with proper stdout logging format.
- Uses OpenAI client for all LLM calls
- Reads API credentials from environment variables (API_BASE_URL, MODEL_NAME, HF_TOKEN)
- Emits [START], [STEP], and [END] log lines to stdout
- Normalized scoring in [0, 1]
"""

import asyncio
import os
import textwrap
from typing import List, Optional
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

from openai import OpenAI
from env.environment import LegalHelpEnvironment
from env.models import LegalAction
from tasks import TaskType


# Environment Configuration
API_BASE_URL = os.getenv("API_BASE_URL", "https://router.huggingface.co/v1")
MODEL_NAME = os.getenv("MODEL_NAME", "Qwen/Qwen2.5-72B-Instruct")
HF_TOKEN = os.getenv("HF_TOKEN") or os.getenv("API_KEY")
LOCAL_IMAGE_NAME = os.getenv("LOCAL_IMAGE_NAME")

# Inference Parameters
TASK_NAME = os.getenv("LEGAL_TASK", "legal-help")
BENCHMARK = os.getenv("LEGAL_BENCHMARK", "argus")
MAX_STEPS = 5
TEMPERATURE = 0.7
MAX_TOKENS = 1000
SUCCESS_SCORE_THRESHOLD = 0.5  # normalized score in [0, 1]

# Max possible reward calculation
_MAX_REWARD_PER_STEP = 1.0
MAX_TOTAL_REWARD = MAX_STEPS * _MAX_REWARD_PER_STEP

SYSTEM_PROMPT = textwrap.dedent(
    """
    You are an expert legal advisor specializing in Indian law.
    Your task is to provide accurate, helpful legal guidance based on the scenario.
    
    Guidelines:
    - Be concise and clear in your explanations
    - Cite relevant Indian laws and acts when applicable
    - Avoid legal jargon; explain in plain language
    - Focus on actionable advice
    - Do not hallucinate laws or precedents
    
    Respond with your best legal guidance for the given scenario.
    """
).strip()


def log_start(task: str, env: str, model: str) -> None:
    """Emit [START] log line."""
    print(f"[START] task={task} env={env} model={model}", flush=True)


def log_step(step: int, action: str, reward: float, done: bool, error: Optional[str]) -> None:
    """Emit [STEP] log line."""
    error_val = error if error else "null"
    done_val = str(done).lower()
    # Escape action string for proper logging
    action_escaped = action.replace('"', '\\"')[:200]  # Truncate long actions
    print(
        f"[STEP] step={step} action={action_escaped!r} reward={reward:.2f} done={done_val} error={error_val}",
        flush=True,
    )


def log_end(success: bool, steps: int, score: float, rewards: List[float]) -> None:
    """Emit [END] log line."""
    rewards_str = ",".join(f"{r:.2f}" for r in rewards)
    print(
        f"[END] success={str(success).lower()} steps={steps} score={score:.3f} rewards={rewards_str}",
        flush=True,
    )


def build_user_prompt(step: int, scenario: str, history: List[str]) -> str:
    """Build the user prompt for the LLM."""
    history_block = "\n".join(history[-3:]) if history else "None"
    return textwrap.dedent(
        f"""
        Step: {step}
        Legal Scenario:
{textwrap.indent(scenario, '  ')}
        
        Previous responses:
{textwrap.indent(history_block, '  ') if history_block != 'None' else '  None'}
        
        Provide your legal guidance for this scenario.
        """
    ).strip()


def get_model_message(client: OpenAI, step: int, scenario: str, history: List[str]) -> str:
    """Get response from the LLM using OpenAI client."""
    user_prompt = build_user_prompt(step, scenario, history)
    try:
        completion = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
            temperature=TEMPERATURE,
            max_tokens=MAX_TOKENS,
            stream=False,
        )
        text = (completion.choices[0].message.content or "").strip()
        return text if text else "Unable to generate response."
    except Exception as exc:
        print(f"[DEBUG] Model request failed: {exc}", flush=True)
        return "Error: Could not generate response."


async def main() -> None:
    """Main async function to run the legal help evaluation."""
    
    # Validate API configuration
    if not HF_TOKEN:
        print("[ERROR] HF_TOKEN environment variable not set.", flush=True)
        print("[ERROR] Please set your Hugging Face API token before running.", flush=True)
        print("[ERROR]", flush=True)
        print("[ERROR] Setup instructions: See HF_API_SETUP.md", flush=True)
        print("[ERROR]", flush=True)
        print("[ERROR] Quick setup:", flush=True)
        print("[ERROR]   1. Get token: https://huggingface.co/settings/tokens", flush=True)
        print("[ERROR]   2. Copy .env.example to .env", flush=True)
        print("[ERROR]   3. Add your token: HF_TOKEN=hf_...", flush=True)
        print("[ERROR]", flush=True)
        print("[ERROR] Or export as environment variable:", flush=True)
        print("[ERROR]   export HF_TOKEN='hf_your_token_here'", flush=True)
        print("[ERROR]", flush=True)
        return
    
    # Initialize OpenAI client
    client = OpenAI(api_key=HF_TOKEN, base_url=API_BASE_URL)

    # Results tracking
    history: List[str] = []
    rewards: List[float] = []
    steps_taken = 0
    score = 0.0
    success = False
    error_msg = None

    log_start(task=TASK_NAME, env=BENCHMARK, model=MODEL_NAME)

    try:
        # Initialize environment
        env = LegalHelpEnvironment(seed=42)
        obs = env.reset()

        # Extract scenario information
        scenario = obs.user_query
        task_type = obs.metadata.get("task_type", "general")
        scenario_id = obs.metadata.get("scenario_id", "unknown")

        # Run steps
        for step in range(1, MAX_STEPS + 1):
            # Get model response
            response = get_model_message(client, step, scenario, history)

            # Create action
            action = LegalAction(
                action_type=task_type.lower() if isinstance(task_type, str) else "guidance",
                content=response,
                reasoning=f"Legal guidance for step {step}",
                confidence_score=0.8,
            )

            # Step environment
            obs_next, reward_obj, done, info = env.step(action)

            # Extract reward (normalized to [0, 1])
            reward = float(reward_obj.score) if reward_obj else 0.0
            reward = min(max(reward, 0.0), 1.0)  # Clamp to [0, 1]

            # Track step data
            rewards.append(reward)
            steps_taken = step
            history.append(f"Step {step}: {response[:100]}... -> reward {reward:.3f}")

            # Emit step log
            log_step(step=step, action=response[:150], reward=reward, done=done, error=error_msg)

            if done:
                break

        # Calculate final score (normalized)
        score = sum(rewards) / len(rewards) if rewards else 0.0
        score = min(max(score, 0.0), 1.0)  # Clamp to [0, 1]
        success = score >= SUCCESS_SCORE_THRESHOLD

    except Exception as e:
        error_msg = str(e)[:100]
        print(f"[DEBUG] Error during evaluation: {e}", flush=True)
        success = False

    finally:
        try:
            env.close()
        except Exception as e:
            print(f"[DEBUG] env.close() error: {e}", flush=True)
        
        # Emit final log
        log_end(success=success, steps=steps_taken, score=score, rewards=rewards)


if __name__ == "__main__":
    asyncio.run(main())
