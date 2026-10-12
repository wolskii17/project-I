import { useState } from "react"
import { useStore, type Mode } from "../store"
import { SlidersIcon } from "./icons"

const MODES: { value: Mode; label: string; hint: string }[] = [
  { value: "compare", label: "Compare", hint: "Run the question twice, without and with pruning, and show both" },
  { value: "pruned", label: "IGP pruned", hint: "Keep only the chunks that most reduce the model's uncertainty" },
  { value: "baseline", label: "Baseline", hint: "Send every retrieved chunk to the model, no pruning" },
]

// The row above the question box: which condition to run, and the two k values.
export default function RunOptions() {
  const { settings, setSettings, status } = useStore()
  const [open, setOpen] = useState(false)

  const indexedChunks = status && status !== "offline" && status.chunks > 0 ? status.chunks : 50
  const clamp = (value: number, min: number, max: number) => Math.max(min, Math.min(max, Math.round(value) || min))

  return (
    <div className="flex items-center justify-between gap-3">
      {/* Segmented control */}
      <div className="flex rounded-full bg-white/15 p-1" role="radiogroup" aria-label="Run mode">
        {MODES.map((m) => (
          <button
            key={m.value}
            type="button"
            role="radio"
            aria-checked={settings.mode === m.value}
            title={m.hint}
            onClick={() => setSettings({ mode: m.value })}
            className={`rounded-full px-3.5 py-1 text-small font-medium transition-colors ${
              settings.mode === m.value ? "bg-white text-black shadow-sm" : "text-white/80 hover:text-white"
            }`}
          >
            {m.label}
          </button>
        ))}
      </div>

      <div className="relative">
        <button
          type="button"
          onClick={() => setOpen((o) => !o)}
          aria-expanded={open}
          className="flex items-center gap-1.5 rounded-full bg-white/15 px-3 py-1.5 text-small font-medium text-white/90 transition-colors hover:bg-white/25"
        >
          <SlidersIcon />
          Retrieve {settings.topK}, keep {settings.keepK}
        </button>

        {open && (
          <>
            {/* Invisible layer: a click anywhere else closes the panel */}
            <button type="button" aria-label="Close options" className="fixed inset-0 z-10 cursor-default" onClick={() => setOpen(false)} />
            <div className="absolute bottom-full right-0 mb-2 z-20 w-[clamp(290px,19vw,360px)] rounded-2xl bg-white p-4 text-meta text-black shadow-[0_16px_40px_-12px_rgba(20,26,80,0.5)]">
              <label className="flex items-center justify-between gap-3">
                <span>
                  <span className="font-medium">Chunks retrieved</span>
                  <span className="block text-label text-black/50">Top matches by similarity (top-k)</span>
                </span>
                <input
                  type="number"
                  min={1}
                  max={indexedChunks}
                  value={settings.topK}
                  onChange={(e) => {
                    const topK = clamp(Number(e.target.value), 1, indexedChunks)
                    setSettings({ topK, keepK: Math.min(settings.keepK, topK) })
                  }}
                  className="w-16 rounded-lg border border-neutral-300 px-2 py-1 text-right focus:border-accent focus:outline-none"
                />
              </label>

              <label className="mt-3 flex items-center justify-between gap-3">
                <span>
                  <span className="font-medium">Chunks kept</span>
                  <span className="block text-label text-black/50">Sent to the model after pruning</span>
                </span>
                <input
                  type="number"
                  min={1}
                  max={settings.topK}
                  value={settings.keepK}
                  onChange={(e) => setSettings({ keepK: clamp(Number(e.target.value), 1, settings.topK) })}
                  className="w-16 rounded-lg border border-neutral-300 px-2 py-1 text-right focus:border-accent focus:outline-none"
                />
              </label>

              <label className="mt-3 flex items-start gap-2.5 border-t border-black/8 pt-3">
                <input
                  type="checkbox"
                  checked={settings.regen}
                  onChange={(e) => setSettings({ regen: e.target.checked })}
                  className="mt-0.5 size-4 accent-[var(--color-accent)]"
                />
                <span>
                  <span className="font-medium">Retry when not confident</span>
                  <span className="block text-label leading-snug text-black/50">
                    Pruned runs only. Adds the next-ranked chunks and answers once more.
                  </span>
                </span>
              </label>
            </div>
          </>
        )}
      </div>
    </div>
  )
}
