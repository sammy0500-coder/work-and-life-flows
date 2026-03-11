import { DragEvent } from 'react'
import {
  Zap,
  Clock,
  Webhook,
  MessageSquare,
  Braces,
  Users,
  Bot,
  GitBranch,
  Repeat,
  Merge,
  Globe,
  Code,
  Mail,
  MessageCircle,
} from 'lucide-react'

const nodeCategories = [
  {
    name: 'Triggers',
    nodes: [
      { id: 'trigger_manual', name: 'Manual Trigger', icon: Zap, type: 'triggerNode' },
      { id: 'trigger_schedule', name: 'Schedule', icon: Clock, type: 'triggerNode' },
      { id: 'trigger_webhook', name: 'Webhook', icon: Webhook, type: 'triggerNode' },
    ],
  },
  {
    name: 'AI / LLM',
    nodes: [
      { id: 'llm_chat', name: 'LLM Chat', icon: MessageSquare, type: 'llmNode' },
      { id: 'llm_structured', name: 'Structured Output', icon: Braces, type: 'llmNode' },
    ],
  },
  {
    name: 'Agents',
    nodes: [
      { id: 'mas_crewai', name: 'CrewAI Team', icon: Users, type: 'agentNode' },
      { id: 'mas_autogen', name: 'AutoGen', icon: Bot, type: 'agentNode' },
      { id: 'mas_langgraph', name: 'LangGraph', icon: GitBranch, type: 'agentNode' },
    ],
  },
  {
    name: 'Logic',
    nodes: [
      { id: 'logic_condition', name: 'Condition', icon: GitBranch, type: 'logicNode' },
      { id: 'logic_loop', name: 'Loop', icon: Repeat, type: 'logicNode' },
      { id: 'logic_merge', name: 'Merge', icon: Merge, type: 'logicNode' },
    ],
  },
  {
    name: 'Data',
    nodes: [
      { id: 'data_http', name: 'HTTP Request', icon: Globe, type: 'dataNode' },
      { id: 'data_transform', name: 'Transform', icon: Code, type: 'dataNode' },
    ],
  },
  {
    name: 'Outputs',
    nodes: [
      { id: 'output_email', name: 'Send Email', icon: Mail, type: 'outputNode' },
      { id: 'output_slack', name: 'Slack Message', icon: MessageCircle, type: 'outputNode' },
    ],
  },
]

export function NodePalette() {
  const onDragStart = (event: DragEvent, nodeType: string, nodeData: object) => {
    event.dataTransfer.setData('application/reactflow-type', nodeType)
    event.dataTransfer.setData('application/reactflow-data', JSON.stringify(nodeData))
    event.dataTransfer.effectAllowed = 'move'
  }

  return (
    <div className="w-64 bg-secondary/50 border-r border-border overflow-y-auto">
      <div className="p-4 border-b border-border">
        <h2 className="font-semibold text-lg">Nodes</h2>
        <p className="text-xs text-muted-foreground">Drag to canvas</p>
      </div>

      <div className="p-2">
        {nodeCategories.map((category) => (
          <div key={category.name} className="mb-4">
            <h3 className="text-xs font-medium text-muted-foreground uppercase tracking-wider px-2 mb-2">
              {category.name}
            </h3>
            <div className="space-y-1">
              {category.nodes.map((node) => {
                const Icon = node.icon
                return (
                  <div
                    key={node.id}
                    draggable
                    onDragStart={(e) =>
                      onDragStart(e, node.type, { label: node.name, nodeType: node.id })
                    }
                    className="flex items-center gap-2 p-2 rounded-md cursor-grab hover:bg-accent transition-colors"
                  >
                    <Icon className="w-4 h-4 text-muted-foreground" />
                    <span className="text-sm">{node.name}</span>
                  </div>
                )
              })}
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}
