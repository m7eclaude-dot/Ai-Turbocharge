// audio -> Remotion render -> FFmpeg loudness normalisation and final encode.
//
//   npm run render:final
//
// Optional environment variables:
//   BROWSER=/path    use a specific Chrome instead of the one Remotion downloads
//   CONCURRENCY=4    number of parallel render tabs
import {spawnSync} from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const out = path.join(root, 'out');
const raw = path.join(out, 'raw.mp4');
const final = path.join(out, 'ai-turbocharge-demo.mp4');
fs.mkdirSync(out, {recursive: true});

function run(cmd, args, capture = false) {
  const r = spawnSync(cmd, args, {cwd: root, encoding: 'utf8', stdio: capture ? 'pipe' : 'inherit'});
  if (r.error?.code === 'ENOENT') {
    console.error(`${cmd} not found. Install FFmpeg and make sure it is on PATH.`);
    process.exit(1);
  }
  if (r.status !== 0) {
    if (capture) console.error(r.stderr);
    process.exit(r.status ?? 1);
  }
  return r;
}

run('ffmpeg', ['-version'], true); // fail early, before a long render
run(process.execPath, ['scripts/generate-audio.mjs']);

const flags = ['render', 'src/index.ts', 'AiTurbochargeDemo', raw];
if (process.env.BROWSER) flags.push(`--browser-executable=${process.env.BROWSER}`, '--chrome-mode=chrome-for-testing');
if (process.env.CONCURRENCY) flags.push(`--concurrency=${process.env.CONCURRENCY}`);
run(process.execPath, [path.join(root, 'node_modules', '@remotion', 'cli', 'remotion-cli.js'), ...flags]);

// Two-pass loudnorm: measure, then apply with the measured values.
const target = 'loudnorm=I=-16:TP=-1.5:LRA=11';
const probe = run('ffmpeg', ['-hide_banner', '-i', raw, '-vn', '-af', `${target}:print_format=json`, '-f', 'null', '-'], true);
const m = JSON.parse(probe.stderr.slice(probe.stderr.lastIndexOf('{'), probe.stderr.lastIndexOf('}') + 1));
const second = `${target}:measured_I=${m.input_i}:measured_TP=${m.input_tp}:measured_LRA=${m.input_lra}:measured_thresh=${m.input_thresh}:offset=${m.target_offset}:linear=true`;

run('ffmpeg', [
  '-y', '-loglevel', 'error', '-i', raw,
  '-map', '0:v:0', '-map', '0:a:0',
  '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-pix_fmt', 'yuv420p',
  '-af', second, '-ar', '48000', '-c:a', 'aac', '-b:a', '192k',
  '-t', '45', '-movflags', '+faststart', final,
]);
console.log(`\nwrote ${path.relative(root, final)}`);
