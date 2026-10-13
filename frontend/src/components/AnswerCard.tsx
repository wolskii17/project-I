import { useState } from "react"
import type { AskResult, Evidence } from "../api"
import { attemptsOf } from "../store"
import { ChevronIcon, CopyIcon } from "./icons"

const LONG_ANSWER = 700 // characters shown before "Show more"; most answers are shorter than this

// The manual retry, passed in for pruned answers only.
export type RetryControl = { running: boolean; disabled: boolean; error?: string; onRetry: () => void }

// Take three rows of the parent grid and reuse its row heights (CSS subgrid).
const CARD_ROWS = "row-span-3 grid min-w-0 grid-rows-subgrid gap-y-0"

// One run of the pipeline: the answer on top, then confidence, then the evidence.
// The card is three rows of its parent's grid (answer / confidence / evidence), so when two
// cards sit side by side their rows line up even if one answer is longer than the other.
// `evidenceOpen` comes from the parent for the same reason: both lists open together.
export default function AnswerCard({
  result,
  evidenceOpen,
  onToggleEvidence,
  retry,
}: {
  result: AskResult
  evidenceOpen: boolean
  onToggleEvidence: () => void
  retry?: RetryControl
}) {
  const [showAll, setShowAll] = useState(false)
  const [copied, setCopied] = useState(false)

  const answer = result.answer.trim()
  const isLong = answer.length > LONG_ANSWER
  const visible = isLong && !showAll ? answer.slice(0, LONG_ANSWER).trimEnd() + "…" : answer

  const copy = () => {
    void navigator.clipboard?.writeText(answer)
    setCopied(true)
    setTimeout(() => setCopied(false), 1500)
  }

  return (
    <div className={`${CARD_ROWS} overflow-hidden rounded-2xl bg-white shadow-[0_10px_30px_-18px_rgba(20,26,80,0.6)]`}>
      {/* Answer */}
      <div className="flex flex-col bg-ai-soft p-4 text-black/85 2xl:p-5">
        <div className="flex items-center justify-between gap-2 text-label font-semibold uppercase tracking-wide text-accent">
          <span>{result.use_pruning ? "IGP pruned" : "Baseline"}</span>
          <span className="font-medium normal-case tracking-normal text-black/50">
            {result.kept_count + (result.added_count ?? 0)} of {result.retrieved_count} chunks · {result.context_words} words · {result.seconds}s
          </span>
        </div>
        <p className="mt-2 whitespace-pre-wrap text-body leading-relaxed">{visible}</p>
        <div className="mt-auto flex items-center justify-between pt-2">
          {isLong ? (
            <button onClick={() => setShowAll((s) => !s)} className="text-small font-medium text-accent underline-offset-2 hover:underline">
              {showAll ? "Show less" : "Show more"}
            </button>
          ) : (
            <span />
          )}
          <button onClick={copy} className="flex items-center gap-1.5 rounded-md px-2 py-1 text-small text-black/55 hover:bg-black/5 hover:text-black">
            <CopyIcon />
            {copied ? "Copied" : "Copy"}
          </button>
        </div>
      </div>

      <div>
        <ConfidenceRow result={result} />
        {result.attempts ? <AttemptsNote result={result} /> : result.regen && <RegenNote result={result} />}
        {retry && result.use_pruning && <RetryMore result={result} retry={retry} />}
      </div>
      <EvidenceList result={result} open={evidenceOpen} onToggle={onToggleEvidence} />
    </div>
  )
}

