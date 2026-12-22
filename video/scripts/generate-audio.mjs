// Synthesizes public/audio/soundtrack.wav (48 kHz, 16-bit stereo, 45 s). No samples.
// Every cue is derived from src/shared/timeline.js, the same file the picture uses.
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {FPS, HITS, MAC, SCENE, TITLE_KEYS, TOOLS, TOTAL_FRAMES, WIN, mulberry32} from '../src/shared/timeline.js';

const SR = 48000;
const DUR = TOTAL_FRAMES / FPS;
const N = Math.round(DUR * SR);
const L = new Float32Array(N);
const R = new Float32Array(N);
const rand = mulberry32(1234);
const noise = () => rand() * 2 - 1;
const TAU = Math.PI * 2;
const sec = (frame) => frame / FPS;
const clamp01 = (x) => Math.max(0, Math.min(1, x));
const smooth = (x) => x * x * (3 - 2 * x);

/** Calls fn(t) for `length` seconds from `start` and mixes the result in with a pan of -1..1. */
function add(start, length, pan, fn) {
  const i0 = Math.max(0, Math.round(start * SR));
  const i1 = Math.min(N, Math.round((start + length) * SR));
  const gl = Math.cos(((pan + 1) * Math.PI) / 4);
  const gr = Math.sin(((pan + 1) * Math.PI) / 4);
  for (let i = i0; i < i1; i++) {
    const v = fn((i - i0) / SR, i / SR);
    L[i] += v * gl;
    R[i] += v * gr;
  }
}

// How loud the bed is at each moment of the story.
const CURVE = [[0, 0.25], [6, 0.45], [15, 0.5], [27, 0.6], [33, 0.7], [38, 1], [43, 0.85], [45, 0]];
function intensity(t) {
  for (let i = 1; i < CURVE.length; i++) {
    const [t1, v1] = CURVE[i];
    const [t0, v0] = CURVE[i - 1];
    if (t <= t1) return v0 + ((v1 - v0) * (t - t0)) / (t1 - t0);
  }
  return 0;
}

// 1. Sub-bass pad: detuned A minor voices, slightly different per ear.
const VOICES = [[55, 0.5], [82.41, 0.22], [110, 0.2], [164.81, 0.08], [261.63, 0.03]];
for (let i = 0; i < N; i++) {
  const t = i / SR;
  const env = smooth(clamp01(t / 2.5)) * smooth(clamp01((DUR - t) / 2)) * (0.6 + 0.4 * intensity(t));
  let l = 0;
  let r = 0;
  for (const [f, a] of VOICES) {
    const lfo = 0.85 + 0.15 * Math.sin(TAU * 0.11 * t + f);
    l += a * lfo * Math.sin(TAU * f * 0.998 * t);
    r += a * lfo * Math.sin(TAU * f * 1.002 * t);
  }
  L[i] += l * env * 0.2;
  R[i] += r * env * 0.2;
}

// 2. Rhythmic pulse: eighth notes at 100 bpm, brighter and louder as the story builds.
const STEP = 60 / 100 / 2;
const NOTES = [110, 110, 164.81, 110, 130.81, 110, 196, 164.81];
for (let n = 0, t = 3; t < DUR - 1.5; n++, t += STEP) {
  const k = intensity(t);
  const f = NOTES[n % NOTES.length] * 2;
  const accent = n % 4 === 0 ? 1 : 0.6;
  add(t, 0.24, n % 2 ? 0.35 : -0.35, (x) => {
    const env = Math.min(1, x / 0.004) * Math.exp(-x * (22 - 10 * k));
    return (Math.sin(TAU * f * x) + 0.3 * k * Math.sin(TAU * f * 2 * x)) * env * 0.11 * k * accent;
  });
  if (n % 2 === 0 && t >= 6) {
    add(t, 0.16, 0, (x) => Math.sin(TAU * (48 + 60 * Math.exp(-x * 40)) * x) * Math.exp(-x * 26) * 0.16 * k);
  }
}

// 3. Scene hits: a short whoosh into the cue, then a falling sub boom on it.
for (const frame of HITS) {
  const at = sec(frame);
  if (at > 0) {
    let low = 0;
    add(at - 0.7, 0.7, 0, (x) => {
      const p = x / 0.7;
      low += (noise() - low) * (0.01 + 0.22 * p * p);
      return low * p * p * 0.9;
    });
  }
  let phase = 0;
  add(at, 1.8, 0, (x) => {
    phase += (TAU * (34 + 62 * Math.exp(-x * 4.5))) / SR;
    return Math.sin(phase) * Math.min(1, x / 0.006) * Math.exp(-x * 2.4) * 0.55;
  });
  let tail = 0;
  add(at, 1.1, 0, (x) => {
    tail += (noise() - tail) * 0.09;
    return tail * Math.exp(-x * 5) * 0.4;
  });
}

