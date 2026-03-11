# Work and Life Flows

Visual workflow builder for enterprise and personal automation with LLM and Multi-Agent System (MAS) integrations.

## Features

- **Visual Builder** - Drag-and-drop node-based workflow editor
- **Automation Engine** - Event-driven workflow execution
- **LLM Integrations** - Connect to OpenAI, Anthropic, Google, Mistral, local models
- **MAS Platforms** - Integrate with CrewAI, AutoGen, LangGraph, custom agents
- **Templates** - Pre-built workflows for common tasks
- **Scheduling** - Cron-based and event-triggered execution

## Tech Stack

- **Frontend:** React + TypeScript, React Flow (node editor), Zustand (state)
- **Backend:** Python FastAPI, SQLite/PostgreSQL, Celery (task queue)
- **Integrations:** LiteLLM (unified LLM API), webhook support

## Project Structure

```
├── frontend/          # React visual builder
│   ├── src/
│   │   ├── components/  # UI components
│   │   ├── hooks/       # Custom hooks
│   │   ├── stores/      # Zustand stores
│   │   └── types/       # TypeScript types
├── backend/           # FastAPI server
│   ├── api/           # API routes
│   ├── services/      # Business logic
│   └── models/        # Database models
└── docs/              # Documentation
```

## Getting Started

```bash
# Backend
cd backend
pip install -r requirements.txt
python main.py

# Frontend
cd frontend
npm install
npm run dev
```

## License

MIT
