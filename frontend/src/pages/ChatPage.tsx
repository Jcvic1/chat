import { useState } from 'react'
import { useMediaQuery } from '../hooks/useMediaQuery'
import { Button } from '../components/ui/button'
import {
  MessageSquare,
  Plus,
  Search,
  MoreVertical,
  ChevronLeft,
  X
} from 'lucide-react'
import { useChats } from '../hooks/useChats'
import { useMessages } from '../hooks/useMessages'
import { ChatList } from '../components/chat/ChatList'
import { ChatInterface } from '../components/chat/ChatInterface'
import { type Chat } from '../lib/api'
import { Avatar, AvatarFallback, AvatarImage } from '../components/ui/avatar'
import { Input } from '../components/ui/input'
import { Badge } from '../components/ui/badge'
import { Dialog, DialogContent, DialogHeader, DialogTitle, DialogTrigger } from '../components/ui/dialog'
import { Label } from '../components/ui/label'

export function ChatPage() {
  const [selectedChat, setSelectedChat] = useState<Chat | null>(null)
  const [isSearching, setIsSearching] = useState(false)
  const [searchQuery, setSearchQuery] = useState('')
  const [newChatTitle, setNewChatTitle] = useState('')
  const [isCreateDialogOpen, setIsCreateDialogOpen] = useState(false)
  const [isCreatingChat, setIsCreatingChat] = useState(false)
  const isDesktop = useMediaQuery("(min-width: 768px)")

  const {
    chats,
    loading: chatsLoading,
    error: chatsError,
    createChat,
    deleteChat,
  } = useChats()

  const {
    messages,
    loading: messagesLoading,
    error: messagesError,
    sendMessage,
  } = useMessages(selectedChat?.id || null)

  const handleSelectChat = (chat: Chat) => {
    setSelectedChat(chat)
  }

  const handleOpenCreateDialog = () => {
    setIsCreateDialogOpen(true)
    setNewChatTitle('')
  }

  const handleCreateChat = async () => {
    if (!newChatTitle.trim() || isCreatingChat) return

    setIsCreatingChat(true)
    try {
      const newChat = await createChat(newChatTitle.trim())
      setSelectedChat(newChat)
      setIsCreateDialogOpen(false)
      setNewChatTitle('')
    } catch (error) {
      console.error('Failed to create chat:', error)
    } finally {
      setIsCreatingChat(false)
    }
  }

  const handleDeleteChat = async (id: number) => {
    if (selectedChat?.id === id) {
      setSelectedChat(null)
    }
    await deleteChat(id)
  }

  const handleSendMessage = async (text: string) => {
    if (!selectedChat) return
    await sendMessage(text)
  }

  const handleKeyDownInDialog = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      handleCreateChat()
    }
  }

  const q = searchQuery.trim().toLowerCase()

  const filtered = q
    ? chats.filter((c) => c.title?.toLowerCase().includes(q))
    : chats

  const messageError = chatsError || messagesError

  if (messageError) {
    return (
      <div className="flex items-center justify-center h-[calc(100vh-4rem)] bg-gradient-to-br from-background to-muted/30">
        <div className="flex flex-col items-center justify-center text-center bg-background/80 backdrop-blur-lg border border-border/90 rounded-2xl w-full h-[200px] max-w-md">
          <div className="text-destructive mb-5">
            <p className="font-semibold mb-5">{messageError.title}</p>
            {messageError.message && <p className="text-sm">{messageError.message}</p>}
          </div>
          <Button onClick={() => window.location.reload()}>Back</Button>
        </div>
      </div>
    )
  }

  if (!isDesktop) {
    return (
      <div className="h-[calc(100vh-4rem)] flex flex-col bg-gradient-to-br from-background to-muted/20">
        {!selectedChat && (
          <header className="sticky top-0 z-50 bg-background backdrop-blur-xl border-b border-border/90">
            <div className="flex items-center justify-between p-4">
              <div className="flex items-center gap-2">
                <h1 className="font-semibold text-lg">Chats</h1>
                {chats.length > 0 && (
                  <Badge variant="outline" className="ml-2 bg-primary/10 text-primary border-primary/20">
                    {chats.length}
                  </Badge>
                )}
              </div>
              <div className="flex items-center gap-2">
                <Button
                  variant="ghost"
                  size="icon"
                  onClick={() => setIsSearching(!isSearching)}
                  className="rounded-full"
                >
                  <Search className="h-5 w-5" />
                </Button>
                <Dialog open={isCreateDialogOpen} onOpenChange={setIsCreateDialogOpen}>
                  <DialogTrigger asChild>
                    <Button
                      variant="default"
                      size="icon"
                      onClick={handleOpenCreateDialog}
                      className="rounded-full bg-blue-500"
                    >
                      <Plus className="h-5 w-5" />
                    </Button>
                  </DialogTrigger>
                  <DialogContent className="bg-background/95 backdrop-blur-xl border-border/90">
                    <DialogHeader>
                      <DialogTitle>New Chat</DialogTitle>
                    </DialogHeader>
                    <div className="space-y-4 py-4">
                      <div className="space-y-2">
                        <Label htmlFor="mobile-chat-title">Chat Title</Label>
                        <Input
                          id="mobile-chat-title"
                          placeholder="Enter chat title..."
                          value={newChatTitle}
                          onChange={(e) => setNewChatTitle(e.target.value)}
                          onKeyDown={handleKeyDownInDialog}
                          autoFocus
                          className="bg-white/5 border-border/90"
                        />
                      </div>
                      <div className="flex gap-2">
                        <Button
                          onClick={handleCreateChat}
                          disabled={!newChatTitle.trim() || isCreatingChat}
                          className="flex-1 bg-blue-500 hover:bg-blue-500/90"
                        >
                          {isCreatingChat ? 'Creating...' : 'Create'}
                        </Button>
                      </div>
                    </div>
                  </DialogContent>
                </Dialog>
              </div>
            </div>

            {/* Search Bar */}
            {isSearching && (
              <div className="px-4 pb-4">
                <div className="relative">
                  <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 h-4 w-4 text-muted-foreground" />
                  <Input
                    placeholder="Search chats..."
                    className="pl-10 bg-white/5 border-border/90 rounded-full"
                    value={searchQuery}
                    onChange={(e) => setSearchQuery(e.target.value)}
                  />
                  {searchQuery && (
                    <Button
                      variant="ghost"
                      size="icon"
                      className="absolute right-1 top-1/2 transform -translate-y-1/2 h-6 w-6"
                      onClick={() => setSearchQuery('')}
                    >
                      <X className="h-3 w-3" />
                    </Button>
                  )}
                </div>
              </div>
            )}
          </header>
        )}

        {/* Chat Content Area */}
        <main className="flex-1 overflow-hidden">
          {selectedChat ? (
            <div className="h-full flex flex-col">
              <header className="sticky top-0 z-40 bg-background/95 backdrop-blur-xl border-b border-border/90">
                <div className="flex items-center justify-between p-4">
                  <div className="flex items-center gap-3">
                    <Button
                      variant="ghost"
                      size="icon"
                      onClick={() => setSelectedChat(null)}
                      className="rounded-full"
                    >
                      <ChevronLeft className="h-5 w-5" />
                    </Button>
                    <Avatar className="h-8 w-8">
                      <AvatarImage src="" />
                      <AvatarFallback className="bg-gradient-to-br from-green-500 to-emerald-600">
                        {selectedChat.title.charAt(0)}
                      </AvatarFallback>
                    </Avatar>
                    <div className="flex-1 min-w-0">
                      <h2 className="font-semibold truncate">{selectedChat.title}</h2>
                      <p className="text-xs text-muted-foreground">Online</p>
                    </div>
                  </div>
                  <Button variant="ghost" size="icon" className="rounded-full">
                    <MoreVertical className="h-5 w-5" />
                  </Button>
                </div>
              </header>

              <div className="flex-1 overflow-y-auto">
                <ChatInterface
                  messages={messages}
                  onSendMessage={handleSendMessage}
                  loading={messagesLoading}
                  title={selectedChat.title}
                />
              </div>
            </div>
          ) : (
            <div className="h-full overflow-y-auto">
              <ChatList
                chats={filtered}
                loading={chatsLoading}
                onSelectChat={handleSelectChat}
                onDeleteChat={handleDeleteChat}
                selectedChatId={null}
              />
            </div>
          )}
        </main>
      </div>
    )
  }

  return (
    <div className="h-[calc(100vh-4rem)] flex">
      <aside className="w-80 border-r border-border/90 bg-background backdrop-blur-xl flex flex-col">
        {/* Sidebar Header */}
        <div className="sticky top-0 z-10 bg-background backdrop-blur-xl border-b border-border/90 p-6">
          <div className="flex items-center justify-between my-0.5 gap-2">
            {/* Search */}
            <div className="flex-1 relative">
              <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 h-4 w-4 text-muted-foreground" />
              <Input
                placeholder="Search chats..."
                className="px-8 bg-white/5 border-border/90 rounded-full focus:bg-white/10 transition-all"
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
              />
              {searchQuery && (
                <Button
                  variant="ghost"
                  size="icon"
                  className="absolute right-1 top-1/2 transform -translate-y-1/2 h-6 w-6"
                  onClick={() => setSearchQuery('')}
                >
                  <X className="h-3 w-3" />
                </Button>
              )}
            </div>
            <Dialog open={isCreateDialogOpen} onOpenChange={setIsCreateDialogOpen}>
              <DialogTrigger asChild>
                <Button
                  variant="ghost"
                  size="icon"
                  onClick={handleOpenCreateDialog}
                  className="rounded-full hover:bg-primary/10"
                >
                  <Plus className="h-5 w-5" />
                </Button>
              </DialogTrigger>
              <DialogContent className="bg-background/95 backdrop-blur-xl border-border/90">
                <DialogHeader>
                  <DialogTitle>New Chat</DialogTitle>
                </DialogHeader>
                <div className="space-y-4 py-4">
                  <div className="space-y-2">
                    <Label htmlFor="desktop-chat-title">Chat Title</Label>
                    <Input
                      id="desktop-chat-title"
                      placeholder="Enter chat title..."
                      value={newChatTitle}
                      onChange={(e) => setNewChatTitle(e.target.value)}
                      onKeyDown={handleKeyDownInDialog}
                      autoFocus
                      className="bg-white/5 border-border/90"
                    />
                  </div>
                  <div className="flex gap-2">
                    <Button
                      onClick={handleCreateChat}
                      disabled={!newChatTitle.trim() || isCreatingChat}
                      className="flex-1 bg-blue-500 hover:bg-blue-500/90"
                    >
                      {isCreatingChat ? 'Creating...' : 'Create'}
                    </Button>
                  </div>
                </div>
              </DialogContent>
            </Dialog>
          </div>

        </div>


        {/* Chat List */}
        <div className="flex-1 overflow-y-auto">
          <ChatList
            chats={filtered}
            loading={chatsLoading}
            onSelectChat={handleSelectChat}
            onDeleteChat={handleDeleteChat}
            selectedChatId={selectedChat?.id || null}
          />
        </div>
      </aside>

      {/* Main Chat Area */}
      <main className="flex-1 flex flex-col bg-gradient-to-b from-background/50 to-transparent">
        {selectedChat ? (
          <>
            <header className="sticky top-0 z-40 bg-background/95 backdrop-blur-xl border-b border-border/90">
              <div className="flex items-center justify-between p-6">
                <div className="flex items-center gap-3">
                  <Avatar className="h-10 w-10">
                    <AvatarImage src="" />
                    <AvatarFallback className="bg-gradient-to-br from-green-500 to-emerald-600">
                      {selectedChat.title.charAt(0)}
                    </AvatarFallback>
                  </Avatar>
                  <div>
                    <h2 className="font-semibold">{selectedChat.title}</h2>
                    <p className="text-sm text-muted-foreground">Active now</p>
                  </div>
                </div>
                <Button variant="ghost" size="icon" className="rounded-full">
                  <MoreVertical className="h-5 w-5" />
                </Button>
              </div>
            </header>

            <div className="flex-1 overflow-hidden">
              <ChatInterface
                key={selectedChat.id}
                messages={messages}
                onSendMessage={handleSendMessage}
                loading={messagesLoading}
                title={selectedChat.title}
              />
            </div>
          </>
        ) : (
          <div className="flex-1 flex flex-col items-center justify-center p-8">
            <div className="max-w-md text-center space-y-6">
              <div className="h-24 w-24 rounded-full bg-blue-500/10 flex items-center justify-center mx-auto">
                <MessageSquare className="h-12 w-12 text-primary" />
              </div>
              <div className="space-y-2">
                <h3 className="text-2xl font-semibold">Welcome to Chat</h3>
                <p className="text-muted-foreground">
                  Select a conversation from the sidebar or create a new chat to start messaging
                </p>
              </div>
              <Dialog open={isCreateDialogOpen} onOpenChange={setIsCreateDialogOpen}>
                <DialogTrigger asChild>
                  <Button
                    onClick={handleOpenCreateDialog}
                    className="rounded-full px-6 bg-blue-500 hover:bg-blue-500/90"
                  >
                    <Plus className="h-5 w-5 mr-2" />
                    New Conversation
                  </Button>
                </DialogTrigger>
                <DialogContent className="bg-background/95 backdrop-blur-xl border-border/90">
                  <DialogHeader>
                    <DialogTitle>New Chat</DialogTitle>
                  </DialogHeader>
                  <div className="space-y-4 py-4">
                    <div className="space-y-2">
                      <Label htmlFor="welcome-chat-title">Chat Title</Label>
                      <Input
                        id="welcome-chat-title"
                        placeholder="Enter chat title..."
                        value={newChatTitle}
                        onChange={(e) => setNewChatTitle(e.target.value)}
                        onKeyDown={handleKeyDownInDialog}
                        autoFocus
                        className="bg-white/5 border-border/90"
                      />
                    </div>
                    <div className="flex gap-2">
                      <Button
                        onClick={handleCreateChat}
                        disabled={!newChatTitle.trim() || isCreatingChat}
                        className="flex-1 bg-blue-500 hover:bg-blue-500/90"
                      >
                        {isCreatingChat ? 'Creating...' : 'Create'}
                      </Button>
                    </div>
                  </div>
                </DialogContent>
              </Dialog>
            </div>
          </div>
        )}
      </main>
    </div>
  )
}