// 4. Keystrokes: one click per typed character, at the frame it appears on screen.
let keyCount = 0;
for (const [steps, pan] of [[MAC, -0.3], [WIN, 0.3]]) {
  for (const step of steps) {
    for (const frame of [...step.keys, step.enter]) {
      const isEnter = frame === step.enter;
      const pitch = isEnter ? 900 : 1700 + rand() * 900;
      const gain = (isEnter ? 0.34 : 0.2) * (0.75 + rand() * 0.45);
      let prev = 0;
      add(sec(frame), 0.05, pan + noise() * 0.08, (x) => {
        const w = noise();
        const hiss = w - prev; // crude high-pass
        prev = w;
        const click = hiss * Math.exp(-x * 320) * 0.7;
        const body = Math.sin(TAU * pitch * x) * Math.exp(-x * 170) * 0.5;
        return (click + body) * gain;
      });
      keyCount++;
    }
  }
}

// Clicks for the typed title, and a short tick as each tool is listed.
for (const frame of TITLE_KEYS) {
  const pitch = 1500 + rand() * 700;
  add(sec(frame), 0.05, noise() * 0.1, (x) => (noise() * Math.exp(-x * 320) * 0.5 + Math.sin(TAU * pitch * x) * Math.exp(-x * 170) * 0.5) * 0.26);
  keyCount++;
}
TOOLS.forEach(({at}, i) => {
  const f = 660 * 2 ** (i / 12);
  add(sec(at), 0.12, -0.3 + i * 0.12, (x) => Math.sin(TAU * f * x) * Math.min(1, x / 0.002) * Math.exp(-x * 40) * 0.09);
});

// 5. Success chime on every ✓, rising through each sequence.
let chimes = 0;
for (const [steps, pan] of [[MAC, -0.2], [WIN, 0.2]]) {
  steps.forEach((step, i) => {
    const base = 880 * 2 ** ([0, 2, 3, 5, 7, 10, 12][i] / 12);
    [[base, 0], [base * 1.5, 0.07]].forEach(([f, delay]) => {
      add(sec(step.done) + delay, 0.5, pan, (x) => {
        const env = Math.min(1, x / 0.003) * Math.exp(-x * 9);
        return (Math.sin(TAU * f * x) + 0.25 * Math.sin(TAU * f * 2.01 * x)) * env * 0.085;
      });
    });
    chimes++;
  });
}

// 6. Rising swell into the finale.
{
  const start = 33.5;
  const end = sec(SCENE.finale);
  let phase = 0;
  let low = 0;
  add(start, end - start, 0, (x) => {
    const p = x / (end - start);
    phase += (TAU * (70 + 620 * p * p)) / SR;
    low += (noise() - low) * (0.02 + 0.3 * p * p);
    const tone = Math.sin(phase) + 0.4 * Math.sin(phase * 2.003) + 0.2 * Math.sin(phase * 3.01);
    const duck = 1 - smooth(clamp01((p - 0.96) / 0.04)); // a breath before the drop
    return (tone * 0.09 + low * 0.35) * p * p * duck;
  });
}

// Soft-limit, fade the very end, write WAV.
let peak = 0;
for (let i = 0; i < N; i++) {
  const fade = clamp01((DUR - i / SR) / 0.6);
  L[i] = Math.tanh(L[i] * 1.1) * fade;
  R[i] = Math.tanh(R[i] * 1.1) * fade;
  peak = Math.max(peak, Math.abs(L[i]), Math.abs(R[i]));
}
const gain = 0.89 / peak;
const data = Buffer.alloc(N * 4);
for (let i = 0; i < N; i++) {
  data.writeInt16LE(Math.round(L[i] * gain * 32767), i * 4);
  data.writeInt16LE(Math.round(R[i] * gain * 32767), i * 4 + 2);
}
const header = Buffer.alloc(44);
header.write('RIFF', 0);
header.writeUInt32LE(36 + data.length, 4);
header.write('WAVE', 8);
header.write('fmt ', 12);
header.writeUInt32LE(16, 16);
header.writeUInt16LE(1, 20); // PCM
header.writeUInt16LE(2, 22); // stereo
header.writeUInt32LE(SR, 24);
header.writeUInt32LE(SR * 4, 28);
header.writeUInt16LE(4, 32);
header.writeUInt16LE(16, 34);
header.write('data', 36);
header.writeUInt32LE(data.length, 40);

const out = path.join(path.dirname(fileURLToPath(import.meta.url)), '..', 'public', 'audio', 'soundtrack.wav');
fs.mkdirSync(path.dirname(out), {recursive: true});
fs.writeFileSync(out, Buffer.concat([header, data]));
console.log(`soundtrack.wav: ${DUR}s, ${keyCount} key clicks, ${chimes} chimes, ${HITS.length} hits`);
