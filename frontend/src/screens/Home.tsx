import { useState, useRef } from "react"
import { useNavigate } from "react-router-dom"

type Chat = { id: string; title: string }

const initialChats: Chat[] = [
  { id: "1", title: "Q3 revenue review" },
  { id: "2", title: "Pipeline risk analysis" },
  { id: "3", title: "APAC expansion notes" },
]

export default function Home() {
  const navigate = useNavigate()
  const [query, setQuery] = useState("")
  const [attachedFiles, setAttachedFiles] = useState<File[]>([])
  const [navExpanded, setNavExpanded] = useState(false)
  const [chats, setChats] = useState<Chat[]>(initialChats)
  const [menuFor, setMenuFor] = useState<string | null>(null)
  const [renamingId, setRenamingId] = useState<string | null>(null)
  const fileInputRef = useRef<HTMLInputElement>(null)

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files.length > 0) {
      const newFiles = Array.from(e.target.files)
      setAttachedFiles((prev) => [...prev, ...newFiles])
    }
  }

  const removeFile = (indexToRemove: number) => {
    setAttachedFiles((prev) => prev.filter((_, idx) => idx !== indexToRemove))
  }

  const deleteChat = (id: string) => {
    setChats((cs) => cs.filter((c) => c.id !== id))
    setMenuFor(null)
  }

  const renameChat = (id: string, title: string) => {
    setChats((cs) => cs.map((c) => (c.id === id ? { ...c, title: title.trim() || "Untitled" } : c)))
    setRenamingId(null)
  }

  const submit = () => {
    const fileNames = attachedFiles.map((f) => f.name)
    navigate("/chat-interface", { state: { query: query.trim(), files: fileNames } })
  }

  return (
    <div className="flex size-full overflow-hidden bg-canvas">
      {/* Left Navigation Sidebar */}
      <aside
        className={`flex shrink-0 flex-col bg-white text-black transition-[width] duration-300 ${
          navExpanded ? "w-[260px]" : "w-[70px]"
        }`}
      >
        {/* Rail header */}
        <div className={`flex items-center gap-2 p-4 ${navExpanded ? "justify-between" : "justify-center"}`}>
          <button
            aria-label={navExpanded ? "Collapse sidebar" : "Expand sidebar"}
            onClick={() => setNavExpanded((e) => !e)}
            className="grid size-8 place-items-center rounded-lg text-black/50 transition-colors hover:bg-black/5 hover:text-black"
          >
            <svg width="18" height="18" viewBox="0 0 18 18" fill="none">
              <path d="M3 4.5h12M3 9h12M3 13.5h12" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" />
            </svg>
          </button>
          {navExpanded && (
            <button
              aria-label="New chat"
              onClick={() => {
                setQuery("")
                setAttachedFiles([])
              }}
              className="grid size-8 place-items-center rounded-lg text-black/50 transition-colors hover:bg-black/5 hover:text-black"
            >
              <svg width="18" height="18" viewBox="0 0 18 18" fill="none">
                <path d="M9 3.5v11M3.5 9h11" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" />
              </svg>
            </button>
          )}
        </div>

        {/* Collapsed view */}
        {!navExpanded && (
          <div className="flex flex-1 flex-col items-center gap-4 pt-2">
            <button
              aria-label="New chat"
              onClick={() => {
                setQuery("")
                setAttachedFiles([])
              }}
              className="grid size-9 place-items-center rounded-full text-black/50 transition-colors hover:bg-black/5 hover:text-black"
            >
              <svg width="18" height="18" viewBox="0 0 18 18" fill="none">
                <path d="M9 3.5v11M3.5 9h11" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" />
              </svg>
            </button>
            <div className="flex-1" />
          </div>
        )}

        {/* Expanded view */}
        {navExpanded && (
          <div className="flex-1 overflow-y-auto px-2">
            <p className="px-2 pb-2 pt-1 text-[11px] font-semibold uppercase tracking-wide text-black/40">
              Previous chats
            </p>
            {chats.map((c) => (
              <div
                key={c.id}
                className="group relative mb-1 flex items-center gap-2 rounded-lg px-2 py-2 text-[13px] transition-colors hover:bg-black/5"
              >
                {renamingId === c.id ? (
                  <input
                    autoFocus
                    defaultValue={c.title}
                    onBlur={(e) => renameChat(c.id, e.target.value)}
                    onKeyDown={(e) => {
                      if (e.key === "Enter") renameChat(c.id, (e.target as HTMLInputElement).value)
                      if (e.key === "Escape") setRenamingId(null)
                    }}
                    className="min-w-0 flex-1 rounded bg-black/8 px-1.5 py-0.5 text-black focus:outline-none focus-visible:ring-2 focus-visible:ring-accent"
                  />
                ) : (
                  <button
                    onClick={() => navigate("/chat-interface")}
                    className="min-w-0 flex-1 truncate text-left text-black/80"
                  >
                    {c.title}
                  </button>
                )}

                <button
                  aria-label="Chat options"
                  onClick={() => setMenuFor((m) => (m === c.id ? null : c.id))}
                  className="grid size-6 shrink-0 place-items-center rounded text-black/40 transition-colors hover:bg-black/5 hover:text-black"
                >
                  <svg width="16" height="16" viewBox="0 0 16 16" fill="currentColor">
                    <circle cx="8" cy="3" r="1.3" /><circle cx="8" cy="8" r="1.3" /><circle cx="8" cy="13" r="1.3" />
                  </svg>
                </button>

                {menuFor === c.id && (
                  <div className="absolute right-2 top-9 z-10 w-32 overflow-hidden rounded-lg border border-black/10 bg-white shadow-xl">
                    <button
                      onClick={() => {
                        setRenamingId(c.id)
                        setMenuFor(null)
                      }}
                      className="flex w-full items-center gap-2 px-3 py-2 text-left text-[13px] text-black/80 hover:bg-black/5"
                    >
                      <svg width="13" height="13" viewBox="0 0 14 14" fill="none">
                        <path d="M9.5 2.5l2 2L5 11l-2.5.5L3 9l6.5-6.5z" stroke="currentColor" strokeWidth="1.2" strokeLinejoin="round" />
                      </svg>
                      Rename
                    </button>
                    <button
                      onClick={() => deleteChat(c.id)}
                      className="flex w-full items-center gap-2 px-3 py-2 text-left text-[13px] text-red-500 hover:bg-black/5"
                    >
                      <svg width="13" height="13" viewBox="0 0 14 14" fill="none">
                        <path d="M2.5 4h9M5.5 4V2.5h3V4M4 4l.5 7.5h5L10 4" stroke="currentColor" strokeWidth="1.2" strokeLinecap="round" strokeLinejoin="round" />
                      </svg>
                      Delete
                    </button>
                  </div>
                )}
              </div>
            ))}
          </div>
        )}
      </aside>

      {/* Centered circular card */}
      <div className="relative flex size-full items-center justify-center p-6 min-w-0">
        <div className="flex aspect-square w-[500px] max-w-[92vw] shrink-0 flex-col items-center justify-center rounded-full bg-white shadow-[0_20px_60px_-15px_rgba(20,26,80,0.45)]">
          <div className="flex w-[400px] max-w-[80%] flex-col items-center">
            <h1 className="text-[52px] font-extrabold leading-none tracking-tight text-black">
              Insights.
            </h1>

            <form
              onSubmit={(e) => {
                e.preventDefault()
                submit()
              }}
              className="mt-8 w-full"
            >
              <div className="relative rounded-2xl border border-neutral-300 bg-white p-4 transition-colors focus-within:border-accent">
                <textarea
                  value={query}
                  onChange={(e) => setQuery(e.target.value)}
                  placeholder="What up? The sky…"
                  rows={3}
                  className="w-full resize-none bg-transparent pr-1 pb-8 align-top text-[14px] leading-relaxed text-black placeholder:text-neutral-400 focus:outline-none"
                />

                {/* Attached file chips */}
                {attachedFiles.length > 0 && (
                  <div className="mb-8 flex flex-wrap gap-1.5 pt-1">
                    {attachedFiles.map((file, idx) => (
                      <div
                        key={`${file.name}-${idx}`}
                        className="flex items-center gap-1.5 rounded-full border border-neutral-200 bg-neutral-100 px-2.5 py-0.5 text-[11px] font-medium text-neutral-700"
                      >
                        <svg width="12" height="12" viewBox="0 0 16 16" fill="none" className="shrink-0 text-neutral-500">
                          <path d="M4 2.5C4 1.94772 4.44772 1.5 5 1.5H9.58579C9.851 1.5 10.1054 1.60536 10.2929 1.79289L13.2071 4.70711C13.3946 4.89464 13.5 5.149 13.5 5.41421V13.5C13.5 14.0523 13.0523 14.5 12.5 14.5H5C4.44772 14.5 4 14.0523 4 13.5V2.5Z" stroke="currentColor" strokeWidth="1.3" strokeLinecap="round" strokeLinejoin="round"/>
                          <path d="M9.5 1.5V4.5C9.5 5.05228 9.94772 5.5 10.5 5.5H13.5" stroke="currentColor" strokeWidth="1.3" strokeLinecap="round" strokeLinejoin="round"/>
                        </svg>
                        <span className="max-w-[120px] truncate">{file.name}</span>
                        <button
                          type="button"
                          onClick={() => removeFile(idx)}
                          className="rounded-full p-0.5 hover:bg-neutral-200 text-neutral-500 hover:text-neutral-800"
                          aria-label={`Remove ${file.name}`}
                        >
                          <svg width="10" height="10" viewBox="0 0 12 12" fill="none">
                            <path d="M2.5 2.5L9.5 9.5M9.5 2.5L2.5 9.5" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round"/>
                          </svg>
                        </button>
                      </div>
                    ))}
                  </div>
                )}

                {/* Hidden File Input */}
                <input
                  type="file"
                  ref={fileInputRef}
                  onChange={handleFileChange}
                  multiple
                  className="hidden"
                />

                {/* Inset controls, bottom-right */}
                <div className="absolute bottom-4 right-4 flex items-center gap-2">
                  <button
                    type="button"
                    aria-label="Attach files"
                    onClick={() => fileInputRef.current?.click()}
                    className="grid size-7 shrink-0 place-items-center rounded-full border border-neutral-300 bg-white text-neutral-600 transition-colors hover:border-neutral-400 hover:bg-neutral-50 focus:outline-none focus-visible:ring-2 focus-visible:ring-accent"
                  >
                    <svg width="15" height="15" viewBox="0 0 16 16" fill="none">
                      <path d="M4 2.5C4 1.94772 4.44772 1.5 5 1.5H9.58579C9.851 1.5 10.1054 1.60536 10.2929 1.79289L13.2071 4.70711C13.3946 4.89464 13.5 5.149 13.5 5.41421V13.5C13.5 14.0523 13.0523 14.5 12.5 14.5H5C4.44772 14.5 4 14.0523 4 13.5V2.5Z" stroke="currentColor" strokeWidth="1.3" strokeLinecap="round" strokeLinejoin="round"/>
                      <path d="M9.5 1.5V4.5C9.5 5.05228 9.94772 5.5 10.5 5.5H13.5" stroke="currentColor" strokeWidth="1.3" strokeLinecap="round" strokeLinejoin="round"/>
                    </svg>
                  </button>
                  <button
                    type="submit"
                    aria-label="Go to chat"
                    className="grid size-7 shrink-0 place-items-center rounded-md text-black transition-all hover:text-neutral-600 active:scale-90 focus:outline-none focus-visible:ring-2 focus-visible:ring-accent"
                  >
                    <svg width="16" height="16" viewBox="0 0 14 14" fill="none">
                      <path
                        d="M7 12V2M7 2L3 6M7 2l4 4"
                        stroke="currentColor"
                        strokeWidth="1.6"
                        strokeLinecap="round"
                        strokeLinejoin="round"
                      />
                    </svg>
                  </button>
                </div>
              </div>
            </form>
          </div>
        </div>
      </div>

        {/* Bottom-right footer */}
        <div className="absolute bottom-6 right-6 text-right leading-tight">
          <p className="text-[12px] font-bold text-white">Insights.</p>
          <p className="text-[11px] font-normal text-white/70">
            Questions? We've got answers.
          </p>
        </div>
    </div>
  )
}
