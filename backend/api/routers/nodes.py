"""Node type definitions and catalog."""

from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional

router = APIRouter()


class NodeType(BaseModel):
    id: str
    name: str
    category: str
    description: str
    inputs: list[dict]
    outputs: list[dict]
    config_schema: dict


# Built-in node types
NODE_CATALOG = [
    # Triggers
    {
        "id": "trigger_manual",
        "name": "Manual Trigger",
        "category": "triggers",
        "description": "Start workflow manually",
        "inputs": [],
        "outputs": [{"name": "output", "type": "any"}],
        "config_schema": {}
    },
    {
        "id": "trigger_schedule",
        "name": "Schedule Trigger",
        "category": "triggers",
        "description": "Start workflow on a schedule",
        "inputs": [],
        "outputs": [{"name": "output", "type": "any"}],
        "config_schema": {
            "cron": {"type": "string", "description": "Cron expression"}
        }
    },
    {
        "id": "trigger_webhook",
        "name": "Webhook Trigger",
        "category": "triggers",
        "description": "Start workflow via HTTP webhook",
        "inputs": [],
        "outputs": [{"name": "body", "type": "object"}, {"name": "headers", "type": "object"}],
        "config_schema": {}
    },

    # LLM Nodes
    {
        "id": "llm_chat",
        "name": "LLM Chat",
        "category": "ai",
        "description": "Send a prompt to an LLM",
        "inputs": [{"name": "prompt", "type": "string"}],
        "outputs": [{"name": "response", "type": "string"}],
        "config_schema": {
            "model": {"type": "string", "description": "Model identifier (e.g., gpt-4, claude-3)"},
            "system_prompt": {"type": "string", "description": "System prompt"},
            "temperature": {"type": "number", "default": 0.7}
        }
    },
    {
        "id": "llm_structured",
        "name": "LLM Structured Output",
        "category": "ai",
        "description": "Get structured JSON output from an LLM",
        "inputs": [{"name": "prompt", "type": "string"}],
        "outputs": [{"name": "data", "type": "object"}],
        "config_schema": {
            "model": {"type": "string"},
            "schema": {"type": "object", "description": "JSON schema for output"}
        }
    },

    # MAS Nodes
    {
        "id": "mas_crewai",
        "name": "CrewAI Team",
        "category": "agents",
        "description": "Execute a CrewAI crew",
        "inputs": [{"name": "task", "type": "string"}],
        "outputs": [{"name": "result", "type": "string"}],
        "config_schema": {
            "crew_config": {"type": "object", "description": "CrewAI configuration"}
        }
    },
    {
        "id": "mas_autogen",
        "name": "AutoGen Agents",
        "category": "agents",
        "description": "Execute AutoGen multi-agent conversation",
        "inputs": [{"name": "task", "type": "string"}],
        "outputs": [{"name": "result", "type": "string"}],
        "config_schema": {
            "agents": {"type": "array", "description": "Agent configurations"}
        }
    },
    {
        "id": "mas_langgraph",
        "name": "LangGraph Flow",
        "category": "agents",
        "description": "Execute a LangGraph workflow",
        "inputs": [{"name": "input", "type": "any"}],
        "outputs": [{"name": "output", "type": "any"}],
        "config_schema": {
            "graph_config": {"type": "object"}
        }
    },

    # Logic Nodes
    {
        "id": "logic_condition",
        "name": "Condition",
        "category": "logic",
        "description": "Branch based on a condition",
        "inputs": [{"name": "input", "type": "any"}],
        "outputs": [{"name": "true", "type": "any"}, {"name": "false", "type": "any"}],
        "config_schema": {
            "condition": {"type": "string", "description": "JavaScript expression"}
        }
    },
    {
        "id": "logic_loop",
        "name": "Loop",
        "category": "logic",
        "description": "Iterate over an array",
        "inputs": [{"name": "items", "type": "array"}],
        "outputs": [{"name": "item", "type": "any"}, {"name": "done", "type": "array"}],
        "config_schema": {}
    },
    {
        "id": "logic_merge",
        "name": "Merge",
        "category": "logic",
        "description": "Merge multiple inputs",
        "inputs": [{"name": "input1", "type": "any"}, {"name": "input2", "type": "any"}],
        "outputs": [{"name": "output", "type": "object"}],
        "config_schema": {}
    },

    # Data Nodes
    {
        "id": "data_http",
        "name": "HTTP Request",
        "category": "data",
        "description": "Make an HTTP request",
        "inputs": [{"name": "body", "type": "any"}],
        "outputs": [{"name": "response", "type": "object"}],
        "config_schema": {
            "url": {"type": "string"},
            "method": {"type": "string", "enum": ["GET", "POST", "PUT", "DELETE"]},
            "headers": {"type": "object"}
        }
    },
    {
        "id": "data_transform",
        "name": "Transform",
        "category": "data",
        "description": "Transform data with JavaScript",
        "inputs": [{"name": "input", "type": "any"}],
        "outputs": [{"name": "output", "type": "any"}],
        "config_schema": {
            "code": {"type": "string", "description": "JavaScript transformation code"}
        }
    },

    # Output Nodes
    {
        "id": "output_email",
        "name": "Send Email",
        "category": "outputs",
        "description": "Send an email",
        "inputs": [{"name": "content", "type": "string"}],
        "outputs": [{"name": "sent", "type": "boolean"}],
        "config_schema": {
            "to": {"type": "string"},
            "subject": {"type": "string"}
        }
    },
    {
        "id": "output_slack",
        "name": "Send Slack Message",
        "category": "outputs",
        "description": "Send a message to Slack",
        "inputs": [{"name": "message", "type": "string"}],
        "outputs": [{"name": "sent", "type": "boolean"}],
        "config_schema": {
            "channel": {"type": "string"}
        }
    }
]


@router.get("")
async def list_node_types():
    """List all available node types."""
    return NODE_CATALOG


@router.get("/categories")
async def list_categories():
    """List node categories."""
    categories = {}
    for node in NODE_CATALOG:
        cat = node["category"]
        if cat not in categories:
            categories[cat] = []
        categories[cat].append(node)
    return categories


@router.get("/{node_id}")
async def get_node_type(node_id: str):
    """Get a specific node type."""
    for node in NODE_CATALOG:
        if node["id"] == node_id:
            return node
    return {"error": "Node type not found"}
