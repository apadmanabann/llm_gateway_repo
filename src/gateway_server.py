import os
import json
import asyncio
import time
import uuid
from typing import Dict, Any, Optional, List, Union
from fastapi import FastAPI, HTTPException, Header
from pydantic import BaseModel, Field
import litellm
from litellm import completion

# Initialize FastAPI app
app = FastAPI(title="LLM Gateway - Cyber Security Product Company")


# Initialize litellm with config
litellm.set_verbose = True

# Model configuration mapping for cyber security operations
_MODEL_CONFIG = {
    "qwen3-8b": {
        "model": "openai/qwen3:8b",
        "api_key": "123",
        "api_base": "https://dev-ai.xxx.net/ollama/v1/chat/completions",
    },
    "gpt-oss": {
        "model": "openai/gpt-oss",
        "api_base": "https://dev-ai.xxx.net/ollama/v1/chat/completions",
        "api_key": "123",
    },
    "llama3-vision": {
        "model": "openai/llama3.1:8b",
        "api_base": "https://dev-ai.xxx.net/ollama/v1/chat/completions",
        "api_key": "123",
    },
}


async def gateway_completion(model: str, **kwargs):
    """Async wrapper for litellm completion"""
    _config = _MODEL_CONFIG.get(model)
    if _config is None:
        raise ValueError(f"No config for custom model {model}")
    
    # Merge config with kwargs
    completion_kwargs = {**_config, **kwargs}
    
    print(f"Making request with: {completion_kwargs}")
    
    # Create a wrapper function for the executor
    def _completion_wrapper():
        return completion(**completion_kwargs)
    
    # Run the completion in a thread pool to avoid blocking
    loop = asyncio.get_event_loop()
    return await loop.run_in_executor(None, _completion_wrapper)

 
# Request/Response models
class ChatRequest(BaseModel):
    messages: list
    model: Optional[str] = None
    temperature: Optional[float] = 0.7
    max_tokens: Optional[int] = 1000
    stream: Optional[bool] = False

class ChatResponse(BaseModel):
    content: str
    model_used: str
    category: str

# OpenAI-compatible models
class OpenAIMessage(BaseModel):
    role: str
    content: Union[str, List[Dict[str, Any]]]

class OpenAIChatRequest(BaseModel):
    model: str
    messages: List[Union[Dict[str, Any], OpenAIMessage]]
    temperature: Optional[float] = 0.7
    max_tokens: Optional[int] = Field(default=1000, alias="max_tokens")
    top_p: Optional[float] = 1.0
    n: Optional[int] = 1
    stream: Optional[bool] = False
    stop: Optional[Union[str, List[str]]] = None
    presence_penalty: Optional[float] = 0.0
    frequency_penalty: Optional[float] = 0.0
    user: Optional[str] = None

class OpenAIChoice(BaseModel):
    index: int
    message: Dict[str, str]
    finish_reason: str

class OpenAIUsage(BaseModel):
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int

class OpenAIChatResponse(BaseModel):
    id: str
    object: str = "chat.completion"
    created: int
    model: str
    choices: List[OpenAIChoice]
    usage: OpenAIUsage

class OpenAIModel(BaseModel):
    id: str
    object: str = "model"
    created: int
    owned_by: str = "cyber-security-company"

class OpenAIModelList(BaseModel):
    object: str = "list"
    data: List[OpenAIModel]

# Categories & LLM Mapping for Cyber Security Operations
CATEGORIES = {
    "general": "qwen3-8b",              # General queries and analysis
    "coding": "gpt-oss",                # Code review, vulnerability analysis
    "security_analysis": "qwen3-8b",    # Security threat analysis
    "technical": "gpt-oss",             # Technical documentation, reports
    "vision": "llama3-vision",          # Image analysis, diagram interpretation
    "threat_detection": "qwen3-8b",     # Threat detection and pattern analysis
    "compliance": "gpt-oss",            # Compliance and policy checks
    "incident_response": "qwen3-8b",    # Incident response analysis
}


