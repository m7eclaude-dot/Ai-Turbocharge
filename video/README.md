# Ai-Turbocharge demo video

45 seconds, 1920x1080, 60 fps, H.264 + AAC. Built with Remotion as a flat, terminal-style
video. The picture is drawn in code and the soundtrack is synthesized by a script, so there are
no samples or images to download.

## Commands

You need Node 18+ and [FFmpeg](https://ffmpeg.org/) on your PATH.

```bash
cd video
npm install            # the project is already here, nothing to scaffold
npm run audio          # writes public/audio/soundtrack.wav
npm run dev            # preview in Remotion Studio
npm run render:final   # writes out/ai-turbocharge-demo.mp4
```

Run `npm run audio` before `npm run dev`; `render:final` does it for you.

`BROWSER=/path/to/chrome` and `CONCURRENCY=4` are accepted. In PowerShell set them with
`$env:CONCURRENCY="4"`.

## Layout

```
video/
  remotion.config.ts        encoder settings
  scripts/
    generate-audio.mjs      synthesizes the soundtrack
    render-final.mjs        render, loudness-normalise, encode
    capture-output.mjs      re-records the terminal output shown in the video
  src/
    index.ts  Root.tsx  Video.tsx  fonts.ts
    shared/timeline.js      every frame number; picture and sound both import it
    shared/captured.js      real command output (generated)
    shared/layout.ts        where the two terminal panes sit over time
    shared/motion.ts theme.ts
    terminal/drawTerminal.ts TerminalPane.tsx
    overlays/Hook.tsx       title and tool list
    overlays/HUD.tsx        labels, status bar, end card
```

## Changing things

- **Commands in the terminals:** edit `MAC_STEPS` / `WIN_STEPS` in `src/shared/timeline.js`.
  Keystroke sounds and chimes move with them. The build throws if typing no longer fits
  its scene.
- **Command output:** run `npm run capture` (needs Python, network and `opencode` on PATH).
  It performs the setup in a temporary folder and records what was printed. Don't hand-write
  output.

## About what's on screen

- Output lines were recorded on Linux with OpenCode 1.19.6. The Windows terminal uses the
  Windows commands with the same output; it was not recorded on a Windows machine.
- The pip line is shortened with `…`, and the Windows progress bar is a plain activity bar.
- The check marks are a video device, not something the terminal prints.

## Determinism

Everything is a function of the frame number. There is no `useFrame`, no wall clock and no
unseeded randomness, so frames can render in any order on any number of tabs.

## Licensing

Remotion has its own license, which requires a paid licence for some companies. Check
[remotion.dev/license](https://www.remotion.dev/license) before commercial use. The bundled
fonts (Inter, JetBrains Mono, Space Grotesk) are under the SIL Open Font License.
