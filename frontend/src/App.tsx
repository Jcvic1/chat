import { Header } from './components/layout/Header'
import { ThemeProvider } from './components/providers/ThemeProvider'
import { ChatPage } from './pages/ChatPage'

function App() {
  return (
    <ThemeProvider defaultTheme="light" storageKey="chat-app-theme">
      <div className="min-h-screen bg-background">
        <Header />
        <ChatPage />
      </div>
    </ThemeProvider>
  )
}

export default App