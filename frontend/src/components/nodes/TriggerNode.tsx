import { Zap } from 'lucide-react'
import { BaseNode } from './BaseNode'

interface TriggerNodeProps {
  data: {
    label: string
    nodeType: string
  }
}

export function TriggerNode({ data }: TriggerNodeProps) {
  return (
    <BaseNode
      label={data.label}
      icon={<Zap className="w-4 h-4" />}
      color="bg-green-500"
      hasInput={false}
      hasOutput={true}
    />
  )
}
