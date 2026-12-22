import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {ease} from '../shared/motion';
import {C, MONO_STACK} from '../shared/theme';
import {SCENE, TITLE, TITLE_KEYS, TOOLS} from '../shared/timeline.js';

/** 0-6 s: the title is typed like a heading in a file, then the tools are listed. */
export const Hook = () => {
  const frame = useCurrentFrame();
  const leave = ease(frame, SCENE.reveal - 34, SCENE.reveal);
  if (leave >= 1) return null;
  const typed = TITLE_KEYS.filter((k) => k <= frame).length;
  const typing = typed < TITLE.length;

  return (
    <AbsoluteFill style={{fontFamily: MONO_STACK, opacity: 1 - leave, transform: `translateY(${-leave * 60}px)`}}>
      <div style={{position: 'absolute', left: 300, top: 190, fontSize: 112, fontWeight: 700, color: C.white, whiteSpace: 'pre'}}>
        <span style={{color: C.dim}}># </span>
        {TITLE.slice(0, typed)}
        <span
          style={{
            display: 'inline-block',
            width: 56,
            height: 108,
            marginLeft: 6,
            verticalAlign: 'text-bottom',
            background: C.cyan,
            opacity: typing || Math.floor(frame / 28) % 2 === 0 ? 1 : 0,
          }}
        />
      </div>
      <div style={{position: 'absolute', left: 300, top: 358, fontSize: 34, color: C.text, opacity: ease(frame, 160, 190)}}>
        Six prompt tools for OpenCode, in a local MCP server
      </div>
      <div style={{position: 'absolute', left: 300, top: 468, width: 1320, borderTop: `1px solid ${C.line}`, opacity: ease(frame, 180, 200)}} />
      {TOOLS.map((tool, i) => (
        <div
          key={tool.name}
          style={{position: 'absolute', left: 300, top: 504 + i * 64, display: 'flex', fontSize: 30, opacity: ease(frame, tool.at, tool.at + 14)}}
        >
          <span style={{width: 600, color: C.cyan}}>{tool.name}</span>
          <span style={{color: C.dim}}>{tool.what}</span>
        </div>
      ))}
    </AbsoluteFill>
  );
};
