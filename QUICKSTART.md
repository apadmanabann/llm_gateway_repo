# Quick Start Guide

## ⚡ Get Started in 3 Steps

### 1️⃣ Install

```bash
pip install -e .
```

### 2️⃣ Start Server

```bash
python run.py start
# or
python scripts/start.py
```

### 3️⃣ Use the API

```python
from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:8000/v1",
    api_key="123"
)

response = client.chat.completions.create(
    model="auto",
    messages=[{"role": "user", "content": "Hello!"}]
)

print(response.choices[0].message.content)
```

## 📍 Key Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/v1/chat/completions` | POST | Chat with AI (OpenAI-compatible) |
| `/v1/models` | GET | List available models |
| `/health` | GET | Check server status |
| `/docs` | GET | API documentation |

## 🎯 Available Models

Use these model names in your requests:

- `auto` - Smart routing (recommended)
- `qwen3-8b` - Primary model
- `gpt-oss` - Coding & technical
- `llama3-vision` - Image analysis

## 🧪 Test It

```bash
# Run tests
python tests/test_gateway_api.py

# Try examples
python examples/use_with_openai_client.py
```

## 🔗 Quick Links

- **API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health
- **Full README**: [README.md](README.md)

## 💡 Example Request with cURL

```bash
curl -X POST http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer 123" \
  -d '{
    "model": "auto",
    "messages": [
      {"role": "user", "content": "What is SQL injection?"}
    ]
  }'
```

## 🎨 Project Structure

```
llm_gateway/
├── scripts/start.py              # Start here
├── src/gateway_server.py         # Main application
├── config/models.yaml            # Model config
├── examples/                     # Usage examples
└── tests/                        # Tests
```

## 🆘 Troubleshooting

**Server won't start?**
```bash
pip install litellm fastapi uvicorn pydantic
```

**Port already in use?**
- Edit `src/gateway_server.py` and change port from 8000 to another

**Need help?**
- Check full docs: `README.md`
- View API docs: http://localhost:8000/docs

---

That's it! You're ready to go! 🚀

