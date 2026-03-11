import { Handle, Position } from '@xyflow/react'
import { ReactNode } from 'react'

interface BaseNodeProps {
  label: string
  icon: ReactNode
  color: string
  hasInput?: boolean
  hasOutput?: boolean
  children?: ReactNode
}

export function BaseNode({
  label,
  icon,
  color,
  hasInput = true,
  hasOutput = true,
  children,
}: BaseNodeProps) {
  return (
    <div className="min-w-[180px] bg-background rounded-lg border border-border shadow-sm">
      {hasInput && (
        <Handle
          type="target"
          position={Position.Top}
          className="!bg-muted-foreground !border-background"
        />
      )}

      <div className={`flex items-center gap-2 p-3 border-b border-border ${color}`}>
        <div className="text-white">{icon}</div>
        <span className="font-medium text-sm">{label}</span>
      </div>

      {children && <div className="p-3">{children}</div>}

      {hasOutput && (
        <Handle
          type="source"
          position={Position.Bottom}
          className="!bg-primary !border-background"
        />
      )}
    </div>
  )
}
