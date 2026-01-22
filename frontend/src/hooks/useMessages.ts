import { useState, useEffect, useCallback } from 'react'
import { chatApi, type Message } from '../lib/api'
import { AxiosError } from 'axios'

export function useMessages(chatId: number | null) {
  const [messages, setMessages] = useState<Message[]>([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<{ title: string, message?: string | null } | null>(null)

  const fetchMessages = useCallback(async () => {
    if (!chatId) return

    try {
      setMessages([])
      setLoading(true)
      const response = await chatApi.getChat(chatId, 100)
      setMessages(response.data.messages || [])
    } catch (err) {
      setError(err instanceof AxiosError ?
        {
          title: 'Failed to fetch message',
          message: err.response?.data.detail[0].msg
        }
        : { title: 'Failed to fetch message' })
    } finally {
      setLoading(false)
    }
  }, [chatId])

  const sendMessage = async (text: string) => {
    if (!chatId) throw new Error('No chat selected')

    try {
      const response = await chatApi.sendMessage(chatId, text)
      setMessages(prev => [...prev, response.data])
      return response.data
    } catch (err) {
      setError(err instanceof AxiosError ?
        {
          title: 'Failed to send message',
          message: err.response?.data.detail[0].msg
        }
        : { title: 'Failed to send message' })
      throw err
    }
  }

  useEffect(() => {
    if (chatId) {
      fetchMessages()
    } else {
      setMessages([])
    }
  }, [chatId, fetchMessages])

  return {
    messages,
    loading,
    error,
    fetchMessages,
    sendMessage,
  }
}