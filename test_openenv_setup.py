#!/usr/bin/env python3
"""
Test script to diagnose OpenEnv setup issues
"""

import sys
import traceback

def test_imports():
    """Test all required imports"""
    print("=" * 60)
    print("TESTING IMPORTS")
    print("=" * 60)
    
    try:
        print("✓ Importing pydantic...")
        from pydantic import BaseModel
        print("✓ pydantic OK")
    except Exception as e:
        print(f"✗ pydantic failed: {e}")
        return False
    
    try:
        print("✓ Importing openenv...")
        import openenv
        print(f"✓ openenv OK (version: {openenv.__version__ if hasattr(openenv, '__version__') else 'unknown'})")
    except Exception as e:
        print(f"✗ openenv failed: {e}")
        return False
    
    try:
        print("✓ Importing models...")
        from env.models import LegalObservation, LegalAction, LegalReward
        print("✓ models OK")
    except Exception as e:
        print(f"✗ models failed: {e}")
        traceback.print_exc()
        return False
    
    try:
        print("✓ Importing tasks...")
        from tasks import TaskType, get_scenarios_by_task_type
        print("✓ tasks OK")
    except Exception as e:
        print(f"✗ tasks failed: {e}")
        traceback.print_exc()
        return False
    
    try:
        print("✓ Importing environment...")
        from env.environment import LegalHelpEnvironment
        print("✓ environment OK")
    except Exception as e:
        print(f"✗ environment failed: {e}")
        traceback.print_exc()
        return False
    
    return True


def test_environment_reset():
    """Test environment reset"""
    print("\n" + "=" * 60)
    print("TESTING ENVIRONMENT RESET")
    print("=" * 60)
    
    try:
        from env.environment import LegalHelpEnvironment
        
        print("Creating environment...")
        env = LegalHelpEnvironment(seed=42)
        print("✓ Environment created")
        
        print("Calling reset()...")
        obs = env.reset()
        print("✓ Reset successful")
        
        print(f"  - Task ID: {obs.task_id}")
        print(f"  - Turn: {obs.turn}")
        print(f"  - User Query: {obs.user_query[:100]}...")
        print(f"  - Metadata: {obs.metadata}")
        
        return True
    except Exception as e:
        print(f"✗ Reset failed: {e}")
        traceback.print_exc()
        return False


def test_fastapi_app():
    """Test FastAPI app"""
    print("\n" + "=" * 60)
    print("TESTING FASTAPI APP")
    print("=" * 60)
    
    try:
        print("Importing FastAPI app...")
        from app import app
        print("✓ FastAPI app imported")
        
        print("Testing app instance...")
        print(f"  - Title: {app.title}")
        print(f"  - Version: {app.version}")
        
        return True
    except Exception as e:
        print(f"✗ FastAPI app failed: {e}")
        traceback.print_exc()
        return False


def test_dockerfile():
    """Test if Dockerfile exists and is valid"""
    print("\n" + "=" * 60)
    print("TESTING DOCKERFILE")
    print("=" * 60)
    
    import os
    
    dockerfile_path = "Dockerfile"
    if os.path.exists(dockerfile_path):
        print(f"✓ Dockerfile found at {dockerfile_path}")
        with open(dockerfile_path, "r") as f:
            content = f.read()
            lines = content.split("\n")
            print(f"  - {len(lines)} lines")
            print(f"  - Contains base image: {any('FROM' in line for line in lines)}")
            print(f"  - Contains COPY commands: {len([l for l in lines if 'COPY' in l])} copy operations")
            print(f"  - Contains CMD/ENTRYPOINT: {any('CMD' in line or 'ENTRYPOINT' in line for line in lines)}")
        return True
    else:
        print(f"✗ Dockerfile not found at {dockerfile_path}")
        return False


def test_openenv_yaml():
    """Test openenv.yaml validation"""
    print("\n" + "=" * 60)
    print("TESTING OPENENV.YAML")
    print("=" * 60)
    
    import os
    import yaml
    
    yaml_path = "openenv.yaml"
    if os.path.exists(yaml_path):
        print(f"✓ openenv.yaml found at {yaml_path}")
        try:
            with open(yaml_path, "r") as f:
                config = yaml.safe_load(f)
            print(f"✓ YAML is valid")
            print(f"  - Name: {config.get('name', 'N/A')}")
            print(f"  - Version: {config.get('version', 'N/A')}")
            print(f"  - Has env_spec: {'env_spec' in config}")
            return True
        except Exception as e:
            print(f"✗ YAML parsing failed: {e}")
            return False
    else:
        print(f"✗ openenv.yaml not found at {yaml_path}")
        return False


def main():
    """Run all tests"""
    print("\n" + "=" * 60)
    print("ARGUS OPENENV DIAGNOSTICS")
    print("=" * 60 + "\n")
    
    results = {
        "Imports": test_imports(),
        "Environment Reset": test_environment_reset(),
        "FastAPI App": test_fastapi_app(),
        "Dockerfile": test_dockerfile(),
        "OpenEnv YAML": test_openenv_yaml(),
    }
    
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    
    for test_name, result in results.items():
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status}: {test_name}")
    
    all_passed = all(results.values())
    print("\n" + ("=" * 60))
    print(f"Overall: {'✓ ALL TESTS PASSED' if all_passed else '✗ SOME TESTS FAILED'}")
    print("=" * 60)
    
    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
