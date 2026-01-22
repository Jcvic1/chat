import { Trash2, MessageSquare } from 'lucide-react'
import { Button } from '../ui/button'
import { cn, formatDate } from '../../lib/utils'
import { type Chat } from '../../lib/api'

interface ChatCardProps {
  chat: Chat
  isActive: boolean
  onClick: () => void
  onDelete: (id: number) => void
}

export function ChatCard({ chat, isActive, onClick, onDelete }: ChatCardProps) {
  return (
    <div
      className={cn(
        "flex items-center justify-between p-4 rounded-lg cursor-pointer transition-colors",
        isActive
          ? "bg-primary/10 border border-primary/20"
          : "hover:bg-accent border border-transparent"
      )}
      onClick={onClick}
    >
      <div className="flex items-start gap-3 flex-1 min-w-0">
        <MessageSquare className="h-5 w-5 mt-0.5 text-muted-foreground text-blue-500" />
        <div className="flex-1 min-w-0">
          <h3 className="font-medium truncate">{chat.title}</h3>
          <p className="text-sm text-muted-foreground">
            {formatDate(chat.created_at)}
          </p>
          {chat.messages && chat.messages.length > 0 && (
            <p className="text-sm text-muted-foreground truncate mt-1">
              {chat.messages[chat.messages.length - 1]?.text}
            </p>
          )}
        </div>
      </div>
      <Button
        variant="ghost"
        size="icon"
        className="h-8 w-8 ml-2 hover:bg-destructive/20 rounded-full"
        onClick={(e) => {
          e.stopPropagation()
          onDelete(chat.id)
        }}
      >
        <Trash2 className="h-4 w-4" />
      </Button>
    </div>
  )
}