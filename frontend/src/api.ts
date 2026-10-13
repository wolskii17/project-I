// Calls to the pipeline server (backend/api.py). The paths are relative, so they work
// both through the Vite dev proxy and when api.py serves the built page itself.

export type Evidence = {
  rank: number // position in the retrieval result, 1 = most similar to the question
  text: string
  score: number // information gain when pruning is on, cosine similarity when it is off
  kept: boolean // true if pruning kept this chunk for the first answer
  added?: boolean // true if an accepted retry added this chunk (absent in older saved chats)
}

export type Confidence = {
  score: number
  threshold: number
  is_low: boolean
  entropy: number
  entropy_part: number
  consistency: number
  entropy_weight: number
}

export type Regen = {
  accepted: boolean
  tried_count?: number // how many chunks the retry added to the context
  initial_answer: string
  initial_score: number
  retry_answer: string
  retry_score: number
}

// One attempt at answering a pruned run: the first answer, the automatic retry, or one
// press of "Retry with more evidence". The page builds this list; the server does not.
export type Attempt = {
  kind: "first" | "auto" | "manual"
  chunks: number // chunks in the context for this attempt
  score: number
  shown: boolean // true for the attempt whose answer is on screen
}

export type AskResult = {
  question: string
  answer: string
  second_sample: string
  use_pruning: boolean
  score_kind: "information_gain" | "similarity"
  confidence: Confidence
  evidence: Evidence[]
  retrieved_count: number
  kept_count: number // chunks pruning kept
  added_count?: number // chunks an accepted retry added on top of those
  context_words: number // words in the chunks the shown answer was written from
  regen: Regen | null
  seconds: number
  attempts?: Attempt[] // present once the manual retry has been used on this answer
}

// What /api/retry sends back: an answer from more chunks, and whether it beat the shown one.
export type RetryResult = AskResult & { retry: { chunks: number; accepted: boolean } }

export type RetryOptions = {
  top_k: number
  keep_k: number
  tried_chunks: number // chunks the latest attempt used
  shown_score: number // score of the answer on screen, which the new one has to beat
}

export type Status = {
  indexed: boolean
  chunks: number
  model_loaded: boolean
  model_error: string | null
  model_name: string
  defaults: { top_k: number; keep_k: number; confidence_threshold: number }
  supported_extensions: string[]
}

export type IndexResult = {
  indexed_files: number
  chunks: number
  skipped: { name: string; reason: string }[]
}

export type AskOptions = {
  use_pruning: boolean
  top_k: number
  keep_k: number
  use_regen: boolean
}

const OFFLINE = "Cannot reach the pipeline server. Start it with: python api.py (in backend/, inside WSL)."

// Sends a request and returns the JSON body, or throws an Error with a readable message.
async function request<T>(path: string, init?: RequestInit): Promise<T> {
  let response: Response
  try {
    response = await fetch(path, init)
  } catch {
    throw new Error(OFFLINE)
  }
  let body: unknown = null
  try {
    body = await response.json()
  } catch {
    // The Vite proxy answers with a non-JSON 500 page when the server is not running.
    throw new Error(response.ok ? "The server sent an unreadable reply." : OFFLINE)
  }
  if (!response.ok) {
    const message = (body as { error?: string } | null)?.error
    throw new Error(message || `Request failed (${response.status}).`)
  }
  return body as T
}

export function getStatus(): Promise<Status> {
  return request<Status>("/api/status")
}

export function ask(question: string, options: AskOptions): Promise<AskResult> {
  return request<AskResult>("/api/ask", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ question, ...options }),
  })
}

// Answers the same question again from keep_k more chunks, in information-gain order.
export function retryMore(question: string, options: RetryOptions): Promise<RetryResult> {
  return request<RetryResult>("/api/retry", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ question, ...options }),
  })
}

// Replaces the knowledge base with these files (one document per file).
export function indexFiles(files: File[]): Promise<IndexResult> {
  const form = new FormData()
  for (const file of files) form.append("files", file)
  return request<IndexResult>("/api/index", { method: "POST", body: form })
}
