import { useEffect, useRef, useState } from "react"
import { useLocation, useNavigate } from "react-router-dom"

type Message = { id: string; role: "user" | "ai"; text: string; files?: string[] }
type Chat = { id: string; title: string; messages: Message[] }

const uid = () => Math.random().toString(36).slice(2, 9)

const seedMessages: Message[] = [
  {
    id: uid(),
    role: "user",
    text: "Which regions drove last quarter's revenue growth?",
  },
  {
    id: uid(),
    role: "ai",
    text: "APAC led with 34% quarter-over-quarter growth, driven mainly by new enterprise accounts in Singapore and Tokyo. EMEA held steady at 12%, while North America softened slightly to 8% as several renewals slipped into the next cycle. Net-net, APAC now accounts for nearly a third of total bookings.",
  },
  { id: uid(), role: "user", text: "What's the biggest risk to the forecast?" },
  {
    id: uid(),
    role: "ai",
    text: "Concentration. Roughly 40% of the pipeline sits with a handful of large deals still in late-stage negotiation. If two of the top five slip, the quarter falls short of target. Worth building a mitigation plan around mid-market velocity to reduce dependence on those anchors.",
  },
]

const initialChats: Chat[] = [
  { id: uid(), title: "Q3 revenue review", messages: seedMessages },
  { id: uid(), title: "Pipeline risk analysis", messages: [] },
  { id: uid(), title: "APAC expansion notes", messages: [] },
]

