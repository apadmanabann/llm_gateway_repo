#!/usr/bin/env python3
"""
Master control script for LLM Gateway
Provides easy access to all common tasks
"""

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent

def show_usage():
    """Show usage information."""
    print("""
🔐 LLM Gateway - Cyber Security Product Company
═══════════════════════════════════════════════

Usage: python run.py [command]

Commands:
  start       Start the LLM Gateway server
  test        Run the test suite
  examples    Run the example scripts
  help        Show this help message

Examples:
  python run.py start      # Start the server
  python run.py test       # Run tests (server must be running)
  python run.py examples   # Run examples (server must be running)

Quick Links:
  📖 Full docs:    README.md
  ⚡ Quick start:  QUICKSTART.md
  📁 Structure:    STRUCTURE.md
  🌐 API docs:     http://localhost:8000/docs (when running)

""")

def run_command(command):
    """Run the specified command."""
    import subprocess
    
    commands = {
        "start": PROJECT_ROOT / "scripts" / "start.py",
        "test": PROJECT_ROOT / "scripts" / "run_tests.py",
        "examples": PROJECT_ROOT / "scripts" / "run_examples.py",
    }
    
    if command not in commands:
        print(f"❌ Unknown command: {command}")
        show_usage()
        return 1
    
    script = commands[command]
    
    try:
        result = subprocess.run([sys.executable, str(script)])
        return result.returncode
    except KeyboardInterrupt:
        print("\n\n👋 Interrupted by user")
        return 0
    except Exception as e:
        print(f"\n❌ Error: {e}")
        return 1

def main():
    """Main entry point."""
    if len(sys.argv) < 2:
        show_usage()
        return 0
    
    command = sys.argv[1].lower()
    
    if command in ["help", "-h", "--help", "-help"]:
        show_usage()
        return 0
    
    return run_command(command)

if __name__ == "__main__":
    sys.exit(main())

