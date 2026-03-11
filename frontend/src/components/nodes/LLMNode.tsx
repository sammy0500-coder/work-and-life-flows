import { MessageSquare } from 'lucide-react'
import { BaseNode } from './BaseNode'

interface LLMNodeProps {
  data: {
    label: string
    nodeType: string
    model?: string
  }
}

export function LLMNode({ data }: LLMNodeProps) {
  return (
    <BaseNode
      label={data.label}
      icon={<MessageSquare className="w-4 h-4" />}
      color="bg-purple-500"
    >
      <div className="text-xs text-muted-foreground">
        {data.model || 'Click to configure model'}
      </div>
    </BaseNode>
  )
}
