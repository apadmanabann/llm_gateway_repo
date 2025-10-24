# Project Structure

## 📁 Directory Layout

```
llm_gateway/
│
├── 📄 README.md                      # Main documentation
├── 📄 QUICKSTART.md                  # Quick start guide
├── 📄 STRUCTURE.md                   # This file
├── 📄 pyproject.toml                 # Project metadata & dependencies
├── 📄 .gitignore                     # Git ignore rules
│
├── 📁 config/                        # Configuration files
│   └── models.yaml                   # LLM model configurations
│
├── 📁 src/                          # Source code
│   ├── __init__.py                  # Package initialization
│   └── gateway_server.py            # Main FastAPI application
│
├── 📁 examples/                     # Usage examples
│   ├── __init__.py
│   └── use_with_openai_client.py   # OpenAI client examples
│
├── 📁 tests/                        # Test suite
│   ├── __init__.py
│   └── test_gateway_api.py         # API integration tests
│
└── 📁 scripts/                      # Utility scripts
    └── start.py                     # Server startup script
```

## 📝 File Descriptions

### Root Files

| File | Purpose |
|------|---------|
| `README.md` | Comprehensive project documentation |
| `QUICKSTART.md` | Quick start guide for new users |
| `STRUCTURE.md` | Project structure documentation |
| `pyproject.toml` | Python project configuration and dependencies |
| `.gitignore` | Git ignore patterns |

### config/

**models.yaml**
- LiteLLM model configurations
- Defines available models: qwen3-8b, gpt-oss, llama3-vision
- Contains API endpoints and authentication

### src/

**gateway_server.py**
- Main FastAPI application
- OpenAI-compatible API endpoints
- Smart routing logic
- Model management
- Request/response handling

**__init__.py**
- Package metadata
- Version information

### examples/

**use_with_openai_client.py**
- Demonstrates using the gateway with OpenAI Python client
- 7 practical examples:
  1. Automatic routing
  2. Direct model selection
  3. Code review
  4. Multi-turn conversation
  5. List models
  6. Streaming (if supported)
  7. Custom parameters

### tests/

**test_gateway_api.py**
- Comprehensive API test suite
- Tests OpenAI-compatible endpoints
- Tests custom endpoints
- Validates routing logic

### scripts/

**start.py**
- Server startup script
- Dependency checking
- Configuration validation
- Server initialization

## 🔄 Data Flow

```
User Request
    ↓
OpenAI Client / cURL / HTTP Request
    ↓
FastAPI Gateway (src/gateway_server.py)
    ↓
Smart Router (if model="auto")
    ↓
Model Selection (qwen3-8b / gpt-oss / llama3-vision)
    ↓
Backend API (https://dev-ai.xxx.net/ollama/v1/chat/completions)
    ↓
Response Processing
    ↓
OpenAI-Compatible Response
    ↓
User
```

## 🎯 Entry Points

### For Users

1. **Start Server**: `python scripts/start.py`
2. **Run Tests**: `python tests/test_gateway_api.py`
3. **Try Examples**: `python examples/use_with_openai_client.py`

### For Developers

1. **Main App**: `src/gateway_server.py`
2. **Config**: `config/models.yaml`
3. **Dependencies**: `pyproject.toml`

## 🔧 Configuration Hierarchy

```
Environment Variables (highest priority)
    ↓
config/models.yaml
    ↓
src/gateway_server.py (hardcoded defaults, lowest priority)
```

## 📦 Dependencies

### Production

- `litellm` - LLM integration library
- `fastapi` - Web framework
- `uvicorn` - ASGI server
- `pydantic` - Data validation
- `python-multipart` - Form data support
- `requests` - HTTP client

### Development

- `pytest` - Testing framework
- `pytest-asyncio` - Async test support
- `httpx` - Async HTTP client

## 🚀 Deployment Structure

### Development
```bash
python scripts/start.py
# Runs on http://localhost:8000
```

### Production
```bash
uvicorn src.gateway_server:app --host 0.0.0.0 --port 8000 --workers 4
# Or with gunicorn:
gunicorn src.gateway_server:app -w 4 -k uvicorn.workers.UvicornWorker
```

## 🔐 Security Considerations

### Files to Protect
- `config/models.yaml` - Contains API keys
- `.env` - Environment variables (if used)

### Not to Commit
- `.env`
- `*.log`
- `__pycache__/`
- `.pytest_cache/`

## 📊 API Structure

### OpenAI-Compatible Endpoints
```
/v1/chat/completions (POST)
/v1/models (GET)
```

### Custom Endpoints
```
/health (GET)
/models (GET)
/chat (POST)
/chat/direct (POST)
```

### Documentation
```
/docs (Swagger UI)
/redoc (ReDoc)
```

## 🎨 Code Organization

### src/gateway_server.py Structure

```python
# Imports
# FastAPI app initialization
# Configuration (_MODEL_CONFIG)
# Helper functions (gateway_completion, categorize_request, etc.)
# Request/Response models (Pydantic)
# Category mappings (CATEGORIES)
# OpenAI-compatible endpoints
# Custom endpoints
# Health/status endpoints
# Server startup
```

## 📈 Extension Points

### Adding New Models
1. Update `config/models.yaml`
2. Add to `_MODEL_CONFIG` in `src/gateway_server.py`
3. Update `CATEGORIES` if needed

### Adding New Endpoints
1. Add route decorator to `src/gateway_server.py`
2. Define request/response models
3. Implement logic
4. Update documentation

### Adding New Tests
1. Add test functions to `tests/test_gateway_api.py`
2. Follow existing patterns
3. Run: `python tests/test_gateway_api.py`

### Adding New Examples
1. Create new file in `examples/`
2. Import and configure client
3. Add to `examples/__init__.py`

## 🗂️ File Naming Conventions

- **Directories**: lowercase, underscores (e.g., `src/`, `config/`)
- **Python files**: lowercase, underscores (e.g., `gateway_server.py`)
- **Config files**: lowercase, underscores (e.g., `models.yaml`)
- **Documentation**: UPPERCASE (e.g., `README.md`, `QUICKSTART.md`)

## 💡 Best Practices

### Code Organization
- Keep related functionality together
- Use meaningful names
- Add docstrings to functions
- Type hints for clarity

### Configuration
- Sensitive data in environment variables
- Defaults in code
- User overrides in config files

### Testing
- Test each endpoint
- Test error conditions
- Test edge cases
- Keep tests independent

## 🔄 Version History

- **v1.0.0** - Initial organized structure
  - Separated concerns into directories
  - Added comprehensive documentation
  - OpenAI-compatible API
  - Smart routing system

---

This structure promotes:
- ✅ Clean separation of concerns
- ✅ Easy maintenance
- ✅ Clear entry points
- ✅ Scalable architecture
- ✅ Good documentation

