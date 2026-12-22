import {useLayoutEffect, useRef} from 'react';
import {useCurrentFrame} from 'remotion';
import type {Rect} from '../shared/layout';
import {C} from '../shared/theme';
import {H, W, drawTerminal, type Platform} from './drawTerminal';

// Backing resolution above the logical 1280x800 keeps text sharp in the large pane.
const RES = 1.5;

export const TerminalPane = ({platform, rect, focused}: {platform: Platform; rect: Rect; focused: boolean}) => {
  const frame = useCurrentFrame();
  const ref = useRef<HTMLCanvasElement>(null);

  useLayoutEffect(() => {
    const ctx = ref.current!.getContext('2d')!;
    ctx.setTransform(RES, 0, 0, RES, 0, 0);
    drawTerminal(ctx, platform, frame);
  }, [platform, frame]);

  const accent = platform === 'mac' ? C.cyan : C.violet;
  return (
    <canvas
      ref={ref}
      width={W * RES}
      height={H * RES}
      style={{
        position: 'absolute',
        left: rect.x,
        top: rect.y,
        width: rect.w,
        height: (rect.w * H) / W,
        borderRadius: 12,
        outline: `2px solid ${focused ? accent : C.line}`,
      }}
    />
  );
};
