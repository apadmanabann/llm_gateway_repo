#!/usr/bin/env python3
"""
Startup script for the LLM Gateway
Cyber Security Product Company - OpenAI-Compatible API Gateway
"""

import subprocess
import sys
import os
from pathlib import Path

# Get the project root directory
PROJECT_ROOT = Path(__file__).parent.parent
GATEWAY_MODULE = PROJECT_ROOT / "src" / "gateway_server.py"

def install_dependencies():
    """Install required dependencies."""
    print("📦 Installing dependencies...")
    try:
        subprocess.run(
            [sys.executable, "-m", "pip", "install", "-e", str(PROJECT_ROOT)], 
            check=True,
            cwd=str(PROJECT_ROOT)
        )
        print("✅ Dependencies installed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing dependencies: {e}")
        return False
    return True

def check_config():
    """Check if configuration file exists."""
    config_file = PROJECT_ROOT / "config" / "models.yaml"
    if not config_file.exists():
        print(f"⚠️  Warning: Configuration file not found at {config_file}")
        print("   Please ensure config/models.yaml exists")
        return False
    print(f"✅ Configuration file found: {config_file}")
    return True

def start_server(host="0.0.0.0", port=8000):
    """Start the FastAPI server."""
    print("\n🚀 Starting LLM Gateway Server...")
    print("=" * 60)
    print(f"Server URL:          http://localhost:{port}")
    print(f"API Documentation:   http://localhost:{port}/docs")
    print(f"Health Check:        http://localhost:{port}/health")
    print("=" * 60)
    print("\nOpenAI-Compatible Endpoints:")
    print(f"  Chat Completions:  POST http://localhost:{port}/v1/chat/completions")
    print(f"  List Models:       GET  http://localhost:{port}/v1/models")
    print("=" * 60)
    print("\nPress Ctrl+C to stop the server\n")
    
    try:
        # Change to project root directory
        os.chdir(str(PROJECT_ROOT))
        
        # Run the gateway server
        subprocess.run([sys.executable, str(GATEWAY_MODULE)], check=True)
    except KeyboardInterrupt:
        print("\n\n👋 Server stopped by user")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error starting server: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

def show_info():
    """Display project information."""
    print("🔐 LLM Gateway - Cyber Security Product Company")
    print("=" * 60)
    print("OpenAI-Compatible API Gateway with Intelligent Routing")
    print("=" * 60)
    print(f"\nProject Root: {PROJECT_ROOT}")
    print(f"Gateway Module: {GATEWAY_MODULE}")
    print(f"Config Directory: {PROJECT_ROOT / 'config'}")
    print()

if __name__ == "__main__":
    show_info()
    
    # Check if dependencies are installed
    try:
        import litellm
        import fastapi
        import uvicorn
        print("✅ Dependencies already installed\n")
    except ImportError:
        print("⚠️  Some dependencies are missing\n")
        if not install_dependencies():
            print("\n❌ Failed to install dependencies. Please install manually:")
            print(f"   cd {PROJECT_ROOT}")
            print("   pip install -e .")
            sys.exit(1)
    
    # Check configuration
    if not check_config():
        response = input("\nContinue anyway? (y/N): ")
        if response.lower() != 'y':
            sys.exit(1)
    
    # Start the server
    start_server()
