"""Workflow CRUD operations."""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

router = APIRouter()


class WorkflowCreate(BaseModel):
    name: str
    description: Optional[str] = None
    nodes: list = []
    edges: list = []


class WorkflowUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    nodes: Optional[list] = None
    edges: Optional[list] = None


class Workflow(BaseModel):
    id: str
    name: str
    description: Optional[str]
    nodes: list
    edges: list
    created_at: datetime
    updated_at: datetime


# In-memory store for now (will move to DB)
workflows_db: dict[str, dict] = {}


@router.get("")
async def list_workflows():
    """List all workflows."""
    return list(workflows_db.values())


@router.post("")
async def create_workflow(workflow: WorkflowCreate):
    """Create a new workflow."""
    import uuid
    workflow_id = str(uuid.uuid4())
    now = datetime.utcnow()

    workflows_db[workflow_id] = {
        "id": workflow_id,
        "name": workflow.name,
        "description": workflow.description,
        "nodes": workflow.nodes,
        "edges": workflow.edges,
        "created_at": now,
        "updated_at": now
    }
    return workflows_db[workflow_id]


@router.get("/{workflow_id}")
async def get_workflow(workflow_id: str):
    """Get a workflow by ID."""
    if workflow_id not in workflows_db:
        raise HTTPException(status_code=404, detail="Workflow not found")
    return workflows_db[workflow_id]


@router.put("/{workflow_id}")
async def update_workflow(workflow_id: str, workflow: WorkflowUpdate):
    """Update a workflow."""
    if workflow_id not in workflows_db:
        raise HTTPException(status_code=404, detail="Workflow not found")

    existing = workflows_db[workflow_id]
    update_data = workflow.model_dump(exclude_unset=True)
    update_data["updated_at"] = datetime.utcnow()

    workflows_db[workflow_id] = {**existing, **update_data}
    return workflows_db[workflow_id]


@router.delete("/{workflow_id}")
async def delete_workflow(workflow_id: str):
    """Delete a workflow."""
    if workflow_id not in workflows_db:
        raise HTTPException(status_code=404, detail="Workflow not found")

    del workflows_db[workflow_id]
    return {"status": "deleted"}