# Category classification prompt for cyber security context
CATEGORIZATION_PROMPT = """
You are a request classifier for a cyber security system. Analyze the incoming request and categorize it into one of these categories:

1. "general" - General questions, casual conversation, basic information
2. "coding" - Programming questions, code review, vulnerability analysis
3. "security_analysis" - Security threat analysis, risk assessment
4. "technical" - Technical documentation, system reports, architecture
5. "vision" - Image analysis, diagram interpretation, visual data processing
6. "threat_detection" - Threat detection, pattern analysis, anomaly detection
7. "compliance" - Compliance checks, policy analysis, regulatory requirements
8. "incident_response" - Incident response, forensics, breach analysis

Respond with ONLY the category name, nothing else.

Request: {request_text}
"""

async def categorize_request(request_text: str, has_images: bool = False) -> str:
    """
    Use an LLM to categorize the incoming request.
    If the request has images, automatically route to vision category.
    """
    try:
        # If request contains images, route to vision model
        if has_images:
            return "vision"
        
        # Use qwen3-8b for fast categorization
        response = await gateway_completion(
            model="qwen3-8b",
            messages=[
                {"role": "system", "content": "You are a request classifier for a cyber security system. Respond with only the category name."},
                {"role": "user", "content": CATEGORIZATION_PROMPT.format(request_text=request_text)}
            ],
            temperature=0.1,
            max_tokens=10
        )
        
        category = response.choices[0].message.content.strip().lower()
        
        # Validate category
        if category not in CATEGORIES:
            category = "general"  # Default fallback
            
        return category
        
    except Exception as e:
        print(f"Error in categorization: {e}")
        return "general"  # Default fallback

def check_for_images(messages: List[Dict]) -> bool:
    """
    Check if any message contains image data (multimodal content).
    """
    for message in messages:
        content = message.get("content", "")
        # Check if content is a list (multimodal) or contains image URLs
        if isinstance(content, list):
            for item in content:
                if isinstance(item, dict) and item.get("type") == "image_url":
                    return True
        # Check for common image-related keywords
        if isinstance(content, str) and any(keyword in content.lower() for keyword in ["image", "screenshot", "diagram", "picture", "photo"]):
            return True
    return False

