# LLM Gateway - Cyber Security Product Company

OpenAI-Compatible API Gateway with intelligent routing for cyber security operations.

## 📁 Project Structure

```
llm_gateway/
├── README.md                          # This file
├── pyproject.toml                     # Project dependencies
├── config/
│   └── models.yaml                    # Model configuration
├── src/
│   ├── __init__.py
│   └── gateway_server.py             # Main FastAPI application
├── examples/
│   ├── __init__.py
│   └── use_with_openai_client.py     # OpenAI client examples
├── tests/
│   ├── __init__.py
│   └── test_gateway_api.py           # API test suite
└── scripts/
    └── start.py                       # Server startup script
```

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -e .
```

### 2. Start the Server

```bash
# Using the master control script (easiest)
python run.py start

# Or using the startup script directly
python scripts/start.py

# Or run the server directly
python src/gateway_server.py
```

The server will be available at `http://localhost:8000`

### 3. Test the API

```bash
# Run test suite (using master script)
python run.py test

# Or run tests directly
python scripts/run_tests.py
python tests/test_gateway_api.py

# Try OpenAI client examples (using master script)
python run.py examples

# Or run examples directly
python scripts/run_examples.py
python examples/use_with_openai_client.py
```

### Master Control Script

The `run.py` script provides easy access to all common tasks:

```bash
python run.py start      # Start the server
python run.py test       # Run tests
python run.py examples   # Run examples
python run.py help       # Show help
```

## 🎯 Features

- **OpenAI-Compatible API**: Drop-in replacement for OpenAI's API
- **Intelligent Routing**: Automatic model selection based on request content
- **Multi-Model Support**: qwen3-8b, gpt-oss, and llama3-vision models
- **Cyber Security Focused**: Optimized categories for security operations
- **Vision Support**: Automatic detection and routing of image-based requests

## 📋 Available Models

| Model | Purpose | Use Case |
|-------|---------|----------|
| `qwen3-8b` | Primary model | General operations, security analysis, threat detection |
| `gpt-oss` | Alternative model | Code review, technical documentation, compliance |
| `llama3-vision` | Vision model | Image analysis, diagram interpretation |
| `auto` | Smart routing | Automatic model selection based on content |

## 🔧 Configuration

### Backend API Configuration

Model configurations are stored in `config/models.yaml`:

```yaml
model_list:
  - model_name: qwen3-8b
    litellm_params:
      model: 'openai/qwen3:8b'
      api_base: https://dev-ai.xxx.net/ollama/v1/chat/completions
      api_key: "123"
  
  - model_name: gpt-oss
    litellm_params:
      model: 'openai/gpt-oss'
      api_base: https://dev-ai.xxx.net/ollama/v1/chat/completions
      api_key: "123"
  
  - model_name: llama3-vision
    litellm_params:
      model: 'openai/llama3.1:8b'
      api_base: https://dev-ai.xxx.net/ollama/v1/chat/completions
      api_key: "123"
```

## 📡 API Endpoints

### OpenAI-Compatible Endpoints

#### Chat Completions
```
POST /v1/chat/completions
```

**Request Example:**
```json
{
  "model": "auto",
  "messages": [
    {
      "role": "user",
      "content": "What are common SQL injection attack vectors?"
    }
  ],
  "temperature": 0.7,
  "max_tokens": 500
}
```

**Response Example:**
```json
{
  "id": "chatcmpl-abc123...",
  "object": "chat.completion",
  "created": 1234567890,
  "model": "qwen3-8b",
  "choices": [
    {
      "index": 0,
      "message": {
        "role": "assistant",
        "content": "SQL injection is a code injection technique..."
      },
      "finish_reason": "stop"
    }
  ],
  "usage": {
    "prompt_tokens": 15,
    "completion_tokens": 120,
    "total_tokens": 135
  }
}
```

#### List Models
```
GET /v1/models
```

### Additional Endpoints

- `GET /health` - Health check
- `GET /models` - List models with categories
- `POST /chat` - Custom chat endpoint
- `POST /chat/direct` - Direct model selection

## 💻 Usage Examples

### With OpenAI Python Client

```python
from openai import OpenAI

# Configure client to use your gateway
client = OpenAI(
    base_url="http://localhost:8000/v1",
    api_key="123"
)

# Automatic routing (recommended)
response = client.chat.completions.create(
    model="auto",
    messages=[
        {"role": "user", "content": "Analyze this security threat"}
    ]
)
print(response.choices[0].message.content)

# Direct model selection
response = client.chat.completions.create(
    model="qwen3-8b",
    messages=[
        {"role": "user", "content": "Explain threat detection techniques"}
    ],
    temperature=0.7,
    max_tokens=500
)

# List available models
models = client.models.list()
for model in models.data:
    print(f"- {model.id}")
```

