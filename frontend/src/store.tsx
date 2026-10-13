// Shared state for both screens: the chats, the run options, and the server status.
// It lives above the router (see App.tsx), so a question started on the home screen
// keeps running while the page switches to the chat screen.

import { createContext, useCallback, useContext, useEffect, useRef, useState, type ReactNode } from "react"
import * as api from "./api"

export type Mode = "pruned" | "baseline" | "compare"

// One question and what came back for it. In "compare" mode both results are filled.
export type Turn = {
  id: string
  question: string
  files?: string[] // names of files uploaded with this question
  mode: Mode
  status: "indexing" | "running" | "done" | "error"
  note?: string // e.g. "Indexed 44 files into 44 chunks"
  error?: string
  baseline?: api.AskResult
  pruned?: api.AskResult
  retrying?: boolean // a manual "Retry with more evidence" is running on the pruned answer
  retryError?: string
}

export type Chat = { id: string; title: string; turns: Turn[] }

export type Settings = { mode: Mode; topK: number; keepK: number; regen: boolean }

// "offline" = the server did not answer; null = not asked yet.
export type ServerStatus = api.Status | "offline" | null

type Store = {
  chats: Chat[]
  activeId: string | null
  setActiveId: (id: string | null) => void
  settings: Settings
  setSettings: (patch: Partial<Settings>) => void
  status: ServerStatus
  busy: boolean
  submit: (question: string, files: File[], chatId: string | null) => string | null
  rerun: (chatId: string, turnId: string, question: string) => void
  retryMore: (chatId: string, turnId: string) => void
  deleteTurn: (chatId: string, turnId: string) => void
  deleteChat: (id: string) => void
  renameChat: (id: string, title: string) => void
  indexOnly: (files: File[]) => Promise<string>
}

const StoreContext = createContext<Store | null>(null)

const CHATS_KEY = "insights.chats.v1"
const SETTINGS_KEY = "insights.settings.v1"
const MAX_SAVED_CHATS = 30

const uid = () => Math.random().toString(36).slice(2, 10)

const titleFrom = (question: string, files: File[]) => {
  const text = question.trim() || (files.length ? `Indexed ${files.length} file${files.length > 1 ? "s" : ""}` : "New chat")
  return text.length > 42 ? text.slice(0, 42).trimEnd() + "…" : text
}

// The attempts made so far on a pruned answer. Before the manual retry is used, the list is
// read off the result: the first answer, plus the automatic retry if that ran.
export function attemptsOf(r: api.AskResult): api.Attempt[] {
  if (r.attempts?.length) return r.attempts
  if (!r.regen) return [{ kind: "first", chunks: r.kept_count, score: r.confidence.score, shown: true }]
  return [
    { kind: "first", chunks: r.kept_count, score: r.regen.initial_score, shown: !r.regen.accepted },
    { kind: "auto", chunks: r.kept_count + (r.regen.tried_count ?? r.kept_count), score: r.regen.retry_score, shown: r.regen.accepted },
  ]
}

function loadChats(): Chat[] {
  try {
    const saved = JSON.parse(localStorage.getItem(CHATS_KEY) || "[]") as Chat[]
    // A turn that was still running when the page was closed can never finish.
    return saved.map((chat) => ({
      ...chat,
      turns: chat.turns.map((turn) =>
        turn.status === "done" || turn.status === "error"
          ? { ...turn, retrying: false }
          : { ...turn, status: "error" as const, error: "Interrupted when the page was reloaded. Use Rewrite to ask again." },
      ),
    }))
  } catch {
    return []
  }
}

function loadSettings(): Settings {
  const fallback: Settings = { mode: "compare", topK: 10, keepK: 3, regen: false }
  try {
    return { ...fallback, ...(JSON.parse(localStorage.getItem(SETTINGS_KEY) || "{}") as Partial<Settings>) }
  } catch {
    return fallback
  }
}

