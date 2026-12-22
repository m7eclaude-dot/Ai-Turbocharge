import {AbsoluteFill, interpolate, useCurrentFrame} from 'remotion';
import captured from '../shared/captured.js';
import {clamp, ease} from '../shared/motion';
import {C, DISPLAY_STACK, MONO_STACK, UI_STACK} from '../shared/theme';
import {SCENE} from '../shared/timeline.js';

const REPO = 'github.com/m7eclaude-dot/Ai-Turbocharge';

const between = (frame: number, from: number, to: number, fade = 22) =>
  Math.min(ease(frame, from, from + fade), 1 - ease(frame, to - fade, to));

/** 6-15 s: one line above the two panes and a label under each. */
const SplitLabels = () => {
  const frame = useCurrentFrame();
  const opacity = between(frame, SCENE.reveal + 66, SCENE.mac + 16);
  if (opacity <= 0) return null;
  const label = (left: number, text: string, color: string) => (
    <div style={{position: 'absolute', left, top: 824, width: 896, textAlign: 'center', fontSize: 30, color}}>{text}</div>
  );
  return (
    <AbsoluteFill style={{fontFamily: MONO_STACK, opacity}}>
      <div style={{position: 'absolute', left: 0, right: 0, top: 112, textAlign: 'center', fontSize: 44, color: C.white}}>
        Same setup on macOS, Linux and Windows
      </div>
      {label(48, 'macOS / Linux', C.cyan)}
      {label(976, 'Windows (PowerShell)', '#b79bff')}
    </AbsoluteFill>
  );
};

const TABS = [
  ['intro', SCENE.hook],
  ['setup', SCENE.reveal],
  ['macos', SCENE.mac],
  ['windows', SCENE.windows],
  ['done', SCENE.finale],
] as const;

/** A terminal-multiplexer status line that tracks the story, with the platform badge. */
const StatusBar = () => {
  const frame = useCurrentFrame();
  const active = TABS.filter(([, from]) => frame >= from).length - 1;
  const badge =
    active === 2 ? {text: 'macOS / Linux', color: C.cyan, ink: '#04121a'} :
    active === 3 ? {text: 'Windows (PowerShell)', color: C.violet, ink: C.white} : null;

  return (
    <div
      style={{
        position: 'absolute',
        left: 0,
        right: 0,
        bottom: 0,
        height: 64,
        display: 'flex',
        alignItems: 'center',
        gap: 34,
        padding: '0 32px',
        background: C.macBg,
        borderTop: `1px solid ${C.line}`,
        fontFamily: MONO_STACK,
        fontSize: 24,
        color: C.dim,
        opacity: ease(frame, SCENE.reveal, SCENE.reveal + 30),
      }}
    >
      <span style={{color: C.green}}>[ai-turbocharge]</span>
      {TABS.map(([name], i) => (
        <span key={name} style={{color: i === active ? C.white : C.dim, fontWeight: i === active ? 700 : 400}}>
          {i}:{name}
          {i === active ? '*' : ''}
        </span>
      ))}
      <span style={{flex: 1}} />
      {badge && (
        <span style={{background: badge.color, color: badge.ink, fontWeight: 700, borderRadius: 999, padding: '6px 24px'}}>{badge.text}</span>
      )}
      {active === 4 && <span>v{captured.version}</span>}
    </div>
  );
};

const EndCard = () => {
  const frame = useCurrentFrame();
  const t = ease(frame, SCENE.finale + 50, SCENE.finale + 100);
  if (t <= 0) return null;
  return (
    <AbsoluteFill style={{alignItems: 'center', paddingTop: 70, opacity: t, transform: `translateY(${(1 - t) * 24}px)`}}>
      <div style={{fontFamily: DISPLAY_STACK, fontWeight: 700, fontSize: 120, color: C.white, lineHeight: 1.1}}>Ai-Turbocharge</div>
      <div style={{fontFamily: MONO_STACK, fontSize: 40, color: C.cyan, marginTop: 14}}>{REPO}</div>
      <div style={{fontFamily: UI_STACK, fontSize: 28, color: C.dim, marginTop: 20}}>
        v{captured.version} · MIT · Python 3.10+ · no API key
      </div>
    </AbsoluteFill>
  );
};

export const HUD = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill>
      <SplitLabels />
      <EndCard />
      <StatusBar />
      {/* fade in from black */}
      <AbsoluteFill style={{background: '#000', opacity: interpolate(frame, [0, 40], [1, 0], clamp)}} />
    </AbsoluteFill>
  );
};
