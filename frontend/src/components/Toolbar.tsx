import { Play, Save, Moon, Sun, Settings, FolderOpen } from 'lucide-react'

interface ToolbarProps {
  onSave: () => void
  onRun: () => void
  darkMode: boolean
  onToggleDarkMode: () => void
}

export function Toolbar({ onSave, onRun, darkMode, onToggleDarkMode }: ToolbarProps) {
  return (
    <div className="h-14 border-b border-border bg-background flex items-center justify-between px-4">
      <div className="flex items-center gap-4">
        <h1 className="font-semibold text-lg">Work and Life Flows</h1>

        <div className="flex items-center gap-1">
          <button
            onClick={() => {}}
            className="p-2 rounded-md hover:bg-accent transition-colors"
            title="Open workflow"
          >
            <FolderOpen className="w-4 h-4" />
          </button>
          <button
            onClick={onSave}
            className="p-2 rounded-md hover:bg-accent transition-colors"
            title="Save workflow"
          >
            <Save className="w-4 h-4" />
          </button>
        </div>
      </div>

      <div className="flex items-center gap-2">
        <button
          onClick={onToggleDarkMode}
          className="p-2 rounded-md hover:bg-accent transition-colors"
          title="Toggle dark mode"
        >
          {darkMode ? <Sun className="w-4 h-4" /> : <Moon className="w-4 h-4" />}
        </button>

        <button
          onClick={() => {}}
          className="p-2 rounded-md hover:bg-accent transition-colors"
          title="Settings"
        >
          <Settings className="w-4 h-4" />
        </button>

        <button
          onClick={onRun}
          className="flex items-center gap-2 px-4 py-2 bg-primary text-primary-foreground rounded-md hover:opacity-90 transition-opacity"
        >
          <Play className="w-4 h-4" />
          <span className="text-sm font-medium">Run</span>
        </button>
      </div>
    </div>
  )
}
