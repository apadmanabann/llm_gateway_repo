#!/usr/bin/env python3
"""
Test runner script for the LLM Gateway
Runs the test suite and displays results
"""

import subprocess
import sys
from pathlib import Path

# Get the project root directory
PROJECT_ROOT = Path(__file__).parent.parent
TEST_FILE = PROJECT_ROOT / "tests" / "test_gateway_api.py"

def check_server():
    """Check if the server is running."""
    import requests
    try:
        response = requests.get("http://localhost:8000/health", timeout=2)
        if response.status_code == 200:
            print("✅ Server is running")
            return True
    except Exception:
        pass
    
    print("⚠️  Server is not running")
    print("   Start the server first: python scripts/start.py")
    return False

def run_tests():
    """Run the test suite."""
    print("=" * 60)
    print("🧪 Running LLM Gateway Test Suite")
    print("=" * 60)
    print()
    
    if not check_server():
        print("\n❌ Cannot run tests without server")
        print("   Please start the server in another terminal:")
        print("   > python scripts/start.py")
        return False
    
    print()
    print("Running tests...")
    print("-" * 60)
    
    try:
        result = subprocess.run(
            [sys.executable, str(TEST_FILE)],
            cwd=str(PROJECT_ROOT),
            check=False
        )
        
        print()
        print("=" * 60)
        if result.returncode == 0:
            print("✅ All tests completed!")
        else:
            print("⚠️  Some tests may have issues")
        print("=" * 60)
        
        return result.returncode == 0
        
    except Exception as e:
        print(f"\n❌ Error running tests: {e}")
        return False

if __name__ == "__main__":
    print("🔐 LLM Gateway - Test Runner")
    print(f"Project Root: {PROJECT_ROOT}")
    print()
    
    success = run_tests()
    sys.exit(0 if success else 1)

