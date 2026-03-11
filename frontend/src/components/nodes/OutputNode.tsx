import { Mail } from 'lucide-react'
import { BaseNode } from './BaseNode'

interface OutputNodeProps {
  data: {
    label: string
    nodeType: string
  }
}

export function OutputNode({ data }: OutputNodeProps) {
  return (
    <BaseNode
      label={data.label}
      icon={<Mail className="w-4 h-4" />}
      color="bg-pink-500"
      hasOutput={false}
    />
  )
}
