import { Loader2 } from 'lucide-react'
import { ChatCard } from './ChatCard'
import { type Chat } from '../../lib/api'

interface ChatListProps {
  chats: Chat[]
  loading: boolean
  onSelectChat: (chat: Chat) => void
  onDeleteChat: (id: number) => Promise<void>
  selectedChatId: number | null
}

export function ChatList({
  chats,
  loading,
  onSelectChat,
  onDeleteChat,
  selectedChatId
}: ChatListProps) {



  if (loading) {
    return (
      <div className="flex items-center justify-center p-8 h-full">
        <Loader2 className="h-8 w-8 animate-spin text-muted-foreground" />
      </div>
    )
  }

  return (
    <div className="h-full flex flex-col">

      <div className="flex-1 overflow-y-auto p-4">
        {chats.length === 0 ? (
          <div className="text-center text-muted-foreground py-8">
            <p>No chats yet. Create your first chat!</p>
          </div>
        ) : (
          <div className="space-y-2">
            {chats.map((chat) => (
              <ChatCard
                key={chat.id}
                chat={chat}
                isActive={chat.id === selectedChatId}
                onClick={() => onSelectChat(chat)}
                onDelete={onDeleteChat}
              />
            ))}
          </div>
        )}
      </div>
    </div>
  )
}