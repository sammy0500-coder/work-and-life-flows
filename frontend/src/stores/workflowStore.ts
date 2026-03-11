import { create } from 'zustand'
import { Node, Edge } from '@xyflow/react'

interface Workflow {
  id: string
  name: string
  description?: string
  nodes: Node[]
  edges: Edge[]
}

interface WorkflowState {
  currentWorkflow: Workflow | null
  workflows: Workflow[]
  isLoading: boolean
  error: string | null

  // Actions
  setCurrentWorkflow: (workflow: Workflow | null) => void
  saveWorkflow: (nodes: Node[], edges: Edge[]) => Promise<void>
  loadWorkflows: () => Promise<void>
  createWorkflow: (name: string, description?: string) => Promise<Workflow>
  deleteWorkflow: (id: string) => Promise<void>
  runWorkflow: (id: string, inputData?: Record<string, unknown>) => Promise<void>
}

const API_BASE = '/api'

export const useWorkflowStore = create<WorkflowState>((set, get) => ({
  currentWorkflow: null,
  workflows: [],
  isLoading: false,
  error: null,

  setCurrentWorkflow: (workflow) => set({ currentWorkflow: workflow }),

  saveWorkflow: async (nodes, edges) => {
    const { currentWorkflow } = get()
    if (!currentWorkflow) return

    set({ isLoading: true, error: null })

    try {
      const response = await fetch(`${API_BASE}/workflows/${currentWorkflow.id}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ nodes, edges }),
      })

      if (!response.ok) throw new Error('Failed to save workflow')

      const updated = await response.json()
      set({ currentWorkflow: updated })
    } catch (error) {
      set({ error: (error as Error).message })
    } finally {
      set({ isLoading: false })
    }
  },

  loadWorkflows: async () => {
    set({ isLoading: true, error: null })

    try {
      const response = await fetch(`${API_BASE}/workflows`)
      if (!response.ok) throw new Error('Failed to load workflows')

      const workflows = await response.json()
      set({ workflows })
    } catch (error) {
      set({ error: (error as Error).message })
    } finally {
      set({ isLoading: false })
    }
  },

  createWorkflow: async (name, description) => {
    set({ isLoading: true, error: null })

    try {
      const response = await fetch(`${API_BASE}/workflows`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ name, description, nodes: [], edges: [] }),
      })

      if (!response.ok) throw new Error('Failed to create workflow')

      const workflow = await response.json()
      set((state) => ({
        workflows: [...state.workflows, workflow],
        currentWorkflow: workflow,
      }))

      return workflow
    } catch (error) {
      set({ error: (error as Error).message })
      throw error
    } finally {
      set({ isLoading: false })
    }
  },

  deleteWorkflow: async (id) => {
    set({ isLoading: true, error: null })

    try {
      const response = await fetch(`${API_BASE}/workflows/${id}`, {
        method: 'DELETE',
      })

      if (!response.ok) throw new Error('Failed to delete workflow')

      set((state) => ({
        workflows: state.workflows.filter((w) => w.id !== id),
        currentWorkflow: state.currentWorkflow?.id === id ? null : state.currentWorkflow,
      }))
    } catch (error) {
      set({ error: (error as Error).message })
    } finally {
      set({ isLoading: false })
    }
  },

  runWorkflow: async (id, inputData = {}) => {
    set({ isLoading: true, error: null })

    try {
      const response = await fetch(`${API_BASE}/executions`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ workflow_id: id, input_data: inputData }),
      })

      if (!response.ok) throw new Error('Failed to run workflow')

      // TODO: Handle execution tracking
    } catch (error) {
      set({ error: (error as Error).message })
    } finally {
      set({ isLoading: false })
    }
  },
}))
