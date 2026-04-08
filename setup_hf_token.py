#!/usr/bin/env python3
"""
Quick setup script for Hugging Face API configuration.
Helps users set up HF_TOKEN and other environment variables.
"""

import os
import sys
from pathlib import Path


def main():
    print("\n" + "=" * 70)
    print("  Hugging Face API Setup - Argus Platform")
    print("=" * 70 + "\n")

    # Check if .env exists
    env_file = Path(".env")
    env_example = Path(".env.example")

    if not env_example.exists():
        print("❌ Error: .env.example not found in current directory")
        print("   Make sure you're in the project root directory")
        sys.exit(1)

    if not env_file.exists():
        print("📝 Creating .env file from template...")
        with open(env_example, "r") as f:
            template = f.read()
        with open(env_file, "w") as f:
            f.write(template)
        print("✅ .env file created\n")
    else:
        print("✅ .env file already exists\n")

    # Ask for HF token
    print("Get your Hugging Face API token:")
    print("  1. Go to: https://huggingface.co/settings/tokens")
    print("  2. Click 'New token'")
    print("  3. Choose token name (e.g., 'argus')")
    print("  4. Select type: 'Fine-grained' or 'User access token'")
    print("  5. Give permissions for 'repo' and 'inference-api'")
    print("  6. Click 'Create token' and copy the value\n")

    token = input("Enter your HF token (starts with 'hf_'): ").strip()

    if not token:
        print("❌ No token provided. Exiting.")
        sys.exit(1)

    if not token.startswith("hf_"):
        print("⚠️  Warning: Token doesn't start with 'hf_'")
        confirm = input("   Continue anyway? (y/n): ").strip().lower()
        if confirm != "y":
            print("Exiting.")
            sys.exit(1)

    # Ask for model preference
    print("\nSelect LLM Model:")
    print("  1. Qwen/Qwen2.5-72B-Instruct (Recommended - best quality)")
    print("  2. meta-llama/Llama-2-70b-chat (Fast, reliable)")
    print("  3. mistralai/Mistral-7B-Instruct (Lightweight)")
    print("  4. Use local Ollama (run locally, no API key needed)")

    choice = input("\nEnter choice (1-4): ").strip()

    model_map = {
        "1": "Qwen/Qwen2.5-72B-Instruct",
        "2": "meta-llama/Llama-2-70b-chat",
        "3": "mistralai/Mistral-7B-Instruct",
        "4": "Local Ollama",
    }

    model = model_map.get(choice, "Qwen/Qwen2.5-72B-Instruct")

    # Update .env file
    with open(env_file, "r") as f:
        lines = f.readlines()

    updated_lines = []
    for line in lines:
        if line.startswith("HF_TOKEN="):
            updated_lines.append(f"HF_TOKEN={token}\n")
        elif line.startswith("MODEL_NAME="):
            if model == "Local Ollama":
                updated_lines.append("MODEL_NAME=mistral\n")
            else:
                updated_lines.append(f"MODEL_NAME={model}\n")
        else:
            updated_lines.append(line)

    with open(env_file, "w") as f:
        f.writelines(updated_lines)

    print("\n" + "=" * 70)
    print("  ✅ Setup Complete!")
    print("=" * 70)
    print(f"\n📄 Configuration saved to: .env")
    print(f"   HF_TOKEN: {token[:20]}...{token[-10:]}")
    print(f"   MODEL: {model}")
    print(f"   API_BASE_URL: https://router.huggingface.co/v1")

    if model == "Local Ollama":
        print("\n⚠️  Using Local Ollama:")
        print("   Make sure Ollama is installed and running:")
        print("     ollama pull mistral")
        print("     ollama serve")

    print("\n🚀 Ready to run:")
    print("   python inference.py\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nSetup cancelled.")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)
