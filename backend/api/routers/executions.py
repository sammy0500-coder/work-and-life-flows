"""Workflow execution engine."""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, Any
from datetime import datetime
from enum import Enum
import uuid

router = APIRouter()


class ExecutionStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class ExecutionCreate(BaseModel):
    workflow_id: str
    input_data: Optional[dict] = None


class NodeExecution(BaseModel):
    node_id: str
    status: ExecutionStatus
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    input_data: Optional[dict] = None
    output_data: Optional[dict] = None
    error: Optional[str] = None


# In-memory execution store
executions_db: dict[str, dict] = {}


@router.post("")
async def start_execution(execution: ExecutionCreate):
    """Start a new workflow execution."""
    from api.routers.workflows import workflows_db

    if execution.workflow_id not in workflows_db:
        raise HTTPException(status_code=404, detail="Workflow not found")

    execution_id = str(uuid.uuid4())
    now = datetime.utcnow()

    executions_db[execution_id] = {
        "id": execution_id,
        "workflow_id": execution.workflow_id,
        "status": ExecutionStatus.PENDING,
        "input_data": execution.input_data or {},
        "output_data": None,
        "node_executions": [],
        "started_at": now,
        "completed_at": None,
        "error": None
    }

    # TODO: Actually execute the workflow (async task)
    # For now, just mark as running
    executions_db[execution_id]["status"] = ExecutionStatus.RUNNING

    return executions_db[execution_id]


@router.get("")
async def list_executions(workflow_id: Optional[str] = None, limit: int = 50):
    """List workflow executions."""
    results = list(executions_db.values())

    if workflow_id:
        results = [e for e in results if e["workflow_id"] == workflow_id]

    # Sort by started_at descending
    results.sort(key=lambda x: x["started_at"], reverse=True)

    return results[:limit]


@router.get("/{execution_id}")
async def get_execution(execution_id: str):
    """Get execution details."""
    if execution_id not in executions_db:
        raise HTTPException(status_code=404, detail="Execution not found")
    return executions_db[execution_id]


@router.post("/{execution_id}/cancel")
async def cancel_execution(execution_id: str):
    """Cancel a running execution."""
    if execution_id not in executions_db:
        raise HTTPException(status_code=404, detail="Execution not found")

    execution = executions_db[execution_id]
    if execution["status"] not in [ExecutionStatus.PENDING, ExecutionStatus.RUNNING]:
        raise HTTPException(status_code=400, detail="Cannot cancel completed execution")

    execution["status"] = ExecutionStatus.CANCELLED
    execution["completed_at"] = datetime.utcnow()

    return execution


@router.get("/{execution_id}/logs")
async def get_execution_logs(execution_id: str):
    """Get execution logs for each node."""
    if execution_id not in executions_db:
        raise HTTPException(status_code=404, detail="Execution not found")

    return executions_db[execution_id].get("node_executions", [])
