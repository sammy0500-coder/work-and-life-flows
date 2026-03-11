import { Users } from 'lucide-react'
import { BaseNode } from './BaseNode'

interface AgentNodeProps {
  data: {
    label: string
    nodeType: string
  }
}

export function AgentNode({ data }: AgentNodeProps) {
  return (
    <BaseNode
      label={data.label}
      icon={<Users className="w-4 h-4" />}
      color="bg-orange-500"
    >
      <div className="text-xs text-muted-foreground">Multi-agent system</div>
    </BaseNode>
  )
}
