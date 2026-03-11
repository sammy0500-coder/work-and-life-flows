import { useCallback, useState } from 'react'
import {
  ReactFlow,
  Controls,
  MiniMap,
  Background,
  useNodesState,
  useEdgesState,
  addEdge,
  Connection,
  BackgroundVariant,
  Panel,
} from '@xyflow/react'
import '@xyflow/react/dist/style.css'

import { NodePalette } from './components/NodePalette'
import { Toolbar } from './components/Toolbar'
import { nodeTypes } from './components/nodes'
import { useWorkflowStore } from './stores/workflowStore'

const initialNodes = [
  {
    id: '1',
    type: 'triggerNode',
    position: { x: 250, y: 50 },
    data: { label: 'Manual Trigger', nodeType: 'trigger_manual' },
  },
]

const initialEdges: never[] = []

export default function App() {
  const [nodes, setNodes, onNodesChange] = useNodesState(initialNodes)
  const [edges, setEdges, onEdgesChange] = useEdgesState(initialEdges)
  const [darkMode, setDarkMode] = useState(false)

  const onConnect = useCallback(
    (params: Connection) => setEdges((eds) => addEdge(params, eds)),
    [setEdges]
  )

  const onDragOver = useCallback((event: React.DragEvent) => {
    event.preventDefault()
    event.dataTransfer.dropEffect = 'move'
  }, [])

  const onDrop = useCallback(
    (event: React.DragEvent) => {
      event.preventDefault()

      const type = event.dataTransfer.getData('application/reactflow-type')
      const nodeData = JSON.parse(event.dataTransfer.getData('application/reactflow-data'))

      if (!type) return

      const position = {
        x: event.clientX - 250,
        y: event.clientY - 50,
      }

      const newNode = {
        id: `${Date.now()}`,
        type,
        position,
        data: nodeData,
      }

      setNodes((nds) => nds.concat(newNode))
    },
    [setNodes]
  )

  const toggleDarkMode = () => {
    setDarkMode(!darkMode)
    document.documentElement.classList.toggle('dark')
  }

  return (
    <div className={`h-screen w-screen flex ${darkMode ? 'dark' : ''}`}>
      <NodePalette />

      <div className="flex-1 flex flex-col">
        <Toolbar
          onSave={() => console.log('Save:', { nodes, edges })}
          onRun={() => console.log('Run workflow')}
          darkMode={darkMode}
          onToggleDarkMode={toggleDarkMode}
        />

        <div className="flex-1">
          <ReactFlow
            nodes={nodes}
            edges={edges}
            onNodesChange={onNodesChange}
            onEdgesChange={onEdgesChange}
            onConnect={onConnect}
            onDragOver={onDragOver}
            onDrop={onDrop}
            nodeTypes={nodeTypes}
            fitView
            snapToGrid
            snapGrid={[15, 15]}
          >
            <Controls />
            <MiniMap />
            <Background variant={BackgroundVariant.Dots} gap={15} size={1} />

            <Panel position="bottom-center" className="text-xs text-muted-foreground">
              Drag nodes from the left panel to build your workflow
            </Panel>
          </ReactFlow>
        </div>
      </div>
    </div>
  )
}