// The combined score against its threshold, and the two readings it is built from.
function ConfidenceRow({ result }: { result: AskResult }) {
  const c = result.confidence
  const tone = c.is_low ? "text-amber-700" : "text-emerald-700"
  const fill = c.is_low ? "bg-amber-500" : "bg-emerald-500"
  const pct = (v: number) => `${Math.max(0, Math.min(1, v)) * 100}%`

  return (
    <div className="px-4 py-3 2xl:px-5">
      <div className="flex items-center gap-3">
        <span className={`flex items-center gap-1.5 text-meta font-semibold ${tone}`}>
          <span className={`size-2 rounded-full ${fill}`} />
          {c.is_low ? "Not confident" : "Confident"}
        </span>
        {/* Bar: filled to the score, with a tick at the threshold */}
        <div className="relative h-2 min-w-0 flex-1 rounded-full bg-neutral-200" title={`Flagged when the score is below ${c.threshold}`}>
          <div className={`h-full rounded-full ${fill}`} style={{ width: pct(c.score) }} />
          <div className="absolute -top-1 h-4 w-0.5 rounded bg-neutral-500" style={{ left: pct(c.threshold) }} />
        </div>
        <span className="shrink-0 text-meta tabular-nums text-black">
          <span className="font-semibold">{c.score.toFixed(2)}</span>
          <span className="text-black/45"> / {c.threshold.toFixed(2)}</span>
        </span>
      </div>
      <div className="mt-1.5 flex gap-4 text-small tabular-nums text-black/55">
        <span title="How undecided the model is as it starts to answer. Lower is more decisive.">
          Entropy <span className="font-medium text-black/80">{c.entropy.toFixed(2)}</span>
        </span>
        <span title="How similar two separately sampled answers are. 1 means they agree.">
          Consistency <span className="font-medium text-black/80">{c.consistency.toFixed(2)}</span>
        </span>
      </div>
    </div>
  )
}

// Shown only when the confidence-gated retry ran.
function RegenNote({ result }: { result: AskResult }) {
  const r = result.regen!
  return (
    <div className="mx-4 mb-3 rounded-lg 2xl:mx-5 bg-neutral-100 px-3 py-2 text-small leading-snug text-black/70">
      <span className="font-medium text-black/85">Retry {r.accepted ? "accepted" : "not accepted"}.</span> The first answer, from{" "}
      {result.kept_count} chunks, scored {r.initial_score.toFixed(2)}. The retry added the next {r.tried_count ?? "few"} chunks and scored{" "}
      {r.retry_score.toFixed(2)}. {r.accepted ? "The retry is shown above." : "The first answer is shown above."}
    </div>
  )
}

// Shown instead of the note above once "Retry with more evidence" has been used: every
// attempt so far, with the one whose answer is on screen marked.
function AttemptsNote({ result }: { result: AskResult }) {
  const names = { first: "First answer", auto: "Automatic retry", manual: "Retry" }
  return (
    <div className="mx-4 mb-3 rounded-lg 2xl:mx-5 bg-neutral-100 px-3 py-2 text-small leading-snug text-black/70">
      <div className="font-medium text-black/85">Attempts. A retry is kept only if it scores higher than the answer shown.</div>
      <ul className="mt-1 tabular-nums">
        {result.attempts!.map((a, i) => (
          <li key={i} className={a.shown ? "font-medium text-black/85" : ""}>
            {names[a.kind]} · {a.chunks} chunks · {a.score.toFixed(2)}
            {a.shown && " · shown above"}
          </li>
        ))}
      </ul>
    </div>
  )
}

// The button that answers again from the next chunks in information-gain order.
function RetryMore({ result, retry }: { result: AskResult; retry: RetryControl }) {
  const attempts = attemptsOf(result)
  const tried = attempts[attempts.length - 1].chunks
  const next = Math.min(tried + result.kept_count, result.retrieved_count)

  return (
    <div className="mx-4 mb-3 flex flex-wrap items-center gap-x-3 gap-y-1 text-small 2xl:mx-5">
      {retry.running ? (
        <span className="flex items-center gap-2 text-black/70">
          <span className="size-2 animate-pulse rounded-full bg-accent" />
          Answering again from {next} chunks…
        </span>
      ) : tried < result.retrieved_count ? (
        <>
          <button
            onClick={retry.onRetry}
            disabled={retry.disabled}
            className="rounded-md px-2.5 py-1 font-medium text-accent ring-1 ring-inset ring-accent/40 hover:bg-accent/5 disabled:cursor-not-allowed disabled:opacity-40"
          >
            Retry with more evidence
          </button>
          <span className="text-black/50">
            Adds the next {next - tried} by information gain: {tried} to {next} of {result.retrieved_count} chunks
          </span>
        </>
      ) : (
        result.attempts && <span className="text-black/50">All {result.retrieved_count} retrieved chunks have been tried.</span>
      )}
      {retry.error && <span className="w-full text-red-700">{retry.error}</span>}
    </div>
  )
}

