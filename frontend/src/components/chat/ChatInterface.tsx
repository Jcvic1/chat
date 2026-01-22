import { useState, useRef, useEffect } from 'react'
import { Button } from '../ui/button'
import { Textarea } from '../ui/textarea'
import { Smile, Send, Loader2 } from 'lucide-react'
import { MessageBubble } from './MessageBubble'
import { type Message } from '../../lib/api'
import { ScrollArea } from '../ui/scroll-area'

interface ChatInterfaceProps {
  messages: Message[]
  onSendMessage: (text: string) => Promise<void>
  loading: boolean
  title: string
}

export function ChatInterface({ messages, onSendMessage, loading, title }: ChatInterfaceProps) {
  const [message, setMessage] = useState('')
  const [isSending, setIsSending] = useState(false)
  const textareaRef = useRef<HTMLTextAreaElement>(null)
  const messagesEndRef = useRef<HTMLDivElement>(null)

  const maxTextareaHeight = 120


  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({
      behavior: 'smooth',
      block: 'end',
    })
  }, [messages.length])


  useEffect(() => {
    if (!textareaRef.current) return
    textareaRef.current.style.height = 'auto'
    textareaRef.current.style.height = `${Math.min(textareaRef.current.scrollHeight, maxTextareaHeight)}px`
  }, [message])

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ block: 'end' })
  }, [message])

  const handleSend = async () => {
    if (!message.trim() || isSending) return

    const messageToSend = message.trim()
    setMessage('')
    setIsSending(true)

    try {
      await onSendMessage(messageToSend)
    } catch (error) {
      console.error('Failed to send message:', error)
      setMessage(messageToSend)
    } finally {
      setIsSending(false)
    }
  }

  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      handleSend()
    }
  }

  return (
    <div className="h-full flex flex-col">
      <ScrollArea
        className="flex-1 overflow-y-auto"
      >
        <div className="min-h-full p-4 md:p-6">
          {loading && messages.length === 0 ? (
            <div className="flex items-center justify-center h-full min-h-[400px]">
              <div className="text-center space-y-3">
                <div className="h-10 w-10 rounded-full bg-blue-500/20 animate-pulse mx-auto" />
                <p className="text-muted-foreground animate-pulse">Loading messages...</p>
              </div>
            </div>
          ) : messages.length === 0 ? (
            <div className="flex items-center justify-center h-full min-h-[400px]">
              <div className="text-center space-y-4 max-w-sm">
                <div className="h-16 w-16 rounded-full bg-blue-500/10 flex items-center justify-center mx-auto">
                  <svg className="h-8 w-8 text-primary" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 12h.01M12 12h.01M16 12h.01M21 12c0 4.418-4.03 8-9 8a9.863 9.863 0 01-4.255-.949L3 20l1.395-3.72C3.512 15.042 3 13.574 3 12c0-4.418 4.03-8 9-8s9 3.582 9 8z" />
                  </svg>
                </div>
                <div className="space-y-2">
                  <h3 className="font-semibold">No messages yet</h3>
                  <p className="text-sm text-muted-foreground">
                    Send a message to start the conversation
                  </p>
                </div>
              </div>
            </div>
          ) : (
            <div className="space-y-4">
              {messages.map((message) => (
                <MessageBubble key={message.id} message={message}/>
              ))}
              <div ref={messagesEndRef} className='' />
            </div>
          )}
        </div>
        <div className="absolute top-0 left-0 right-0 h-6
                  bg-gradient-to-b from-background to-transparent" />

        <div className="absolute bottom-0 left-0 right-0 h-6
                  bg-gradient-to-t from-background to-transparent" />
      </ScrollArea>

      <div className="bg-gradient-to-t from-background via-background/95 to-transparent backdrop-blur-xl border-border/90">
        <div className="p-4 pt-0">
          {/* Input Container */}
          <div className="flex items-end gap-2">
            <Button
              variant="ghost"
              size="icon"
              className="shrink-0 h-10 w-10 rounded-full hover:bg-white/10"
            >
              <Smile className="h-5 w-5" />
            </Button>

            {/* Borderless Textarea */}
            <div className="relative flex-1">
              <Textarea
                ref={textareaRef}
                value={message}
                onChange={(e) => setMessage(e.target.value)}
                onKeyDown={handleKeyDown}
                placeholder={`Message ${title}...`}
                className="min-h-[44px] max-h-[120px] resize-none border-0 bg-accent/100 backdrop-blur-sm rounded-xl focus-visible:ring-0 focus-visible:ring-offset-0 placeholder:text-muted-foreground/60 px-4 py-3 text-base shadow-inner shadow-black/5"
                rows={1}
                disabled={isSending}
                style={{
                  boxShadow: 'none',
                  outline: 'none',
                }}
              />
            </div>

            {/* Send Button */}
            <Button
              onClick={handleSend}
              disabled={!message.trim() || isSending}
              size="icon"
              className="shrink-0 h-10 w-10 rounded-full bg-blue-500 hover:bg-blue-500/90 disabled:opacity-30 shadow-lg"
            >
              {isSending ? <Loader2 className="h-5 w-5 animate-spin " /> : <Send className="h-5 w-5" />}
            </Button>
          </div>
        </div>
      </div>
    </div>
  )
}