async def route_to_llm(request: ChatRequest, category: str) -> ChatResponse:
    """
    Route the request to the appropriate LLM based on category.
    """
    try:
        # Get the model for this category
        model = CATEGORIES.get(category, "qwen3-8b")
        
        # Make the request to the appropriate model
        response = await gateway_completion(
            model=model,
            messages=request.messages,
            temperature=request.temperature,
            max_tokens=request.max_tokens
        )
        
        return ChatResponse(
            content=response.choices[0].message.content,
            model_used=model,
            category=category
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing request: {str(e)}")

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """
    Main endpoint that receives requests, categorizes them, and routes to appropriate LLM.
    For cyber security operations with intelligent model selection.
    """
    try:
        # Check if request contains images
        has_images = check_for_images(request.messages)
        
        # Extract the user's message for categorization
        user_message = ""
        for message in request.messages:
            if message.get("role") == "user":
                content = message.get("content", "")
                # Handle both string and multimodal content
                if isinstance(content, str):
                    user_message = content
                elif isinstance(content, list):
                    # Extract text from multimodal content
                    for item in content:
                        if isinstance(item, dict) and item.get("type") == "text":
                            user_message += item.get("text", "")
                break
        
        if not user_message and not has_images:
            raise HTTPException(status_code=400, detail="No user message found in request")
        
        # Categorize the request (will auto-route to vision if images detected)
        category = await categorize_request(user_message, has_images)
        
        # Route to appropriate LLM
        response = await route_to_llm(request, category)
        
        return response
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@app.post("/chat/direct")
async def direct_chat_endpoint(request: ChatRequest):
    """
    Direct chat endpoint that allows specifying the model directly.
    Useful for testing or when you want to bypass automatic routing.
    """
    try:
        if not request.model or request.model not in _MODEL_CONFIG:
            raise HTTPException(status_code=400, detail=f"Invalid model. Choose from: {list(_MODEL_CONFIG.keys())}")
        
        response = await gateway_completion(
            model=request.model,
            messages=request.messages,
            temperature=request.temperature,
            max_tokens=request.max_tokens
        )
        
        return {
            "content": response.choices[0].message.content,
            "model_used": request.model,
            "category": "direct"
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

# OpenAI-compatible endpoints
@app.post("/v1/chat/completions", response_model=OpenAIChatResponse)
async def openai_chat_completions(
    request: OpenAIChatRequest,
    authorization: Optional[str] = Header(None)
):
    """
    OpenAI-compatible chat completions endpoint.
    Supports automatic routing based on request content or direct model specification.
    
    Model names can be:
    - OpenAI-style: "qwen3-8b", "gpt-oss", "llama3-vision"
    - Or use "auto" for automatic routing based on content
    """
    try:
        # Convert messages to dict format if needed
        messages = []
        for msg in request.messages:
            if isinstance(msg, dict):
                messages.append(msg)
            else:
                messages.append({"role": msg.role, "content": msg.content})
        
        # Determine which model to use
        selected_model = None
        category = "direct"
        
        if request.model == "auto" or request.model not in _MODEL_CONFIG:
            # Automatic routing
            has_images = check_for_images(messages)
            user_message = ""
            for message in messages:
                if message.get("role") == "user":
                    content = message.get("content", "")
                    if isinstance(content, str):
                        user_message = content
                    elif isinstance(content, list):
                        for item in content:
                            if isinstance(item, dict) and item.get("type") == "text":
                                user_message += item.get("text", "")
                    break
            
            category = await categorize_request(user_message, has_images)
            selected_model = CATEGORIES.get(category, "qwen3-8b")
        else:
            # Direct model specification
            selected_model = request.model
        
        # Make the completion request
        response = await gateway_completion(
            model=selected_model,
            messages=messages,
            temperature=request.temperature,
            max_tokens=request.max_tokens
        )
        
        # Extract token usage if available
        usage = OpenAIUsage(
            prompt_tokens=getattr(response.usage, 'prompt_tokens', 0) if hasattr(response, 'usage') else 0,
            completion_tokens=getattr(response.usage, 'completion_tokens', 0) if hasattr(response, 'usage') else 0,
            total_tokens=getattr(response.usage, 'total_tokens', 0) if hasattr(response, 'usage') else 0
        )
        
        # Format response in OpenAI style
        openai_response = OpenAIChatResponse(
            id=f"chatcmpl-{uuid.uuid4().hex[:24]}",
            object="chat.completion",
            created=int(time.time()),
            model=selected_model,
            choices=[
                OpenAIChoice(
                    index=0,
                    message={
                        "role": "assistant",
                        "content": response.choices[0].message.content
                    },
                    finish_reason="stop"
                )
            ],
            usage=usage
        )
        
        return openai_response
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@app.get("/v1/models", response_model=OpenAIModelList)
async def openai_list_models():
    """
    OpenAI-compatible models endpoint.
    Lists all available models in OpenAI format.
    """
    models = []
    created_time = int(time.time())
    
    for model_name in _MODEL_CONFIG.keys():
        models.append(
            OpenAIModel(
                id=model_name,
                object="model",
                created=created_time,
                owned_by="cyber-security-company"
            )
        )
    
    # Add "auto" as a special model for automatic routing
    models.append(
        OpenAIModel(
            id="auto",
            object="model",
            created=created_time,
            owned_by="cyber-security-company"
        )
    )
    
    return OpenAIModelList(object="list", data=models)

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "service": "Cyber Security LLM Gateway",
        "categories": list(CATEGORIES.keys()),
        "available_models": list(_MODEL_CONFIG.keys()),
        "openai_compatible": True,
        "endpoints": {
            "openai_chat": "/v1/chat/completions",
            "openai_models": "/v1/models",
            "custom_chat": "/chat",
            "direct_chat": "/chat/direct"
        }
    }

@app.get("/models")
async def list_models():
    """List available models and their categories."""
    return {
        "categories": CATEGORIES,
        "available_models": list(_MODEL_CONFIG.keys()),
        "model_descriptions": {
            "qwen3-8b": "Primary model for general operations and security analysis",
            "gpt-oss": "Alternative model for coding and technical tasks",
            "llama3-vision": "Specialized model for vision and multimodal capabilities"
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
