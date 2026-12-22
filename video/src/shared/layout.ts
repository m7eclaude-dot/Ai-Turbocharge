// Where each terminal pane sits over time. A pane is always 16:10.
import {Easing, interpolate} from 'remotion';
import {clamp} from './motion';
import {SCENE, TOTAL_FRAMES} from './timeline.js';

export type Rect = {x: number; y: number; w: number};

const SPLIT_L: Rect = {x: 48, y: 232, w: 896};
const SPLIT_R: Rect = {x: 976, y: 232, w: 896};
const FULL: Rect = {x: 192, y: 32, w: 1536};
const DONE_L: Rect = {x: 60, y: 430, w: 880};
const DONE_R: Rect = {x: 980, y: 430, w: 880};

type Key = [frame: number, rect: Rect];
const MOVE = 64; // frames a pane takes to travel

const MAC_KEYS: Key[] = [
  [SCENE.reveal, {...SPLIT_L, x: -960}],
  [SCENE.reveal + MOVE, SPLIT_L],
  [SCENE.mac, SPLIT_L],
  [SCENE.mac + MOVE, FULL],
  [SCENE.windows, FULL],
  [SCENE.windows + MOVE, {...FULL, x: -1600}],
  [SCENE.finale, {...DONE_L, x: -960}],
  [SCENE.finale + MOVE, DONE_L],
  [TOTAL_FRAMES, DONE_L],
];

const WIN_KEYS: Key[] = [
  [SCENE.reveal, {...SPLIT_R, x: 1984}],
  [SCENE.reveal + MOVE, SPLIT_R],
  [SCENE.mac, SPLIT_R],
  [SCENE.mac + MOVE, {...SPLIT_R, x: 1984}],
  [SCENE.windows, {...FULL, x: 1984}],
  [SCENE.windows + MOVE, FULL],
  [SCENE.finale, FULL],
  [SCENE.finale + MOVE, DONE_R],
  [TOTAL_FRAMES, DONE_R],
];

function at(frame: number, keys: Key[]): Rect {
  const frames = keys.map((k) => k[0]);
  const opts = {...clamp, easing: Easing.inOut(Easing.cubic)};
  const pick = (p: keyof Rect) => interpolate(frame, frames, keys.map((k) => k[1][p]), opts);
  return {x: pick('x'), y: pick('y'), w: pick('w')};
}

export const macRect = (frame: number) => at(frame, MAC_KEYS);
export const winRect = (frame: number) => at(frame, WIN_KEYS);
