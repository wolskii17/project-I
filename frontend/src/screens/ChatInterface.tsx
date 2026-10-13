import { useEffect, useRef, useState } from "react"
import { Navigate } from "react-router-dom"
import AnswerCard, { PendingCard } from "../components/AnswerCard"
import FileChips from "../components/FileChips"
import RunOptions from "../components/RunOptions"
import Sidebar from "../components/Sidebar"
import { ArrowUpIcon, FileIcon, PencilIcon, TrashIcon } from "../components/icons"
import { useStore, type Turn } from "../store"

export default function ChatInterface() {
  const { chats, activeId, submit, rerun, retryMore, deleteTurn, busy, status, settings } = useStore()
  const [draft, setDraft] = useState("")
  const [attachedFiles, setAttachedFiles] = useState<File[]>([])
  const [editingId, setEditingId] = useState<string | null>(null)
  const [editDraft, setEditDraft] = useState("")

  const scrollRef = useRef<HTMLDivElement>(null)
  const fileInputRef = useRef<HTMLInputElement>(null)
  const activeChat = chats.find((c) => c.id === activeId)

  // Keep the newest answer in view: scroll down whenever a turn is added or filled in.
  const progress = activeChat?.turns.map((t) => `${t.id}${t.status}${t.baseline ? "b" : ""}${t.pruned ? "p" : ""}`).join("|")
  useEffect(() => {
    scrollRef.current?.scrollTo({ top: scrollRef.current.scrollHeight, behavior: "smooth" })
  }, [progress, activeId])

  // Opened directly, or the last chat was deleted: nothing to show, go to the home screen.
  if (!activeChat) return <Navigate to="/" replace />

  const online = status !== null && status !== "offline"
  const modelLoaded = online && status.model_loaded
  // Two answers side by side need more room than one.
  const wide = settings.mode === "compare" || activeChat.turns.some((t) => t.mode === "compare")
  const column = wide ? "max-w-[1680px]" : "max-w-[980px]"

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const picked = Array.from(e.target.files ?? [])
    e.target.value = ""
    if (picked.length > 0) setAttachedFiles((prev) => [...prev, ...picked])
  }

  const send = () => {
    if (submit(draft, attachedFiles, activeChat.id)) {
      setDraft("")
      setAttachedFiles([])
    }
  }

  // Focus the rewrite field and drop the cursor at the end of the text
  const focusAtEnd = (el: HTMLTextAreaElement | null) => {
    if (!el || document.activeElement === el) return
    el.focus()
    el.setSelectionRange(el.value.length, el.value.length)
  }

  const saveRewrite = (turn: Turn) => {
    if (editDraft.trim() && !busy) rerun(activeChat.id, turn.id, editDraft)
    setEditingId(null)
  }

  const smallButton = "flex items-center gap-1.5 rounded-md px-2 py-1 text-small hover:bg-white/10 disabled:cursor-not-allowed disabled:opacity-40"

  return (
    <div className="flex size-full overflow-hidden bg-canvas">
      <Sidebar defaultExpanded />

      {/* Conversation column */}
      <main className="relative flex min-w-0 flex-1 justify-center">
        <div className={`flex w-full flex-col px-6 2xl:px-10 transition-[max-width] duration-300 ${column}`}>
          <div ref={scrollRef} className="flex min-h-0 flex-1 flex-col gap-4 overflow-y-auto pb-4 pt-8">
            {activeChat.turns.length === 0 && (
              <div className="flex flex-1 items-center justify-center text-body text-white/60">Ask something to get started.</div>
            )}

            {activeChat.turns.map((turn) => (
              <div key={turn.id} className="flex flex-col gap-3">
                {/* The question */}
                <div>
                  <div className="rounded-2xl bg-white p-4 text-body leading-relaxed text-black 2xl:p-5">
                    {editingId === turn.id ? (
                      <textarea
                        ref={focusAtEnd}
                        value={editDraft}
                        onChange={(e) => setEditDraft(e.target.value)}
                        rows={2}
                        className="w-full resize-none bg-transparent text-body leading-relaxed text-black focus:outline-none"
                      />
                    ) : (
                      <>
                        {turn.files && turn.files.length > 0 && (
                          <div className={turn.question ? "mb-2" : ""}>
                            <FileChips names={turn.files} />
                          </div>
                        )}
                        {turn.question && <div>{turn.question}</div>}
                      </>
                    )}
                  </div>
                  <div className="mt-1 flex justify-end gap-1">
                    {editingId === turn.id ? (
                      <>
                        <button onClick={() => saveRewrite(turn)} disabled={busy} className={`${smallButton} bg-white/15 text-white hover:bg-white/25`}>
                          Ask again
                        </button>
                        <button onClick={() => setEditingId(null)} className={`${smallButton} text-white/70`}>
                          Cancel
                        </button>
                      </>
                    ) : (
                      <>
                        {turn.question && (
                          <button
                            onClick={() => {
                              setEditingId(turn.id)
                              setEditDraft(turn.question)
                            }}
                            disabled={busy}
                            className={`${smallButton} text-white/80`}
                          >
                            <PencilIcon />
                            Rewrite
                          </button>
                        )}
                        <button
                          onClick={() => deleteTurn(activeChat.id, turn.id)}
                          disabled={busy && turn.status !== "done" && turn.status !== "error"}
                          className={`${smallButton} text-red-300`}
                        >
                          <TrashIcon />
                          Delete
                        </button>
                      </>
                    )}
                  </div>
                </div>

                {/* What came back */}
                <TurnAnswer turn={turn} modelLoaded={modelLoaded} busy={busy} onRetry={() => retryMore(activeChat.id, turn.id)} />
              </div>
            ))}
          </div>

          {/* Input bar. It sits below the scrolling area, so answers never slide under it. */}
          <div className="shrink-0 pb-6 pt-2">
            <div className="flex w-full flex-col gap-2">
              <RunOptions />

              {attachedFiles.length > 0 && (
                <div className="rounded-2xl bg-white/90 p-2.5 shadow-lg backdrop-blur">
                  <FileChips
                    names={attachedFiles.map((f) => f.name)}
                    onRemove={(i) => setAttachedFiles((prev) => prev.filter((_, idx) => idx !== i))}
                    onClear={() => setAttachedFiles([])}
                  />
                  <p className="mt-1.5 px-1 text-label text-neutral-500">Sending these replaces the current knowledge base.</p>
                </div>
              )}

              <form
                onSubmit={(e) => {
                  e.preventDefault()
                  send()
                }}
                className="flex w-full items-center gap-2 rounded-3xl bg-white py-2 pl-4 pr-2 2xl:py-2.5 2xl:pl-5 shadow-[0_16px_40px_-12px_rgba(20,26,80,0.5)]"
              >
                <input type="file" ref={fileInputRef} onChange={handleFileChange} multiple accept=".txt,.pdf,.docx" className="hidden" />
                <button
                  type="button"
                  aria-label="Attach files"
                  title="Attach .txt, .pdf or .docx files"
                  onClick={() => fileInputRef.current?.click()}
                  className="grid size-8 shrink-0 place-items-center rounded-full border border-neutral-200 bg-neutral-50 text-neutral-600 transition-colors hover:border-neutral-300 hover:bg-neutral-100 focus:outline-none focus-visible:ring-2 focus-visible:ring-accent"
                >
                  <FileIcon />
                </button>
                <input
                  value={draft}
                  onChange={(e) => setDraft(e.target.value)}
                  placeholder={busy ? "Working on the last question…" : "Ask another question"}
                  className="min-w-0 flex-1 bg-transparent text-body text-black placeholder:text-neutral-400 focus:outline-none"
                />
                <button
                  type="submit"
                  aria-label="Send"
                  disabled={busy || !online || (!draft.trim() && attachedFiles.length === 0)}
                  className="grid size-9 shrink-0 place-items-center rounded-full bg-charcoal text-white transition-colors hover:bg-black active:scale-90 focus:outline-none focus-visible:ring-2 focus-visible:ring-accent disabled:cursor-not-allowed disabled:opacity-30"
                >
                  <ArrowUpIcon />
                </button>
              </form>
            </div>
          </div>
        </div>
      </main>
    </div>
  )
}

