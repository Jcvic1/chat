import { useState, useEffect, useCallback } from 'react'
import { chatApi, type Chat } from '../lib/api'
import { AxiosError } from 'axios'

export function useChats() {
  const [chats, setChats] = useState<Chat[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<{ title: string, message?: string | null } | null>(null)

  const fetchChats = useCallback(async () => {
    try {
      setLoading(true)
      const response = await chatApi.getChats()
      setChats(response.data)
    } catch (err) {
      setError(err instanceof AxiosError ?
        {
          title: 'Failed to fetch chat',
          message: err.response?.data.detail[0].msg
        }
        : { title: 'Failed to fetch chat' })
    } finally {
      setLoading(false)
    }
  }, [])

  const createChat = async (title: string) => {
    try {
      const response = await chatApi.createChat(title)
      setChats(prev => [response.data, ...prev])
      return response.data
    } catch (err) {
      setError(err instanceof AxiosError ?
        {
          title: 'Failed to create chat',
          message: err.response?.data.detail[0].msg
        }
        : { title: 'Failed to create chat' })
      throw err
    }
  }

  const deleteChat = async (id: number) => {
    try {
      await chatApi.deleteChat(id)
      setChats(prev => prev.filter(chat => chat.id !== id))
    } catch (err) {
      setError(err instanceof AxiosError ? err.response?.data.detail[0].msg : 'Failed to delete chat')
      throw err
    }
  }

  useEffect(() => {
    fetchChats()
  }, [fetchChats])

  return {
    chats,
    loading,
    error,
    fetchChats,
    createChat,
    deleteChat,
  }
}