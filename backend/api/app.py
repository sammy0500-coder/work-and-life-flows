"""FastAPI application for Work and Life Flows."""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.routers import workflows, nodes, executions, integrations, templates


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Initialize database
    from models.db import init_db
    await init_db()
    yield
    # Shutdown


app = FastAPI(
    title="Work and Life Flows",
    description="Visual workflow builder with LLM and MAS integrations",
    version="0.1.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(workflows.router, prefix="/api/workflows", tags=["workflows"])
app.include_router(nodes.router, prefix="/api/nodes", tags=["nodes"])
app.include_router(executions.router, prefix="/api/executions", tags=["executions"])
app.include_router(integrations.router, prefix="/api/integrations", tags=["integrations"])
app.include_router(templates.router, prefix="/api/templates", tags=["templates"])


@app.get("/health")
async def health():
    return {"status": "ok"}
