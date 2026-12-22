// Draws a terminal window (1280x800) for a given frame. Pure function of the frame number.
import {MAC, WIN, type Step} from '../shared/timeline.js';
import {C, MONO_STACK, UI_STACK} from '../shared/theme';

export type Platform = 'mac' | 'windows';

export const W = 1280;
export const H = 800;
const PAD = 40;
const FONT_PX = 27;
const LINE = 39;
const BAR = 64;

type Span = {text: string; color: string; bold?: boolean};
type Row = {spans: Span[]; check?: boolean; progress?: number};

const toneColor = {dim: C.dim, green: C.green, text: C.text} as const;

/** Splits a command into coloured spans: program, flags, URLs, strings. */
function highlight(cmd: string): Span[] {
  const parts = cmd.split(/(\s+)/);
  let expectProgram = true;
  return parts.map((part) => {
    if (/^\s*$/.test(part)) return {text: part, color: C.text};
    let color: string = C.text;
    if (expectProgram) color = C.cyan;
    else if (part.startsWith('https://')) color = C.blue;
    else if (part.startsWith('-')) color = C.amber;
    else if (part.startsWith('"')) color = C.violetLight;
    expectProgram = part === '&&';
    if (part === '&&') color = C.dim;
    return {text: part, color};
  });
}

/** Wraps coloured spans to a fixed number of monospace columns. */
function wrap(spans: Span[], cols: number): Span[][] {
  const lines: Span[][] = [[]];
  let col = 0;
  for (const span of spans) {
    let text = span.text;
    if (col + text.length > cols && col > 0 && text.trim()) {
      lines.push([]);
      col = 0;
    }
    while (col + text.length > cols) {
      lines[lines.length - 1].push({...span, text: text.slice(0, cols - col)});
      text = text.slice(cols - col);
      lines.push([]);
      col = 0;
    }
    lines[lines.length - 1].push({...span, text});
    col += text.length;
  }
  return lines;
}

function typedCount(step: Step, frame: number) {
  let n = 0;
  while (n < step.keys.length && step.keys[n] <= frame) n++;
  return n;
}

function buildRows(steps: Step[], frame: number, cols: number) {
  const rows: Row[] = [];
  let cursor: {row: number; col: number} | null = null;
  const first = steps[0];
  for (const step of steps) {
    const active = frame >= step.start;
    // Before typing starts, show the first prompt with an idle cursor.
    if (!active && !(step === first)) break;
    const typed = step.cmd.slice(0, typedCount(step, frame));
    const promptColor = step.prompt.startsWith('PS') || step.prompt.startsWith('(') ? C.violetLight : C.green;
    const wrapped = wrap([{text: step.prompt, color: promptColor, bold: true}, ...highlight(typed)], cols);
    wrapped.forEach((spans, i) => rows.push({spans, check: i === wrapped.length - 1 && frame >= step.done}));
    if (frame < step.enter) {
      const last = wrapped[wrapped.length - 1];
      cursor = {row: rows.length - 1, col: last.reduce((n, s) => n + s.text.length, 0)};
      break;
    }
    if (step.progress && frame < step.done) {
      rows.push({spans: [], progress: (frame - step.enter) / (step.done - step.enter)});
    }
    if (frame >= step.done) {
      for (const o of step.out) {
        for (const spans of wrap([{text: o.text, color: toneColor[o.tone]}], cols)) rows.push({spans});
      }
    }
  }
  return {rows, cursor};
}

function chrome(ctx: CanvasRenderingContext2D, platform: Platform) {
  ctx.fillStyle = platform === 'mac' ? C.macBg : C.winBg;
  ctx.fillRect(0, 0, W, H);
  ctx.fillStyle = C.bar;
  ctx.fillRect(0, 0, W, BAR);
  ctx.font = `400 22px ${UI_STACK}`;
  ctx.textBaseline = 'middle';
  if (platform === 'mac') {
    ['#ff5f57', '#febc2e', '#28c840'].forEach((color, i) => {
      ctx.fillStyle = color;
      ctx.beginPath();
      ctx.arc(34 + i * 30, BAR / 2, 9, 0, Math.PI * 2);
      ctx.fill();
    });
    ctx.fillStyle = C.dim;
    ctx.textAlign = 'center';
    ctx.fillText('Terminal — zsh', W / 2, BAR / 2);
    ctx.textAlign = 'left';
  } else {
    ctx.fillStyle = C.winBg;
    ctx.fillRect(14, 12, 300, BAR - 12);
    ctx.fillStyle = C.blue;
    ctx.fillText('>_', 32, BAR / 2 + 6);
    ctx.fillStyle = C.text;
    ctx.fillText('Windows PowerShell', 70, BAR / 2 + 6);
    ctx.strokeStyle = C.dim;
    ctx.lineWidth = 2;
    const y = BAR / 2;
    ctx.beginPath();
    ctx.moveTo(W - 160, y);
    ctx.lineTo(W - 144, y);
    ctx.rect(W - 102, y - 8, 16, 16);
    ctx.moveTo(W - 46, y - 8);
    ctx.lineTo(W - 30, y + 8);
    ctx.moveTo(W - 30, y - 8);
    ctx.lineTo(W - 46, y + 8);
    ctx.stroke();
  }
}

export function drawTerminal(ctx: CanvasRenderingContext2D, platform: Platform, frame: number) {
  chrome(ctx, platform);
  ctx.textBaseline = 'middle';
  ctx.textAlign = 'left';
  ctx.font = `400 ${FONT_PX}px ${MONO_STACK}`;
  const cw = ctx.measureText('M').width;
  const cols = Math.floor((W - PAD * 2 - 40) / cw);
  const {rows, cursor} = buildRows(platform === 'mac' ? MAC : WIN, frame, cols);
  const visible = Math.floor((H - BAR - PAD) / LINE);
  const skip = Math.max(0, rows.length - visible);
  const top = BAR + PAD;

  rows.slice(skip).forEach((row, i) => {
    const y = top + i * LINE;
    let x = PAD;
    for (const span of row.spans) {
      ctx.font = `${span.bold ? 700 : 400} ${FONT_PX}px ${MONO_STACK}`;
      ctx.fillStyle = span.color;
      ctx.fillText(span.text, x, y);
      x += span.text.length * cw;
    }
    if (row.progress !== undefined) {
      // An activity bar, deliberately without made-up package names or percentages.
      const width = 560;
      ctx.fillStyle = '#242a3a';
      ctx.fillRect(PAD, y - 7, width, 14);
      ctx.fillStyle = C.violet;
      ctx.fillRect(PAD, y - 7, width * Math.min(1, row.progress), 14);
    }
    if (row.check) {
      ctx.font = `700 ${FONT_PX + 2}px ${MONO_STACK}`;
      ctx.fillStyle = C.green;
      ctx.fillText('✓', W - PAD - cw, y);
    }
  });

  if (cursor && cursor.row >= skip && Math.floor(frame / 28) % 2 === 0) {
    ctx.fillStyle = C.text;
    ctx.fillRect(PAD + cursor.col * cw + 1, top + (cursor.row - skip) * LINE - 16, cw - 2, 32);
  }
}
