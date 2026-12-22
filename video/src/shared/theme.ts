export const C = {
  bg: '#05060a',
  cyan: '#00f0ff',
  violet: '#7c3aed',
  violetLight: '#b79bff',
  white: '#ffffff',
  text: '#e6e9f0',
  dim: '#8b93a7',
  green: '#4ade80',
  amber: '#fbbf77',
  blue: '#79c0ff',
  macBg: '#10131b',
  winBg: '#0f1220',
  bar: '#1b1f2b',
  line: '#262c3a',
} as const;

// Family names exactly as @remotion/google-fonts registers them (see src/fonts.ts).
export const MONO_STACK = `"JetBrains Mono", ui-monospace, "SF Mono", Menlo, Consolas, monospace`;
export const DISPLAY_STACK = `"Space Grotesk", Inter, system-ui, sans-serif`;
export const UI_STACK = `Inter, system-ui, -apple-system, "Segoe UI", sans-serif`;