export function StoreProvider({ children }: { children: ReactNode }) {
  const [chats, setChats] = useState<Chat[]>(loadChats)
  const [activeId, setActiveId] = useState<string | null>(null)
  const [settings, setSettingsState] = useState<Settings>(loadSettings)
  const [status, setStatus] = useState<ServerStatus>(null)
  const [busy, setBusy] = useState(false)
  // Mirrors `busy`, readable inside callbacks without waiting for a re-render.
  const busyRef = useRef(false)

  // Save chats and settings in the browser so a reload does not lose them.
  useEffect(() => {
    try {
      localStorage.setItem(CHATS_KEY, JSON.stringify(chats.slice(0, MAX_SAVED_CHATS)))
    } catch {
      // Storage full or blocked: the page still works, it just will not remember.
    }
  }, [chats])
  useEffect(() => {
    try {
      localStorage.setItem(SETTINGS_KEY, JSON.stringify(settings))
    } catch {
      // same as above
    }
  }, [settings])

  const refreshStatus = useCallback(async () => {
    try {
      setStatus(await api.getStatus())
    } catch {
      setStatus("offline")
    }
  }, [])

  // Ask the server how it is doing: often while the model is still loading, rarely after.
  const ready = status !== null && status !== "offline" && status.model_loaded
  useEffect(() => {
    void refreshStatus()
    const timer = setInterval(() => void refreshStatus(), ready ? 20000 : 3000)
    return () => clearInterval(timer)
  }, [ready, refreshStatus])

  const setSettings = (patch: Partial<Settings>) => setSettingsState((s) => ({ ...s, ...patch }))

  const patchTurn = (chatId: string, turnId: string, patch: Partial<Turn>) =>
    setChats((cs) =>
      cs.map((c) =>
        c.id === chatId ? { ...c, turns: c.turns.map((t) => (t.id === turnId ? { ...t, ...patch } : t)) } : c,
      ),
    )

  // Does the work for one turn: index the attached files (if any), then ask.
  const runTurn = async (chatId: string, turn: Turn, files: File[], opts: Settings) => {
    busyRef.current = true
    setBusy(true)
    try {
      if (files.length > 0) {
        const result = await api.indexFiles(files)
        const skipped = result.skipped.length ? `, ${result.skipped.length} skipped` : ""
        patchTurn(chatId, turn.id, {
          note: `Indexed ${result.indexed_files} file${result.indexed_files === 1 ? "" : "s"} into ${result.chunks} chunks${skipped}. This replaced the previous knowledge base.`,
        })
        void refreshStatus()
      }
      if (turn.question) {
        patchTurn(chatId, turn.id, { status: "running" })
        const common = { top_k: opts.topK, keep_k: opts.keepK }
        // One GPU, so the two runs of a comparison happen one after the other.
        if (opts.mode !== "pruned") {
          const baseline = await api.ask(turn.question, { ...common, use_pruning: false, use_regen: false })
          patchTurn(chatId, turn.id, { baseline })
        }
        if (opts.mode !== "baseline") {
          const pruned = await api.ask(turn.question, { ...common, use_pruning: true, use_regen: opts.regen })
          patchTurn(chatId, turn.id, { pruned })
        }
      }
      patchTurn(chatId, turn.id, { status: "done" })
    } catch (e) {
      patchTurn(chatId, turn.id, { status: "error", error: e instanceof Error ? e.message : String(e) })
    } finally {
      busyRef.current = false
      setBusy(false)
      void refreshStatus()
    }
  }

  const submit = (question: string, files: File[], chatId: string | null) => {
    const text = question.trim()
    if (busyRef.current || (!text && files.length === 0)) return null
    const turn: Turn = {
      id: uid(),
      question: text,
      files: files.length ? files.map((f) => f.name) : undefined,
      mode: settings.mode,
      status: files.length ? "indexing" : "running",
    }
    let id = chatId
    if (id && chats.some((c) => c.id === id)) {
      setChats((cs) => cs.map((c) => (c.id === id ? { ...c, turns: [...c.turns, turn] } : c)))
    } else {
      id = uid()
      const chat: Chat = { id, title: titleFrom(text, files), turns: [turn] }
      setChats((cs) => [chat, ...cs])
    }
    setActiveId(id)
    void runTurn(id, turn, files, settings)
    return id
  }

  // "Rewrite": ask the edited question again, with the options chosen now.
  const rerun = (chatId: string, turnId: string, question: string) => {
    const text = question.trim()
    if (busyRef.current || !text) return
    const turn: Turn = { id: turnId, question: text, mode: settings.mode, status: "running" }
    setChats((cs) =>
      cs.map((c) => (c.id === chatId ? { ...c, turns: c.turns.map((t) => (t.id === turnId ? turn : t)) } : c)),
    )
    void runTurn(chatId, turn, [], settings)
  }

  // "Retry with more evidence" on a pruned answer: answer again from the next chunks in
  // information-gain order, and show the new answer only if it scores higher. Each press
  // adds another batch, until every retrieved chunk has been tried.
  const retryMore = async (chatId: string, turnId: string) => {
    const turn = chats.find((c) => c.id === chatId)?.turns.find((t) => t.id === turnId)
    const shown = turn?.pruned
    if (busyRef.current || !turn || !shown) return
    const attempts = attemptsOf(shown)
    busyRef.current = true
    setBusy(true)
    patchTurn(chatId, turnId, { retrying: true, retryError: undefined })
    try {
      // top_k and keep_k are taken from the answer itself, not from the options panel, so
      // the ranking is the one this answer was pruned with even if the options changed since.
      const { retry, ...result } = await api.retryMore(turn.question, {
        top_k: shown.retrieved_count,
        keep_k: shown.kept_count,
        tried_chunks: attempts[attempts.length - 1].chunks,
        shown_score: shown.confidence.score,
      })
      const history: api.Attempt[] = [
        ...attempts.map((a) => (retry.accepted ? { ...a, shown: false } : a)),
        { kind: "manual", chunks: retry.chunks, score: result.confidence.score, shown: retry.accepted },
      ]
      patchTurn(chatId, turnId, {
        pruned: { ...(retry.accepted ? result : shown), attempts: history },
        retrying: false,
      })
    } catch (e) {
      patchTurn(chatId, turnId, { retrying: false, retryError: e instanceof Error ? e.message : String(e) })
    } finally {
      busyRef.current = false
      setBusy(false)
      void refreshStatus()
    }
  }

  const deleteTurn = (chatId: string, turnId: string) =>
    setChats((cs) => cs.map((c) => (c.id === chatId ? { ...c, turns: c.turns.filter((t) => t.id !== turnId) } : c)))

  const deleteChat = (id: string) => {
    const remaining = chats.filter((c) => c.id !== id)
    setChats(remaining)
    if (id === activeId) setActiveId(remaining.length ? remaining[0].id : null)
  }

  const renameChat = (id: string, title: string) =>
    setChats((cs) => cs.map((c) => (c.id === id ? { ...c, title: title.trim() || "Untitled" } : c)))

  // Used by the sidebar's "Replace documents" button: index without asking anything.
  const indexOnly = async (files: File[]) => {
    if (busyRef.current) throw new Error("Wait for the current question to finish.")
    busyRef.current = true
    setBusy(true)
    try {
      const result = await api.indexFiles(files)
      return `Indexed ${result.indexed_files} file${result.indexed_files === 1 ? "" : "s"} into ${result.chunks} chunks.`
    } finally {
      busyRef.current = false
      setBusy(false)
      void refreshStatus()
    }
  }

  return (
    <StoreContext.Provider
      value={{
        chats,
        activeId,
        setActiveId,
        settings,
        setSettings,
        status,
        busy,
        submit,
        rerun,
        retryMore,
        deleteTurn,
        deleteChat,
        renameChat,
        indexOnly,
      }}
    >
      {children}
    </StoreContext.Provider>
  )
}

export function useStore(): Store {
  const store = useContext(StoreContext)
  if (!store) throw new Error("useStore must be used inside <StoreProvider>")
  return store
}
