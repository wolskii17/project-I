import { CloseIcon, FileIcon } from "./icons"

// A row of small file-name pills. Pass onRemove to show a remove button on each.
// More than `max` names are folded into a "+N more" pill, so 44 files stay on a line or two.
// Pass onClear to add a "Clear all" pill when there is more than one file.
export default function FileChips({
  names,
  onRemove,
  onClear,
  max = 6,
}: {
  names: string[]
  onRemove?: (index: number) => void
  onClear?: () => void
  max?: number
}) {
  if (names.length === 0) return null
  const shown = names.slice(0, max)
  const hidden = names.length - shown.length
  const pill =
    "flex items-center gap-1.5 rounded-full border border-neutral-200 bg-neutral-100 px-2.5 py-0.5 text-[11px] font-medium text-neutral-700"
  return (
    <div className="flex flex-wrap gap-1.5">
      {shown.map((name, idx) => (
        <div key={`${name}-${idx}`} className={pill}>
          <FileIcon size={12} className="shrink-0 text-neutral-500" />
          <span className="max-w-[140px] truncate">{name}</span>
          {onRemove && (
            <button
              type="button"
              onClick={() => onRemove(idx)}
              className="rounded-full p-0.5 text-neutral-500 hover:bg-neutral-200 hover:text-neutral-800"
              aria-label={`Remove ${name}`}
            >
              <CloseIcon />
            </button>
          )}
        </div>
      ))}
      {hidden > 0 && <div className={pill}>+{hidden} more</div>}
      {onClear && names.length > 1 && (
        <button type="button" onClick={onClear} className={`${pill} hover:bg-neutral-200`}>
          Clear all
        </button>
      )}
    </div>
  )
}
