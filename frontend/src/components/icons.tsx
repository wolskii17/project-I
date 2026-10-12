// The small line icons used across the app, kept in one place so each screen
// does not repeat the same SVG paths.

type IconProps = { size?: number; className?: string }

const base = (size: number, viewBox: string, className?: string) => ({
  width: size,
  height: size,
  viewBox,
  fill: "none" as const,
  className,
  "aria-hidden": true,
})

export function MenuIcon({ size = 18, className }: IconProps) {
  return (
    <svg {...base(size, "0 0 18 18", className)}>
      <path d="M3 4.5h12M3 9h12M3 13.5h12" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" />
    </svg>
  )
}

export function PlusIcon({ size = 18, className }: IconProps) {
  return (
    <svg {...base(size, "0 0 18 18", className)}>
      <path d="M9 3.5v11M3.5 9h11" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" />
    </svg>
  )
}

export function DotsIcon({ size = 16, className }: IconProps) {
  return (
    <svg width={size} height={size} viewBox="0 0 16 16" fill="currentColor" className={className} aria-hidden>
      <circle cx="8" cy="3" r="1.3" />
      <circle cx="8" cy="8" r="1.3" />
      <circle cx="8" cy="13" r="1.3" />
    </svg>
  )
}

export function PencilIcon({ size = 13, className }: IconProps) {
  return (
    <svg {...base(size, "0 0 14 14", className)}>
      <path d="M9.5 2.5l2 2L5 11l-2.5.5L3 9l6.5-6.5z" stroke="currentColor" strokeWidth="1.2" strokeLinejoin="round" />
    </svg>
  )
}

export function TrashIcon({ size = 13, className }: IconProps) {
  return (
    <svg {...base(size, "0 0 14 14", className)}>
      <path
        d="M2.5 4h9M5.5 4V2.5h3V4M4 4l.5 7.5h5L10 4"
        stroke="currentColor"
        strokeWidth="1.2"
        strokeLinecap="round"
        strokeLinejoin="round"
      />
    </svg>
  )
}

export function CopyIcon({ size = 13, className }: IconProps) {
  return (
    <svg {...base(size, "0 0 14 14", className)}>
      <rect x="4.5" y="4.5" width="7.5" height="7.5" rx="1.5" stroke="currentColor" strokeWidth="1.3" />
      <path d="M9.5 4.5v-1A1.5 1.5 0 0 0 8 2H3.5A1.5 1.5 0 0 0 2 3.5V8a1.5 1.5 0 0 0 1.5 1.5h1" stroke="currentColor" strokeWidth="1.3" />
    </svg>
  )
}

export function FileIcon({ size = 15, className }: IconProps) {
  return (
    <svg {...base(size, "0 0 16 16", className)}>
      <path
        d="M4 2.5C4 1.94772 4.44772 1.5 5 1.5H9.58579C9.851 1.5 10.1054 1.60536 10.2929 1.79289L13.2071 4.70711C13.3946 4.89464 13.5 5.149 13.5 5.41421V13.5C13.5 14.0523 13.0523 14.5 12.5 14.5H5C4.44772 14.5 4 14.0523 4 13.5V2.5Z"
        stroke="currentColor"
        strokeWidth="1.3"
        strokeLinecap="round"
        strokeLinejoin="round"
      />
      <path d="M9.5 1.5V4.5C9.5 5.05228 9.94772 5.5 10.5 5.5H13.5" stroke="currentColor" strokeWidth="1.3" strokeLinecap="round" strokeLinejoin="round" />
    </svg>
  )
}

export function CloseIcon({ size = 10, className }: IconProps) {
  return (
    <svg {...base(size, "0 0 12 12", className)}>
      <path d="M2.5 2.5L9.5 9.5M9.5 2.5L2.5 9.5" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" />
    </svg>
  )
}

export function ArrowUpIcon({ size = 16, className }: IconProps) {
  return (
    <svg {...base(size, "0 0 16 16", className)}>
      <path d="M8 13V3M8 3L4 7M8 3l4 4" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" strokeLinejoin="round" />
    </svg>
  )
}

export function ChevronIcon({ size = 12, className }: IconProps) {
  return (
    <svg {...base(size, "0 0 12 12", className)}>
      <path d="M4.5 2.5L8 6l-3.5 3.5" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round" />
    </svg>
  )
}

export function SlidersIcon({ size = 15, className }: IconProps) {
  return (
    <svg {...base(size, "0 0 16 16", className)}>
      <path d="M2.5 5h6M12 5h1.5M2.5 11H4M7.5 11h6" stroke="currentColor" strokeWidth="1.4" strokeLinecap="round" />
      <circle cx="10.2" cy="5" r="1.7" stroke="currentColor" strokeWidth="1.4" />
      <circle cx="5.8" cy="11" r="1.7" stroke="currentColor" strokeWidth="1.4" />
    </svg>
  )
}