export default function ChatInterface() {
  const location = useLocation()
  const navigate = useNavigate()
  const navState = location.state as { query?: string; files?: string[] } | null
  const initialQuery = navState?.query
  const initialFiles = navState?.files

  const [chats, setChats] = useState<Chat[]>(() => {
    if (initialQuery || (initialFiles && initialFiles.length > 0)) {
      const first = initialChats[0]
      return [
        {
          ...first,
          messages: [
            { id: uid(), role: "user", text: initialQuery || "", files: initialFiles },
            ...first.messages,
          ],
        },
        ...initialChats.slice(1),
      ]
    }
    return initialChats
  })
  const [activeId, setActiveId] = useState(chats[0].id)
  const [expanded, setExpanded] = useState(true)
  const [draft, setDraft] = useState("")
  const [attachedFiles, setAttachedFiles] = useState<File[]>([])
  const [menuFor, setMenuFor] = useState<string | null>(null)
  const [renamingId, setRenamingId] = useState<string | null>(null)
  const [editingMsgId, setEditingMsgId] = useState<string | null>(null)
  const [editDraft, setEditDraft] = useState("")
  const [copiedId, setCopiedId] = useState<string | null>(null)

  const scrollRef = useRef<HTMLDivElement>(null)
  const fileInputRef = useRef<HTMLInputElement>(null)
  const activeChat = chats.find((c) => c.id === activeId)!

  useEffect(() => {
    scrollRef.current?.scrollTo({ top: scrollRef.current.scrollHeight })
  }, [activeChat.messages.length, activeId])

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files.length > 0) {
      const newFiles = Array.from(e.target.files)
      setAttachedFiles((prev) => [...prev, ...newFiles])
    }
  }

  const removeFile = (indexToRemove: number) => {
    setAttachedFiles((prev) => prev.filter((_, idx) => idx !== indexToRemove))
  }

  const updateActive = (fn: (m: Message[]) => Message[]) =>
    setChats((cs) => cs.map((c) => (c.id === activeId ? { ...c, messages: fn(c.messages) } : c)))

  const send = () => {
    const text = draft.trim()
    if (!text && attachedFiles.length === 0) return
    const fileNames = attachedFiles.map((f) => f.name)
    updateActive((m) => [
      ...m,
      {
        id: uid(),
        role: "user",
        text,
        files: fileNames.length > 0 ? fileNames : undefined,
      },
    ])
    setDraft("")
    setAttachedFiles([])
  }

  const newChat = () => {
    navigate("/")
  }

  const deleteChat = (id: string) => {
    setChats((cs) => {
      const next = cs.filter((c) => c.id !== id)
      if (id === activeId && next.length) setActiveId(next[0].id)
      return next.length ? next : [{ id: uid(), title: "New chat", messages: [] }]
    })
    setMenuFor(null)
  }

  const renameChat = (id: string, title: string) => {
    setChats((cs) => cs.map((c) => (c.id === id ? { ...c, title: title.trim() || "Untitled" } : c)))
    setRenamingId(null)
  }

  // Delete the query together with the AI answer that follows it
  const deletePair = (id: string) =>
    updateActive((m) => {
      const i = m.findIndex((x) => x.id === id)
      if (i === -1) return m
      const removeAnswer = m[i + 1]?.role === "ai"
      return m.filter((_, idx) => idx !== i && !(removeAnswer && idx === i + 1))
    })

  // Focus the rewrite field and drop the cursor at the end of the text
  const focusAtEnd = (el: HTMLTextAreaElement | null) => {
    if (!el) return
    el.focus()
    const len = el.value.length
    el.setSelectionRange(len, len)
  }

  const startRewrite = (msg: Message) => {
    setEditingMsgId(msg.id)
    setEditDraft(msg.text)
  }
  const saveRewrite = (id: string) => {
    updateActive((m) => m.map((x) => (x.id === id ? { ...x, text: editDraft.trim() || x.text } : x)))
    setEditingMsgId(null)
  }

  const copyText = (msg: Message) => {
    navigator.clipboard?.writeText(msg.text)
    setCopiedId(msg.id)
    setTimeout(() => setCopiedId((c) => (c === msg.id ? null : c)), 1500)
  }

  return (
    <div className="flex size-full overflow-hidden bg-canvas">
      {/* Left navigation / history rail */}
      <aside
        className={`flex shrink-0 flex-col bg-white text-black transition-[width] duration-300 ${
          expanded ? "w-[260px]" : "w-[70px]"
        }`}
      >
        {/* Rail header */}
        <div className={`flex items-center gap-2 p-4 ${expanded ? "justify-between" : "justify-center"}`}>
          <button
            aria-label={expanded ? "Collapse sidebar" : "Expand sidebar"}
            onClick={() => setExpanded((e) => !e)}
            className="grid size-8 place-items-center rounded-lg text-black/50 transition-colors hover:bg-black/5 hover:text-black"
          >
            <svg width="18" height="18" viewBox="0 0 18 18" fill="none">
              <path d="M3 4.5h12M3 9h12M3 13.5h12" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" />
            </svg>
          </button>
          {expanded && (
            <button
              aria-label="New chat"
              onClick={newChat}
              className="grid size-8 place-items-center rounded-lg text-black/50 transition-colors hover:bg-black/5 hover:text-black"
            >
              <svg width="18" height="18" viewBox="0 0 18 18" fill="none">
                <path d="M9 3.5v11M3.5 9h11" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" />
              </svg>
            </button>
          )}
        </div>

        {/* Collapsed: new-chat + status dot */}
        {!expanded && (
          <div className="flex flex-1 flex-col items-center gap-4 pt-2">
            <button
              aria-label="New chat"
              onClick={newChat}
              className="grid size-9 place-items-center rounded-full text-black/50 transition-colors hover:bg-black/5 hover:text-black"
            >
              <svg width="18" height="18" viewBox="0 0 18 18" fill="none">
                <path d="M9 3.5v11M3.5 9h11" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" />
              </svg>
            </button>
            <div className="flex-1" />
          </div>
        )}

        {/* Expanded: chat list */}
        {expanded && (
          <div className="flex-1 overflow-y-auto px-2">
            <p className="px-2 pb-2 pt-1 text-[11px] font-semibold uppercase tracking-wide text-black/40">
              Previous chats
            </p>
            {chats.map((c) => (
              <div
                key={c.id}
                className={`group relative mb-1 flex items-center gap-2 rounded-lg px-2 py-2 text-[13px] transition-colors ${
                  c.id === activeId ? "bg-black/8" : "hover:bg-black/5"
                }`}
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
                    onClick={() => setActiveId(c.id)}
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

      {/* Conversation column */}
      <main className="relative flex min-w-0 flex-1 justify-center">
        <div className="flex w-full max-w-[720px] flex-col px-6">
          <div ref={scrollRef} className="flex flex-1 flex-col gap-4 overflow-y-auto py-8 pb-28">
            {activeChat.messages.length === 0 && (
              <div className="flex flex-1 items-center justify-center text-[14px] text-white/60">
                Ask something to get started.
              </div>
            )}
            {activeChat.messages.map((m) =>
              m.role === "user" ? (
                <div key={m.id} className="group self-stretch">
                  <div className="rounded-2xl bg-white p-4 text-[14px] leading-relaxed text-black">
                    {editingMsgId === m.id ? (
                      <textarea
                        ref={focusAtEnd}
                        value={editDraft}
                        onChange={(e) => setEditDraft(e.target.value)}
                        rows={3}
                        className="w-full resize-none bg-transparent text-[14px] leading-relaxed text-black focus:outline-none"
                      />
                    ) : (
                      <>
                        {m.files && m.files.length > 0 && (
                          <div className="mb-2 flex flex-wrap gap-1.5">
                            {m.files.map((fname, idx) => (
                              <div
                                key={`${fname}-${idx}`}
                                className="flex items-center gap-1.5 rounded-full border border-neutral-200 bg-neutral-100 px-2.5 py-0.5 text-[11px] font-medium text-neutral-700"
                              >
                                <svg width="12" height="12" viewBox="0 0 16 16" fill="none" className="shrink-0 text-neutral-500">
                                  <path d="M4 2.5C4 1.94772 4.44772 1.5 5 1.5H9.58579C9.851 1.5 10.1054 1.60536 10.2929 1.79289L13.2071 4.70711C13.3946 4.89464 13.5 5.149 13.5 5.41421V13.5C13.5 14.0523 13.0523 14.5 12.5 14.5H5C4.44772 14.5 4 14.0523 4 13.5V2.5Z" stroke="currentColor" strokeWidth="1.3" strokeLinecap="round" strokeLinejoin="round"/>
                                  <path d="M9.5 1.5V4.5C9.5 5.05228 9.94772 5.5 10.5 5.5H13.5" stroke="currentColor" strokeWidth="1.3" strokeLinecap="round" strokeLinejoin="round"/>
                                </svg>
                                <span className="max-w-[150px] truncate">{fname}</span>
                              </div>
                            ))}
                          </div>
                        )}
                        <div>{m.text}</div>
                      </>
                    )}
                  </div>
                  <div className="mt-1 flex justify-end gap-1">
                    {editingMsgId === m.id ? (
                      <>
                        <button
                          onClick={() => saveRewrite(m.id)}
                          className="rounded-md bg-white/15 px-2 py-1 text-[12px] text-white hover:bg-white/25"
                        >
                          Save
                        </button>
                        <button
                          onClick={() => setEditingMsgId(null)}
                          className="rounded-md px-2 py-1 text-[12px] text-white/70 hover:bg-white/10"
                        >
                          Cancel
                        </button>
                      </>
                    ) : (
                      <>
                        <button
                          onClick={() => startRewrite(m)}
                          className="flex items-center gap-1.5 rounded-md px-2 py-1 text-[12px] text-white/80 hover:bg-white/10"
                        >
                          <svg width="13" height="13" viewBox="0 0 14 14" fill="none">
                            <path d="M9.5 2.5l2 2L5 11l-2.5.5L3 9l6.5-6.5z" stroke="currentColor" strokeWidth="1.2" strokeLinejoin="round" />
                          </svg>
                          Rewrite
                        </button>
                        <button
                          onClick={() => deletePair(m.id)}
                          className="flex items-center gap-1.5 rounded-md px-2 py-1 text-[12px] text-red-300 hover:bg-white/10"
                        >
                          <svg width="13" height="13" viewBox="0 0 14 14" fill="none">
                            <path d="M2.5 4h9M5.5 4V2.5h3V4M4 4l.5 7.5h5L10 4" stroke="currentColor" strokeWidth="1.2" strokeLinecap="round" strokeLinejoin="round" />
                          </svg>
                          Delete
                        </button>
                      </>
                    )}
                  </div>
                </div>
              ) : (
                <div key={m.id} className="group self-stretch">
                  <div className="rounded-2xl bg-ai p-4 text-[14px] leading-relaxed text-white">
                    {m.text}
                  </div>
                  <div className="mt-1 flex justify-end">
                    <button
                      onClick={() => copyText(m)}
                      className="flex items-center gap-1.5 rounded-md px-2 py-1 text-[12px] text-white/80 hover:bg-white/10"
                    >
                      <svg width="13" height="13" viewBox="0 0 14 14" fill="none">
                        <rect x="4.5" y="4.5" width="7.5" height="7.5" rx="1.5" stroke="currentColor" strokeWidth="1.3" />
                        <path d="M9.5 4.5v-1A1.5 1.5 0 0 0 8 2H3.5A1.5 1.5 0 0 0 2 3.5V8a1.5 1.5 0 0 0 1.5 1.5h1" stroke="currentColor" strokeWidth="1.3" />
                      </svg>
                      {copiedId === m.id ? "Copied" : "Copy"}
                    </button>
                  </div>
                </div>
              )
            )}
          </div>

          {/* Fixed bottom input bar */}
          <div className="pointer-events-none absolute inset-x-0 bottom-6 flex justify-center px-6">
            <div className="pointer-events-auto flex w-full max-w-[720px] flex-col gap-2">
              {/* Attached file chips above input bar */}
              {attachedFiles.length > 0 && (
                <div className="flex flex-wrap gap-1.5 rounded-2xl bg-white/90 p-2.5 backdrop-blur shadow-lg">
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

              <form
                onSubmit={(e) => {
                  e.preventDefault()
                  send()
                }}
                className="flex w-full items-center gap-2 rounded-3xl bg-white py-2 pl-4 pr-2 shadow-[0_16px_40px_-12px_rgba(20,26,80,0.5)]"
              >
                <input
                  type="file"
                  ref={fileInputRef}
                  onChange={handleFileChange}
                  multiple
                  className="hidden"
                />
                <button
                  type="button"
                  aria-label="Attach files"
                  onClick={() => fileInputRef.current?.click()}
                  className="grid size-8 shrink-0 place-items-center rounded-full border border-neutral-200 bg-neutral-50 text-neutral-600 transition-colors hover:border-neutral-300 hover:bg-neutral-100 focus:outline-none focus-visible:ring-2 focus-visible:ring-accent"
                >
                  <svg width="15" height="15" viewBox="0 0 16 16" fill="none">
                    <path d="M4 2.5C4 1.94772 4.44772 1.5 5 1.5H9.58579C9.851 1.5 10.1054 1.60536 10.2929 1.79289L13.2071 4.70711C13.3946 4.89464 13.5 5.149 13.5 5.41421V13.5C13.5 14.0523 13.0523 14.5 12.5 14.5H5C4.44772 14.5 4 14.0523 4 13.5V2.5Z" stroke="currentColor" strokeWidth="1.3" strokeLinecap="round" strokeLinejoin="round"/>
                    <path d="M9.5 1.5V4.5C9.5 5.05228 9.94772 5.5 10.5 5.5H13.5" stroke="currentColor" strokeWidth="1.3" strokeLinecap="round" strokeLinejoin="round"/>
                  </svg>
                </button>
                <input
                  value={draft}
                  onChange={(e) => setDraft(e.target.value)}
                  placeholder="What's next?"
                  className="min-w-0 flex-1 bg-transparent text-[14px] text-black placeholder:text-neutral-400 focus:outline-none"
                />
                <button
                  type="submit"
                  aria-label="Send"
                  className="grid size-9 shrink-0 place-items-center rounded-full bg-charcoal text-white transition-colors hover:bg-black active:scale-90 focus:outline-none focus-visible:ring-2 focus-visible:ring-accent"
                >
                  <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
                    <path d="M8 13V3M8 3L4 7M8 3l4 4" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" strokeLinejoin="round" />
                  </svg>
                </button>
              </form>
            </div>
          </div>
        </div>


      </main>
    </div>
  )
}
