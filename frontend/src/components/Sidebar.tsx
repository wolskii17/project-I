import { useRef, useState } from "react"
import { useNavigate } from "react-router-dom"
import { useStore, type ServerStatus } from "../store"
import { DotsIcon, MenuIcon, PencilIcon, PlusIcon, TrashIcon } from "./icons"

// Turns the server status into a coloured dot and a short label.
function describe(status: ServerStatus): { dot: string; label: string; detail: string } {
  if (status === null) return { dot: "bg-neutral-300", label: "Connecting…", detail: "" }
  if (status === "offline")
    return { dot: "bg-red-500", label: "Server offline", detail: "Start it with python api.py in backend/" }
  const chunks = status.indexed ? `${status.chunks} chunks indexed` : "No documents indexed"
  if (status.model_error) return { dot: "bg-red-500", label: "Model failed to load", detail: status.model_error }
  if (!status.model_loaded) return { dot: "bg-amber-500 animate-pulse", label: "Loading model…", detail: chunks }
  return { dot: "bg-emerald-500", label: "Model ready", detail: chunks }
}

// The left rail: chat history, new chat, and the knowledge-base status.
// Both screens use it, so the list of chats is the same wherever you are.
export default function Sidebar({ defaultExpanded }: { defaultExpanded: boolean }) {
  const navigate = useNavigate()
  const { chats, activeId, setActiveId, deleteChat, renameChat, status, busy, indexOnly } = useStore()
  // On a narrow window the open rail would leave no room for the answers, so start closed.
  const [expanded, setExpanded] = useState(() => defaultExpanded && window.innerWidth >= 900)
  const [menuFor, setMenuFor] = useState<string | null>(null)
  const [renamingId, setRenamingId] = useState<string | null>(null)
  const [indexMessage, setIndexMessage] = useState<string | null>(null)
  const fileInputRef = useRef<HTMLInputElement>(null)

  const info = describe(status)
  const online = status !== null && status !== "offline"

  const newChat = () => {
    setActiveId(null)
    navigate("/")
  }

  const openChat = (id: string) => {
    setActiveId(id)
    navigate("/chat-interface")
  }

  const replaceDocuments = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const files = Array.from(e.target.files ?? [])
    e.target.value = "" // so picking the same files again still fires onChange
    if (files.length === 0) return
    setIndexMessage("Indexing…")
    try {
      setIndexMessage(await indexOnly(files))
    } catch (err) {
      setIndexMessage(err instanceof Error ? err.message : String(err))
    }
  }

  const iconButton =
    "grid size-8 place-items-center rounded-lg text-black/50 transition-colors hover:bg-black/5 hover:text-black"

  return (
    <aside
      className={`flex shrink-0 flex-col bg-white text-black transition-[width] duration-300 ${
        expanded ? "w-[clamp(260px,17vw,320px)]" : "w-[70px]"
      }`}
    >
      {/* Rail header */}
      <div className={`flex items-center gap-2 p-4 ${expanded ? "justify-between" : "justify-center"}`}>
        <button
          aria-label={expanded ? "Collapse sidebar" : "Expand sidebar"}
          onClick={() => setExpanded((e) => !e)}
          className={iconButton}
        >
          <MenuIcon />
        </button>
        {expanded && (
          <button aria-label="New chat" onClick={newChat} className={iconButton}>
            <PlusIcon />
          </button>
        )}
      </div>

      {/* Collapsed: new chat, and the status dot at the bottom */}
      {!expanded && (
        <div className="flex flex-1 flex-col items-center gap-4 pb-5 pt-2">
          <button
            aria-label="New chat"
            onClick={newChat}
            className="grid size-9 place-items-center rounded-full text-black/50 transition-colors hover:bg-black/5 hover:text-black"
          >
            <PlusIcon />
          </button>
          <div className="flex-1" />
          <span title={`${info.label}${info.detail ? " · " + info.detail : ""}`} className={`size-2.5 rounded-full ${info.dot}`} />
        </div>
      )}

      {/* Expanded: chat list */}
      {expanded && (
        <div className="min-h-0 flex-1 overflow-y-auto px-2">
          <p className="px-2 pb-2 pt-1 text-label font-semibold uppercase tracking-wide text-black/40">Previous chats</p>
          {chats.length === 0 && <p className="px-2 py-1 text-meta text-black/40">Nothing yet. Ask a question to start.</p>}
          {chats.map((c) => (
            <div
              key={c.id}
              className={`group relative mb-1 flex items-center gap-2 rounded-lg px-2 py-2 text-meta transition-colors ${
                c.id === activeId ? "bg-black/8" : "hover:bg-black/5"
              }`}
            >
              {renamingId === c.id ? (
                <input
                  autoFocus
                  defaultValue={c.title}
                  onBlur={(e) => {
                    renameChat(c.id, e.target.value)
                    setRenamingId(null)
                  }}
                  onKeyDown={(e) => {
                    if (e.key === "Enter") (e.target as HTMLInputElement).blur()
                    if (e.key === "Escape") setRenamingId(null)
                  }}
                  className="min-w-0 flex-1 rounded bg-black/8 px-1.5 py-0.5 text-black focus:outline-none focus-visible:ring-2 focus-visible:ring-accent"
                />
              ) : (
                <button onClick={() => openChat(c.id)} className="min-w-0 flex-1 truncate text-left text-black/80">
                  {c.title}
                </button>
              )}

              <button
                aria-label="Chat options"
                onClick={() => setMenuFor((m) => (m === c.id ? null : c.id))}
                className="grid size-6 shrink-0 place-items-center rounded text-black/40 transition-colors hover:bg-black/5 hover:text-black"
              >
                <DotsIcon />
              </button>

              {menuFor === c.id && (
                <div className="absolute right-2 top-9 z-10 w-32 overflow-hidden rounded-lg border border-black/10 bg-white shadow-xl">
                  <button
                    onClick={() => {
                      setRenamingId(c.id)
                      setMenuFor(null)
                    }}
                    className="flex w-full items-center gap-2 px-3 py-2 text-left text-meta text-black/80 hover:bg-black/5"
                  >
                    <PencilIcon />
                    Rename
                  </button>
                  <button
                    onClick={() => {
                      const wasActive = c.id === activeId
                      const isLast = chats.length === 1
                      deleteChat(c.id)
                      setMenuFor(null)
                      if (wasActive && isLast) navigate("/")
                    }}
                    className="flex w-full items-center gap-2 px-3 py-2 text-left text-meta text-red-500 hover:bg-black/5"
                  >
                    <TrashIcon />
                    Delete
                  </button>
                </div>
              )}
            </div>
          ))}
        </div>
      )}

      {/* Expanded: knowledge base and model status */}
      {expanded && (
        <div className="border-t border-black/8 px-4 py-4">
          <p className="pb-2 text-label font-semibold uppercase tracking-wide text-black/40">Knowledge base</p>
          <div className="flex items-center gap-2 text-meta text-black/80">
            <span className={`size-2 shrink-0 rounded-full ${info.dot}`} />
            <span>{info.label}</span>
          </div>
          {info.detail && <p className="mt-1 break-words pl-4 text-small leading-snug text-black/50">{info.detail}</p>}

          <input ref={fileInputRef} type="file" multiple accept=".txt,.pdf,.docx" onChange={replaceDocuments} className="hidden" />
          <button
            onClick={() => fileInputRef.current?.click()}
            disabled={!online || busy}
            className="mt-3 w-full rounded-lg border border-black/15 px-3 py-1.5 text-small font-medium text-black/80 transition-colors hover:bg-black/5 disabled:cursor-not-allowed disabled:opacity-40"
          >
            Replace documents
          </button>
          {indexMessage && <p className="mt-2 text-small leading-snug text-black/50">{indexMessage}</p>}
        </div>
      )}
    </aside>
  )
}