### With cURL

```bash
# Chat completion with automatic routing
curl -X POST http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer 123" \
  -d '{
    "model": "auto",
    "messages": [
      {"role": "user", "content": "What are common SQL injection techniques?"}
    ],
    "temperature": 0.7,
    "max_tokens": 500
  }'

# List models
curl http://localhost:8000/v1/models
```

### With Python Requests

```python
import requests

response = requests.post(
    "http://localhost:8000/v1/chat/completions",
    headers={
        "Content-Type": "application/json",
        "Authorization": "Bearer 123"
    },
    json={
        "model": "auto",
        "messages": [
            {"role": "user", "content": "What are XSS attack patterns?"}
        ],
        "temperature": 0.7,
        "max_tokens": 500
    }
)

result = response.json()
print(result['choices'][0]['message']['content'])
```

## 🎯 Smart Routing Categories

When using `model: "auto"`, requests are automatically routed based on content:

| Category | Model | Description |
|----------|-------|-------------|
| `general` | qwen3-8b | General queries and analysis |
| `coding` | gpt-oss | Code review, vulnerability analysis |
| `security_analysis` | qwen3-8b | Security threat analysis |
| `technical` | gpt-oss | Technical documentation, reports |
| `vision` | llama3-vision | Image analysis (auto-detected) |
| `threat_detection` | qwen3-8b | Threat detection, pattern analysis |
| `compliance` | gpt-oss | Compliance checks, policy analysis |
| `incident_response` | qwen3-8b | Incident response analysis |

## 🧪 Testing

### Run Test Suite

```bash
# Make sure server is running
python scripts/start.py

# In another terminal, run tests
python tests/test_gateway_api.py
```

### Run Examples

```bash
# OpenAI client examples
python examples/use_with_openai_client.py
```

## 🔌 Integration with Existing Tools

This gateway can be used with any tool that supports OpenAI's API:

- **LangChain**: Set `openai_api_base="http://localhost:8000/v1"`
- **LlamaIndex**: Configure custom OpenAI endpoint
- **AutoGPT**: Use as OpenAI API replacement
- **ChatGPT Plugins**: Point to your gateway
- **VS Code Extensions**: Configure custom OpenAI endpoint

## 🔒 Security Notes

- API key authentication via `Authorization` header
- All requests routed through controlled endpoint
- Models isolated and monitored individually
- Perfect for corporate environments requiring centralized LLM access

## 📊 API Documentation

Once the server is running, visit:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## 🛠️ Development

### Project Structure

```
llm_gateway/
├── config/           # Configuration files
│   └── models.yaml   # Model definitions
├── src/              # Source code
│   └── gateway_server.py
├── examples/         # Usage examples
├── tests/            # Test suite
└── scripts/          # Utility scripts
```

### Adding New Models

1. Update `config/models.yaml`:
```yaml
- model_name: new-model
  litellm_params:
    model: 'openai/new-model'
    api_base: https://dev-ai.xxx.net/ollama/v1/chat/completions
    api_key: "123"
```

2. Update `_MODEL_CONFIG` in `src/gateway_server.py`
3. Add to `CATEGORIES` mapping if needed

### Running in Production

```bash
# With uvicorn directly
uvicorn src.gateway_server:app --host 0.0.0.0 --port 8000 --workers 4

# With gunicorn (recommended for production)
gunicorn src.gateway_server:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

## 📝 Environment Variables

You can configure the following environment variables:

```bash
# Server configuration
GATEWAY_HOST=0.0.0.0
GATEWAY_PORT=8000

# Model API configuration (optional, can override config file)
MODEL_API_BASE=https://dev-ai.xxx.net/ollama/v1/chat/completions
MODEL_API_KEY=123
```

## 🤝 Contributing

For internal use - Cyber Security Product Company

## 📄 License

Internal use - Cyber Security Product Company

---

## 🆘 Troubleshooting

### Server won't start

1. Check if dependencies are installed: `pip install -e .`
2. Verify port 8000 is available
3. Check configuration file exists: `config/models.yaml`

### Connection errors

1. Verify backend API is accessible: `https://dev-ai.xxx.net/ollama/v1/chat/completions`
2. Check API key is correct
3. Test with direct model calls first

### Import errors

1. Ensure you're in the project root directory
2. Reinstall dependencies: `pip install -e .`
3. Check Python version: `python --version` (requires >=3.11)

## 📞 Support

For issues or questions, contact the development team.

**Quick Reference:**
- Start server: `python scripts/start.py`
- Run tests: `python tests/test_gateway_api.py`
- Examples: `python examples/use_with_openai_client.py`
- API docs: `http://localhost:8000/docs`
