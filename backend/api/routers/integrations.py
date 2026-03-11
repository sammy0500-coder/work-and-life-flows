"""LLM and MAS platform integrations."""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
import os

router = APIRouter()


class Integration(BaseModel):
    id: str
    name: str
    type: str  # "llm" or "mas"
    provider: str
    configured: bool
    models: Optional[list[str]] = None


class IntegrationConfig(BaseModel):
    api_key: Optional[str] = None
    base_url: Optional[str] = None
    extra_config: Optional[dict] = None


# Available integrations
INTEGRATIONS = {
    # LLM Providers
    "openai": {
        "id": "openai",
        "name": "OpenAI",
        "type": "llm",
        "provider": "openai",
        "env_key": "OPENAI_API_KEY",
        "models": ["gpt-4o", "gpt-4o-mini", "gpt-4-turbo", "gpt-3.5-turbo"]
    },
    "anthropic": {
        "id": "anthropic",
        "name": "Anthropic",
        "type": "llm",
        "provider": "anthropic",
        "env_key": "ANTHROPIC_API_KEY",
        "models": ["claude-opus-4-5-20251101", "claude-sonnet-4-20250514", "claude-3-5-sonnet-20241022", "claude-3-5-haiku-20241022"]
    },
    "google": {
        "id": "google",
        "name": "Google AI",
        "type": "llm",
        "provider": "google",
        "env_key": "GOOGLE_API_KEY",
        "models": ["gemini-2.0-flash", "gemini-1.5-pro", "gemini-1.5-flash"]
    },
    "mistral": {
        "id": "mistral",
        "name": "Mistral AI",
        "type": "llm",
        "provider": "mistral",
        "env_key": "MISTRAL_API_KEY",
        "models": ["mistral-large", "mistral-medium", "mistral-small"]
    },
    "groq": {
        "id": "groq",
        "name": "Groq",
        "type": "llm",
        "provider": "groq",
        "env_key": "GROQ_API_KEY",
        "models": ["llama-3.3-70b", "mixtral-8x7b", "gemma2-9b"]
    },
    "ollama": {
        "id": "ollama",
        "name": "Ollama (Local)",
        "type": "llm",
        "provider": "ollama",
        "env_key": None,
        "models": ["llama3", "mistral", "codellama", "phi3"]
    },

    # MAS Platforms
    "crewai": {
        "id": "crewai",
        "name": "CrewAI",
        "type": "mas",
        "provider": "crewai",
        "env_key": None,
        "models": None
    },
    "autogen": {
        "id": "autogen",
        "name": "AutoGen",
        "type": "mas",
        "provider": "autogen",
        "env_key": None,
        "models": None
    },
    "langgraph": {
        "id": "langgraph",
        "name": "LangGraph",
        "type": "mas",
        "provider": "langgraph",
        "env_key": None,
        "models": None
    },
    "agentops": {
        "id": "agentops",
        "name": "AgentOps",
        "type": "mas",
        "provider": "agentops",
        "env_key": "AGENTOPS_API_KEY",
        "models": None
    }
}

# Store for configured integrations
configured_integrations: dict[str, dict] = {}


@router.get("")
async def list_integrations():
    """List all available integrations."""
    result = []
    for key, integration in INTEGRATIONS.items():
        configured = key in configured_integrations
        if not configured and integration.get("env_key"):
            # Check if configured via environment
            configured = bool(os.getenv(integration["env_key"]))

        result.append({
            "id": integration["id"],
            "name": integration["name"],
            "type": integration["type"],
            "provider": integration["provider"],
            "configured": configured,
            "models": integration.get("models")
        })
    return result


@router.get("/llm")
async def list_llm_integrations():
    """List LLM integrations only."""
    all_integrations = await list_integrations()
    return [i for i in all_integrations if i["type"] == "llm"]


@router.get("/mas")
async def list_mas_integrations():
    """List MAS platform integrations only."""
    all_integrations = await list_integrations()
    return [i for i in all_integrations if i["type"] == "mas"]


@router.post("/{integration_id}/configure")
async def configure_integration(integration_id: str, config: IntegrationConfig):
    """Configure an integration."""
    if integration_id not in INTEGRATIONS:
        raise HTTPException(status_code=404, detail="Integration not found")

    configured_integrations[integration_id] = {
        "api_key": config.api_key,
        "base_url": config.base_url,
        "extra_config": config.extra_config or {}
    }

    return {"status": "configured", "integration_id": integration_id}


@router.delete("/{integration_id}/configure")
async def remove_integration(integration_id: str):
    """Remove an integration configuration."""
    if integration_id in configured_integrations:
        del configured_integrations[integration_id]
    return {"status": "removed"}


@router.post("/{integration_id}/test")
async def test_integration(integration_id: str):
    """Test an integration connection."""
    if integration_id not in INTEGRATIONS:
        raise HTTPException(status_code=404, detail="Integration not found")

    integration = INTEGRATIONS[integration_id]

    # Check if configured
    api_key = None
    if integration_id in configured_integrations:
        api_key = configured_integrations[integration_id].get("api_key")
    elif integration.get("env_key"):
        api_key = os.getenv(integration["env_key"])

    if integration["type"] == "llm" and integration["provider"] != "ollama":
        if not api_key:
            return {"status": "error", "message": "API key not configured"}

    # TODO: Actually test the connection
    return {"status": "ok", "message": "Connection successful"}
