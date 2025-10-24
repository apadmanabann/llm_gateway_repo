#!/usr/bin/env python3
"""
Test client for the LLM Gateway with OpenAI-compatible endpoints
Tests both custom endpoints and OpenAI-compatible endpoints
"""

import requests
import json

# Server URL
BASE_URL = "http://localhost:8000"

def test_chat_endpoint():
    """Test the chat endpoint with different types of requests."""
    
    test_cases = [
        {
            "name": "General Question",
            "messages": [
                {"role": "user", "content": "Capital of India?"}
            ]
        },
        {
            "name": "Coding Question", 
            "messages": [
                {"role": "user", "content": "How do I implement a binary search tree in Python?"}
            ]
        },
        {
            "name": "Creative Writing",
            "messages": [
                {"role": "user", "content": "Write a short story about a robot learning to paint"}
            ]
        },
        {
            "name": "Technical Analysis",
            "messages": [
                {"role": "user", "content": "Analyze the performance implications of using microservices vs monolithic architecture"}
            ]
        }
    ]
    
    for test_case in test_cases:
        print(f"\n{'='*50}")
        print(f"Testing: {test_case['name']}")
        print(f"{'='*50}")
        
        try:
            response = requests.post(
                f"{BASE_URL}/chat",
                json=test_case,
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"Success!")
                print(f"Category: {result['category']}")
                print(f"Model Used: {result['model_used']}")
                print(f"Response: {result['content'][:200]}...")
            else:
                print(f"Error: {response.status_code}")
                print(f"Response: {response.text}")
                
        except requests.exceptions.ConnectionError:
            print("Error: Could not connect to server. Make sure it's running on localhost:8000")
        except Exception as e:
            print(f"Error: {e}")

def test_health_endpoint():
    """Test the health check endpoint."""
    try:
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code == 200:
            result = response.json()
            print("Health check passed!")
            print(f"Status: {result['status']}")
            print(f"Available categories: {result['categories']}")
        else:
            print(f"Health check failed: {response.status_code}")
    except Exception as e:
        print(f"Health check error: {e}")

def test_models_endpoint():
    """Test the models endpoint."""
    try:
        response = requests.get(f"{BASE_URL}/models")
        if response.status_code == 200:
            result = response.json()
            print("Models endpoint working!")
            print(f"Categories: {result['categories']}")
            print(f"Available models: {result['available_models']}")
        else:
            print(f"Models endpoint failed: {response.status_code}")
    except Exception as e:
        print(f"Models endpoint error: {e}")

def test_openai_chat_completions():
    """Test OpenAI-compatible chat completions endpoint."""
    print(f"\n{'='*50}")
    print("Testing OpenAI-Compatible Chat Completions")
    print(f"{'='*50}")
    
    test_cases = [
        {
            "name": "Security Analysis (Auto Routing)",
            "payload": {
                "model": "auto",
                "messages": [
                    {"role": "user", "content": "What are common SQL injection attack vectors?"}
                ],
                "temperature": 0.7,
                "max_tokens": 500
            }
        },
        {
            "name": "Direct Model Call (qwen3-8b)",
            "payload": {
                "model": "qwen3-8b",
                "messages": [
                    {"role": "user", "content": "Explain threat detection techniques"}
                ],
                "temperature": 0.7,
                "max_tokens": 300
            }
        },
        {
            "name": "Code Review (gpt-oss)",
            "payload": {
                "model": "gpt-oss",
                "messages": [
                    {"role": "user", "content": "Review this code for security vulnerabilities: def login(username, password): return db.query(f'SELECT * FROM users WHERE username={username}')"}
                ],
                "temperature": 0.5,
                "max_tokens": 400
            }
        }
    ]
    
    for test_case in test_cases:
        print(f"\n{'-'*50}")
        print(f"Test: {test_case['name']}")
        print(f"{'-'*50}")
        
        try:
            response = requests.post(
                f"{BASE_URL}/v1/chat/completions",
                json=test_case['payload'],
                headers={
                    "Content-Type": "application/json",
                    "Authorization": "Bearer 123"  # Optional
                }
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"✓ Success!")
                print(f"  ID: {result['id']}")
                print(f"  Model: {result['model']}")
                print(f"  Response: {result['choices'][0]['message']['content'][:150]}...")
                print(f"  Tokens: {result['usage']['total_tokens']} (prompt: {result['usage']['prompt_tokens']}, completion: {result['usage']['completion_tokens']})")
            else:
                print(f"✗ Error: {response.status_code}")
                print(f"  Response: {response.text}")
                
        except requests.exceptions.ConnectionError:
            print("✗ Error: Could not connect to server. Make sure it's running on localhost:8000")
            break
        except Exception as e:
            print(f"✗ Error: {e}")

def test_openai_models():
    """Test OpenAI-compatible models endpoint."""
    print(f"\n{'='*50}")
    print("Testing OpenAI-Compatible Models List")
    print(f"{'='*50}")
    
    try:
        response = requests.get(f"{BASE_URL}/v1/models")
        if response.status_code == 200:
            result = response.json()
            print(f"✓ Models endpoint working!")
            print(f"  Object: {result['object']}")
            print(f"  Available models:")
            for model in result['data']:
                print(f"    - {model['id']} (owned by: {model['owned_by']})")
        else:
            print(f"✗ Models endpoint failed: {response.status_code}")
    except Exception as e:
        print(f"✗ Models endpoint error: {e}")

def test_openai_compatible_usage():
    """Show how to use with OpenAI Python client."""
    print(f"\n{'='*50}")
    print("OpenAI Python Client Usage Example")
    print(f"{'='*50}")
    
    print("""
To use this gateway with the OpenAI Python client:

from openai import OpenAI

# Point to your local gateway
client = OpenAI(
    base_url="http://localhost:8000/v1",
    api_key="123"  # Your API key
)

# Use automatic routing
response = client.chat.completions.create(
    model="auto",
    messages=[
        {"role": "user", "content": "Analyze this security threat"}
    ]
)

# Or use specific model
response = client.chat.completions.create(
    model="qwen3-8b",
    messages=[
        {"role": "user", "content": "Your question here"}
    ]
)

print(response.choices[0].message.content)

# List available models
models = client.models.list()
for model in models.data:
    print(model.id)
    """)

if __name__ == "__main__":
    print("="*60)
    print("Testing LLM Gateway - Cyber Security Edition")
    print("OpenAI-Compatible API")
    print("="*60)
    print("\nMake sure the server is running: python main.py\n")
    
    # Test health and models endpoints first
    test_health_endpoint()
    print()
    test_models_endpoint()
    
    # Test OpenAI-compatible endpoints
    test_openai_models()
    test_openai_chat_completions()
    
    # Show usage example
    test_openai_compatible_usage()
    
    print("\n" + "="*60)
    print("Testing Custom Endpoints (Legacy)")
    print("="*60)
    
    # Test custom chat endpoint with different request types
    test_chat_endpoint()
    
    print("\n" + "="*60)
    print("All tests completed!")
    print("="*60)