// The retrieved chunks. With pruning on they are sorted by information gain, so the kept
// ones come first and "retrieval #" shows how far pruning moved each one.
function EvidenceList({ result, open, onToggle }: { result: AskResult; open: boolean; onToggle: () => void }) {
  const pruning = result.use_pruning
  const rows: Evidence[] = pruning ? [...result.evidence].sort((a, b) => b.score - a.score) : result.evidence
  const addedCount = result.added_count ?? 0
  const prunedCount = result.retrieved_count - result.kept_count - addedCount
  const summary = addedCount
    ? `${result.kept_count} kept, ${addedCount} added by the retry, ${prunedCount} pruned`
    : `${result.kept_count} kept, ${prunedCount} pruned`

  return (
    <div className="border-t border-black/8">
      <button
        onClick={onToggle}
        aria-expanded={open}
        className="flex w-full items-center gap-2 px-4 py-2.5 text-left 2xl:px-5 text-small font-medium text-black/70 hover:bg-black/[0.03]"
      >
        <ChevronIcon className={`transition-transform ${open ? "rotate-90" : ""}`} />
        Evidence
        <span className="font-normal text-black/45">
          {pruning ? summary : `all ${result.retrieved_count} retrieved chunks sent`}
        </span>
      </button>
      {open && (
        <ul className="px-4 pb-3 2xl:px-5">
          {rows.map((e) => (
            <EvidenceRow key={e.rank} evidence={e} pruning={pruning} />
          ))}
        </ul>
      )}
    </div>
  )
}

function EvidenceRow({ evidence, pruning }: { evidence: Evidence; pruning: boolean }) {
  const [open, setOpen] = useState(false)
  const added = pruning && !evidence.kept && !!evidence.added
  const dropped = pruning && !evidence.kept && !added
  // Kept: solid tint. Added by the retry: outlined, so the two groups can be told apart.
  const pill = dropped ? "bg-neutral-100 text-neutral-500" : added ? "bg-white text-accent ring-1 ring-inset ring-accent/40" : "bg-accent/10 text-accent"
  const score = `${pruning && evidence.score > 0 ? "+" : ""}${evidence.score.toFixed(3)}`

  return (
    <li className="border-t border-black/6 first:border-t-0">
      <button onClick={() => setOpen((o) => !o)} aria-expanded={open} className="flex w-full items-start gap-2.5 py-2 text-left">
        <span
          className={`mt-0.5 w-[5.6em] shrink-0 rounded px-1.5 py-0.5 text-center text-label font-semibold uppercase tracking-wide ${
            pill
          }`}
        >
          {pruning ? (evidence.kept ? "Kept" : added ? "Added" : "Pruned") : "Sent"}
        </span>
        <span className={`min-w-0 flex-1 text-small leading-snug ${dropped ? "text-black/45" : "text-black/80"} ${open ? "" : "line-clamp-2"}`}>
          {evidence.text}
        </span>
        <span className="shrink-0 text-right text-label leading-tight tabular-nums text-black/50">
          <span className="block font-medium text-black/75" title={pruning ? "Information gain: how much this chunk reduced the model's uncertainty" : "Cosine similarity to the question"}>
            {score}
          </span>
          <span className="block">{pruning ? `retrieval #${evidence.rank}` : `#${evidence.rank}`}</span>
        </span>
      </button>
    </li>
  )
}

// Placeholder shown while a run is in progress.
export function PendingCard({ label, detail }: { label: string; detail: string }) {
  return (
    <div className="row-span-3 min-w-0 rounded-2xl bg-white/15 p-4 text-white 2xl:p-5">
      <div className="text-label font-semibold uppercase tracking-wide text-white/75">{label}</div>
      <div className="mt-3 flex items-center gap-2 text-meta text-white/90">
        <span className="size-2 animate-pulse rounded-full bg-white" />
        {detail}
      </div>
    </div>
  )
}
