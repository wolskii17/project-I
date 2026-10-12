import { useRef, useState } from "react"
import { useNavigate } from "react-router-dom"
import FileChips from "../components/FileChips"
import Sidebar from "../components/Sidebar"
import { ArrowUpIcon, FileIcon } from "../components/icons"
import { useStore } from "../store"

export default function Home() {
  const navigate = useNavigate()
  const { submit, busy, status } = useStore()
  const [query, setQuery] = useState("")
  const [attachedFiles, setAttachedFiles] = useState<File[]>([])
  const fileInputRef = useRef<HTMLInputElement>(null)

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const picked = Array.from(e.target.files ?? [])
    e.target.value = ""
    if (picked.length > 0) setAttachedFiles((prev) => [...prev, ...picked])
  }

  // Starts the question in the shared store, then moves to the chat screen to watch it.
  const send = () => {
    const chatId = submit(query, attachedFiles, null)
    if (chatId) navigate("/chat-interface")
  }

  const online = status !== null && status !== "offline"
  const hint = !online
    ? status === null
      ? "Connecting to the pipeline server…"
      : "Pipeline server is offline. Start it with python api.py."
    : attachedFiles.length > 0
      ? "Attached files replace the current knowledge base."
      : status.indexed
        ? `${status.chunks} chunks indexed${status.model_loaded ? "" : " · loading model…"}`
        : "No documents indexed yet. Attach some files to begin."

  return (
    <div className="relative flex size-full overflow-hidden bg-canvas">
      <Sidebar defaultExpanded={false} />

      {/* Centered circular card */}
      <div className="relative flex size-full min-w-0 items-center justify-center p-6">
        <div className="flex aspect-square w-[clamp(500px,36vw,700px)] max-w-[min(92vw,86vh)] shrink-0 flex-col items-center justify-center rounded-full bg-white shadow-[0_20px_60px_-15px_rgba(20,26,80,0.45)]">
          <div className="flex w-[80%] flex-col items-center">
            <h1 className="text-[clamp(52px,3.7vw,72px)] font-extrabold leading-none tracking-tight text-black">Insights.</h1>

            <form
              onSubmit={(e) => {
                e.preventDefault()
                send()
              }}
              className="mt-8 w-full"
            >
              <div className="relative rounded-2xl border border-neutral-300 bg-white p-4 transition-colors focus-within:border-accent">
                <textarea
                  value={query}
                  onChange={(e) => setQuery(e.target.value)}
                  onKeyDown={(e) => {
                    // Enter sends, Shift+Enter makes a new line
                    if (e.key === "Enter" && !e.shiftKey) {
                      e.preventDefault()
                      send()
                    }
                  }}
                  placeholder="Ask a question about your documents…"
                  rows={3}
                  className="w-full resize-none bg-transparent pb-8 pr-1 align-top text-body leading-relaxed text-black placeholder:text-neutral-400 focus:outline-none"
                />

                {attachedFiles.length > 0 && (
                  <div className="mb-8 pt-1">
                    <FileChips
                      names={attachedFiles.map((f) => f.name)}
                      max={2}
                      onRemove={(i) => setAttachedFiles((prev) => prev.filter((_, idx) => idx !== i))}
                      onClear={() => setAttachedFiles([])}
                    />
                  </div>
                )}

                <input type="file" ref={fileInputRef} onChange={handleFileChange} multiple accept=".txt,.pdf,.docx" className="hidden" />

                {/* Inset controls, bottom-right */}
                <div className="absolute bottom-4 right-4 flex items-center gap-2">
                  <button
                    type="button"
                    aria-label="Attach files"
                    title="Attach .txt, .pdf or .docx files"
                    onClick={() => fileInputRef.current?.click()}
                    className="grid size-7 shrink-0 place-items-center rounded-full border border-neutral-300 bg-white text-neutral-600 transition-colors hover:border-neutral-400 hover:bg-neutral-50 focus:outline-none focus-visible:ring-2 focus-visible:ring-accent"
                  >
                    <FileIcon />
                  </button>
                  <button
                    type="submit"
                    aria-label="Ask"
                    disabled={busy || !online || (!query.trim() && attachedFiles.length === 0)}
                    className="grid size-7 shrink-0 place-items-center rounded-full bg-charcoal text-white transition-all hover:bg-black active:scale-90 focus:outline-none focus-visible:ring-2 focus-visible:ring-accent disabled:cursor-not-allowed disabled:opacity-30"
                  >
                    <ArrowUpIcon size={14} />
                  </button>
                </div>
              </div>
            </form>

            <p className="mt-3 h-4 text-center text-small text-neutral-500">{hint}</p>
          </div>
        </div>
      </div>

      {/* Bottom-right footer */}
      <div className="absolute bottom-6 right-6 text-right leading-tight">
        <p className="text-small font-bold text-white">Insights.</p>
        <p className="text-label font-normal text-white/70">Evidence pruning for answers you can check.</p>
      </div>
    </div>
  )
}
