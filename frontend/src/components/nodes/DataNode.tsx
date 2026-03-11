import { Globe } from 'lucide-react'
import { BaseNode } from './BaseNode'

interface DataNodeProps {
  data: {
    label: string
    nodeType: string
  }
}

export function DataNode({ data }: DataNodeProps) {
  return (
    <BaseNode
      label={data.label}
      icon={<Globe className="w-4 h-4" />}
      color="bg-cyan-500"
    >
      <div className="text-xs text-muted-foreground">Data operation</div>
    </BaseNode>
  )
}