// The answer area of one turn: a note about indexing, one or two answer cards, or an error.
function TurnAnswer({ turn, modelLoaded, busy, onRetry }: { turn: Turn; modelLoaded: boolean; busy: boolean; onRetry: () => void }) {
  // One switch for both cards, so the two evidence lists open side by side.
  const [evidenceOpen, setEvidenceOpen] = useState(false)
  const toggleEvidence = () => setEvidenceOpen((o) => !o)
  const working = turn.status === "indexing" || turn.status === "running"
  const waitText = modelLoaded ? "Retrieving, then answering…" : "Loading the model first, about half a minute…"

  const wantsBaseline = turn.mode !== "pruned"
  const wantsPruned = turn.mode !== "baseline"

  return (
    <>
      {turn.note && <p className="px-1 text-small text-white/75">{turn.note}</p>}

      {turn.status === "indexing" && <PendingCard label="Knowledge base" detail="Reading, chunking and embedding the files…" />}

      {(turn.baseline || turn.pruned || turn.status === "running") && (
        <div className={`grid gap-x-3 gap-y-0 ${turn.mode === "compare" ? "max-md:[&>*+*]:mt-3 md:grid-cols-2" : ""}`}>
          {wantsBaseline &&
            (turn.baseline ? (
              <AnswerCard result={turn.baseline} evidenceOpen={evidenceOpen} onToggleEvidence={toggleEvidence} />
            ) : (
              working && <PendingCard label="Baseline" detail={waitText} />
            ))}
          {wantsPruned &&
            (turn.pruned ? (
              <AnswerCard
                result={turn.pruned}
                evidenceOpen={evidenceOpen}
                onToggleEvidence={toggleEvidence}
                retry={{ running: !!turn.retrying, disabled: busy, error: turn.retryError, onRetry }}
              />
            ) : (
              working && (
                <PendingCard
                  label="IGP pruned"
                  detail={wantsBaseline && !turn.baseline ? "Runs after the baseline" : modelLoaded ? "Scoring each chunk, then answering…" : waitText}
                />
              )
            ))}
        </div>
      )}

      {turn.status === "error" && (
        <div className="rounded-2xl bg-white p-4 text-meta leading-relaxed text-red-700">
          <span className="font-semibold">That did not work.</span> {turn.error}
        </div>
      )}
    </>
  )
}
