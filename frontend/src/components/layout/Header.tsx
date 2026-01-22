import { MessageSquare } from 'lucide-react'
import { ThemeToggle } from './ThemeToggle'
import { Avatar, AvatarFallback, AvatarImage } from '../ui/avatar'

export function Header() {
  return (
    <header className="sticky top-0 z-50 w-full border-b border-border/90 bg-background/95 backdrop-blur supports-[backdrop-filter]:bg-background/60">
      <div className="container flex h-14 max-w-screen-2xl items-center">
        <div className="flex items-center gap-2">
          <MessageSquare className="h-6 w-6 text-blue-500" />
          <span className="font-bold text-xl">Chat App</span>
        </div>
        <div className="flex flex-1 items-center justify-end gap-5">
          <ThemeToggle />
        <Avatar className="h-10 w-10">
          <AvatarImage src="https://avatars.githubusercontent.com/u/124599?v=4" />
          <AvatarFallback className="bg-gradient-to-br from-green-500 to-emerald-600">
            {"Jcvic".charAt(0)}
          </AvatarFallback>
        </Avatar>
        </div>
      </div>
    </header>
  )
}