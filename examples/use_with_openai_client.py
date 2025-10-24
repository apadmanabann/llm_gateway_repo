#!/usr/bin/env python3
"""
Example: Using the LLM Gateway with OpenAI Python Client

This demonstrates how to use the gateway as a drop-in replacement
for OpenAI's API using the official OpenAI Python client.

Install: pip install openai
"""

from openai import OpenAI

# Configure the client to point to your gateway
client = OpenAI(
    base_url="http://localhost:8000/v1",
    api_key="123"  # Your gateway API key
)

def example_auto_routing():
    """Example: Let the gateway automatically select the best model"""
    print("="*60)
    print("Example 1: Automatic Model Routing")
    print("="*60)
    
    response = client.chat.completions.create(
        model="auto",  # Special model for automatic routing
        messages=[
            {
                "role": "user",
                "content": "What are the top 5 OWASP security vulnerabilities?"
            }
        ],
        temperature=0.7,
        max_tokens=500
    )
    
    print(f"\nModel Used: {response.model}")
    print(f"Response:\n{response.choices[0].message.content}\n")
    print(f"Tokens: {response.usage.total_tokens} (prompt: {response.usage.prompt_tokens}, completion: {response.usage.completion_tokens})")


def example_specific_model():
    """Example: Use a specific model directly"""
    print("\n" + "="*60)
    print("Example 2: Direct Model Selection (qwen3-8b)")
    print("="*60)
    
    response = client.chat.completions.create(
        model="qwen3-8b",
        messages=[
            {
                "role": "system",
                "content": "You are a cybersecurity expert assistant."
            },
            {
                "role": "user",
                "content": "Explain how a DDoS attack works in simple terms."
            }
        ],
        temperature=0.7,
        max_tokens=300
    )
    
    print(f"\nModel Used: {response.model}")
    print(f"Response:\n{response.choices[0].message.content}\n")


def example_code_review():
    """Example: Use gpt-oss for code review"""
    print("\n" + "="*60)
    print("Example 3: Code Review with gpt-oss")
    print("="*60)
    
    code_to_review = """
def authenticate_user(username, password):
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    result = db.execute(query)
    return result
"""
    
    response = client.chat.completions.create(
        model="gpt-oss",
        messages=[
            {
                "role": "system",
                "content": "You are a security-focused code reviewer."
            },
            {
                "role": "user",
                "content": f"Review this code for security vulnerabilities:\n\n{code_to_review}"
            }
        ],
        temperature=0.5,
        max_tokens=500
    )
    
    print(f"\nModel Used: {response.model}")
    print(f"Code Review:\n{response.choices[0].message.content}\n")


def example_conversation():
    """Example: Multi-turn conversation"""
    print("\n" + "="*60)
    print("Example 4: Multi-turn Conversation")
    print("="*60)
    
    messages = [
        {
            "role": "system",
            "content": "You are a helpful cybersecurity assistant."
        },
        {
            "role": "user",
            "content": "What is a zero-day vulnerability?"
        }
    ]
    
    # First turn
    response = client.chat.completions.create(
        model="auto",
        messages=messages,
        temperature=0.7,
        max_tokens=200
    )
    
    print("\nUser: What is a zero-day vulnerability?")
    print(f"Assistant: {response.choices[0].message.content}\n")
    
    # Add assistant's response to conversation
    messages.append({
        "role": "assistant",
        "content": response.choices[0].message.content
    })
    
    # Second turn
    messages.append({
        "role": "user",
        "content": "How can organizations protect against them?"
    })
    
    response = client.chat.completions.create(
        model="auto",
        messages=messages,
        temperature=0.7,
        max_tokens=300
    )
    
    print("User: How can organizations protect against them?")
    print(f"Assistant: {response.choices[0].message.content}\n")


def example_list_models():
    """Example: List all available models"""
    print("\n" + "="*60)
    print("Example 5: List Available Models")
    print("="*60)
    
    models = client.models.list()
    
    print("\nAvailable models:")
    for model in models.data:
        print(f"  - {model.id} (owned by: {model.owned_by})")


def example_streaming():
    """Example: Streaming response (if supported)"""
    print("\n" + "="*60)
    print("Example 6: Streaming Response")
    print("="*60)
    
    print("\nStreaming response:")
    print("Assistant: ", end="", flush=True)
    
    try:
        stream = client.chat.completions.create(
            model="qwen3-8b",
            messages=[
                {
                    "role": "user",
                    "content": "List 3 common firewall rules."
                }
            ],
            temperature=0.7,
            max_tokens=200,
            stream=True
        )
        
        for chunk in stream:
            if chunk.choices[0].delta.content is not None:
                print(chunk.choices[0].delta.content, end="", flush=True)
        
        print("\n")
    except Exception as e:
        print(f"\nNote: Streaming not yet implemented: {e}\n")


def example_with_parameters():
    """Example: Using various parameters"""
    print("\n" + "="*60)
    print("Example 7: Custom Parameters")
    print("="*60)
    
    response = client.chat.completions.create(
        model="qwen3-8b",
        messages=[
            {
                "role": "user",
                "content": "Write a regex pattern to validate email addresses."
            }
        ],
        temperature=0.3,      # Lower temperature for more focused output
        max_tokens=150,       # Limit response length
        top_p=0.9,           # Nucleus sampling
        frequency_penalty=0.0,
        presence_penalty=0.0
    )
    
    print(f"\nModel: {response.model}")
    print(f"Temperature: 0.3 (more focused)")
    print(f"Response:\n{response.choices[0].message.content}\n")


if __name__ == "__main__":
    print("="*60)
    print("LLM Gateway - OpenAI Client Examples")
    print("Cyber Security Product Company")
    print("="*60)
    print("\nMake sure the server is running: python main.py\n")
    
    try:
        # Run all examples
        example_auto_routing()
        example_specific_model()
        example_code_review()
        example_conversation()
        example_list_models()
        example_streaming()
        example_with_parameters()
        
        print("\n" + "="*60)
        print("All examples completed successfully!")
        print("="*60)
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nMake sure:")
        print("1. The server is running (python main.py)")
        print("2. The server is accessible at http://localhost:8000")
        print("3. You have the openai package installed (pip install openai)")

