import { GitBranch } from 'lucide-react'
import { Handle, Position } from '@xyflow/react'

interface LogicNodeProps {
  data: {
    label: string
    nodeType: string
  }
}

export function LogicNode({ data }: LogicNodeProps) {
  const isCondition = data.nodeType === 'logic_condition'

  return (
    <div className="min-w-[180px] bg-background rounded-lg border border-border shadow-sm">
      <Handle
        type="target"
        position={Position.Top}
        className="!bg-muted-foreground !border-background"
      />

      <div className="flex items-center gap-2 p-3 border-b border-border bg-blue-500">
        <GitBranch className="w-4 h-4 text-white" />
        <span className="font-medium text-sm text-white">{data.label}</span>
      </div>

      <div className="p-3 text-xs text-muted-foreground">
        {isCondition ? 'if / else branching' : 'Flow control'}
      </div>

      {isCondition ? (
        <>
          <Handle
            type="source"
            position={Position.Bottom}
            id="true"
            style={{ left: '30%' }}
            className="!bg-green-500 !border-background"
          />
          <Handle
            type="source"
            position={Position.Bottom}
            id="false"
            style={{ left: '70%' }}
            className="!bg-red-500 !border-background"
          />
        </>
      ) : (
        <Handle
          type="source"
          position={Position.Bottom}
          className="!bg-primary !border-background"
        />
      )}
    </div>
  )
}
