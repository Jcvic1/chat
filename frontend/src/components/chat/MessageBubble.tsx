import { cn, formatTime } from '../../lib/utils'
import { type Message } from '../../lib/api'

interface MessageBubbleProps {
  message: Message
  isOwn?: boolean

}

export function MessageBubble({ message, isOwn=true }: MessageBubbleProps) {
  return (
    <div className={cn(
      "flex mb-4",
      isOwn ? "justify-end" : "justify-start"
    )}>
      <div className={cn(
        "max-w-[70%] min-w-[150px] rounded-2xl px-4 py-2",
        isOwn
          ? "bg-primary text-primary-foreground rounded-br-none"
          : "bg-secondary text-secondary-foreground rounded-bl-none"
      )}>


        <p className="break-words break-all whitespace-pre-wrap max-w-full min-w-[150px]">
          {message.text}
        </p>


        <div className={"flex gap-2 mt-1 item-start"}>
          {isOwn && <span className="flex-1" />}
          <span
            className={cn(
              "text-xs whitespace-nowrap",
              isOwn
                ? "text-primary-foreground/90"
                : "text-muted-foreground"
            )}
          >
            {formatTime(message.created_at)}
          </span>

        </div>
      </div>
    </div>
  )
}
