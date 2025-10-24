#!/usr/bin/env python3
"""
Example runner script for the LLM Gateway
Runs the OpenAI client examples
"""

import subprocess
import sys
from pathlib import Path

# Get the project root directory
PROJECT_ROOT = Path(__file__).parent.parent
EXAMPLE_FILE = PROJECT_ROOT / "examples" / "use_with_openai_client.py"

def check_server():
    """Check if the server is running."""
    import requests
    try:
        response = requests.get("http://localhost:8000/health", timeout=2)
        if response.status_code == 200:
            print("✅ Server is running\n")
            return True
    except Exception:
        pass
    
    print("⚠️  Server is not running")
    print("   Start the server first: python scripts/start.py\n")
    return False

def check_openai_client():
    """Check if OpenAI client is installed."""
    try:
        import openai
        print("✅ OpenAI client is installed\n")
        return True
    except ImportError:
        print("⚠️  OpenAI client not installed")
        print("   Install it: pip install openai\n")
        return False

def run_examples():
    """Run the example scripts."""
    print("=" * 60)
    print("🎯 Running LLM Gateway Examples")
    print("=" * 60)
    print()
    
    if not check_server():
        print("❌ Cannot run examples without server")
        print("   Please start the server in another terminal:")
        print("   > python scripts/start.py")
        return False
    
    if not check_openai_client():
        print("❌ Cannot run examples without OpenAI client")
        print("   Install it with: pip install openai")
        return False
    
    print("Running examples...")
    print("=" * 60)
    print()
    
    try:
        result = subprocess.run(
            [sys.executable, str(EXAMPLE_FILE)],
            cwd=str(PROJECT_ROOT),
            check=False
        )
        
        print()
        print("=" * 60)
        if result.returncode == 0:
            print("✅ All examples completed!")
        else:
            print("⚠️  Some examples may have had issues")
        print("=" * 60)
        
        return result.returncode == 0
        
    except Exception as e:
        print(f"\n❌ Error running examples: {e}")
        return False

if __name__ == "__main__":
    print("🔐 LLM Gateway - Example Runner")
    print(f"Project Root: {PROJECT_ROOT}")
    print()
    
    success = run_examples()
    sys.exit(0 if success else 1)

