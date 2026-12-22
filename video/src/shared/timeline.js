// The single source of truth for timing. The terminals, the overlays
// and scripts/generate-audio.mjs all import this, so sound and picture cannot drift.
import captured from './captured.js';

export const FPS = 60;
export const TOTAL_FRAMES = 2700;
export const WIDTH = 1920;
export const HEIGHT = 1080;

export const SCENE = {hook: 0, reveal: 360, mac: 900, windows: 1620, finale: 2280};
export const HITS = [SCENE.hook, SCENE.reveal, SCENE.mac, SCENE.windows, SCENE.finale];

export function mulberry32(seed) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

const REPO_URL = 'https://github.com/m7eclaude-dot/Ai-Turbocharge.git';
const INSTALL = 'python -m pip install -e ".[dev]"';
const ADD = 'opencode mcp add ai-turbocharger -- ai-turbocharger-mcp';
const LIST = 'opencode mcp list';

// Each step: the prompt, the command typed, how long it "runs", and what it prints.
const MAC_STEPS = [
  {prompt: '~ % ', cmd: `git clone ${REPO_URL}`, run: 22, out: [{text: captured.gitClone, tone: 'dim'}]},
  {prompt: '~ % ', cmd: 'cd Ai-Turbocharge', run: 4, out: []},
  {prompt: 'Ai-Turbocharge % ', cmd: 'python3 -m venv .venv && source .venv/bin/activate', run: 20, out: []},
  {prompt: '(.venv) Ai-Turbocharge % ', cmd: INSTALL, run: 34, out: [{text: captured.pipInstalled, tone: 'dim'}]},
  {prompt: '(.venv) Ai-Turbocharge % ', cmd: 'pytest -q', run: 30, out: [{text: captured.pytest, tone: 'green'}]},
  {prompt: '(.venv) Ai-Turbocharge % ', cmd: ADD, run: 18, out: [{text: `◆ ${captured.added}`, tone: 'text'}]},
  {prompt: '(.venv) Ai-Turbocharge % ', cmd: LIST, run: 18, out: [{text: `✓ ${captured.connected}`, tone: 'green'}]},
];

const WIN_PROMPT = 'PS C:\\Ai-Turbocharge> ';
const WIN_VENV = '(.venv) PS C:\\Ai-Turbocharge> ';
const WIN_STEPS = [
  {prompt: 'PS C:\\> ', cmd: `git clone ${REPO_URL}`, run: 18, out: [{text: captured.gitClone, tone: 'dim'}]},
  {prompt: 'PS C:\\> ', cmd: 'cd Ai-Turbocharge', run: 3, out: []},
  {prompt: WIN_PROMPT, cmd: 'python -m venv .venv', run: 14, out: []},
  {prompt: WIN_PROMPT, cmd: '.venv\\Scripts\\activate', run: 5, out: []},
  {prompt: WIN_VENV, cmd: INSTALL, run: 46, progress: true, out: [{text: captured.pipInstalled, tone: 'dim'}]},
  {prompt: WIN_VENV, cmd: ADD, run: 14, out: [{text: `◆ ${captured.added}`, tone: 'text'}]},
  {prompt: WIN_VENV, cmd: LIST, run: 14, out: [{text: `✓ ${captured.connected}`, tone: 'green'}]},
];

// Turns steps into absolute frame numbers, including one frame per keystroke.
function schedule(steps, startFrame, cps, seed) {
  const rand = mulberry32(seed);
  let cursor = startFrame;
  return steps.map((step) => {
    const start = cursor;
    let t = start;
    const keys = [];
    for (let i = 0; i < step.cmd.length; i++) {
      // Human-ish rhythm: jitter around the base speed, a little slower after spaces.
      t += (FPS / cps) * (0.55 + rand() * 0.9) * (step.cmd[i] === ' ' ? 1.25 : 1);
      keys.push(Math.round(t));
    }
    const enter = keys[keys.length - 1] + 5;
    const done = enter + step.run;
    cursor = done + 7;
    return {...step, start, keys, enter, done};
  });
}

export const MAC = schedule(MAC_STEPS, 966, 44, 11);
export const WIN = schedule(WIN_STEPS, 1712, 54, 23);

// The hook: the title is typed, then the six MCP tools are listed one by one.
export const TITLE = 'AI-TURBOCHARGE';
const titleRand = mulberry32(5);
let titleAt = 84;
export const TITLE_KEYS = [...TITLE].map(() => Math.round((titleAt += 3 + titleRand() * 3)));
export const TOOLS = [
  ['compress_prompt_tool', 'strips filler words and wordy phrases'],
  ['compare_compression_modes', 'off, ponytail and caveman, side by side'],
  ['audit_prompt_quality', 'checks a prompt for six parts'],
  ['brainstorm_project', 'asks about what an idea leaves out'],
  ['estimate_prompt_tokens', 'characters divided by four'],
  ['get_effort_guidance', 'quick, balanced, deep or maximum'],
].map(([name, what], i) => ({name, what, at: 200 + i * 18}));

for (const [name, steps, end] of [['macOS', MAC, SCENE.windows], ['Windows', WIN, SCENE.finale]]) {
  const last = steps[steps.length - 1].done;
  if (last > end - 30) {
    throw new Error(`${name} typing ends at frame ${last}, too close to the scene end ${end}`);
  }
}
