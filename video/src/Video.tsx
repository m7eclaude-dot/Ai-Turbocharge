import {AbsoluteFill, Audio, staticFile, useCurrentFrame} from 'remotion';
import {useFontsReady} from './fonts';
import {HUD} from './overlays/HUD';
import {Hook} from './overlays/Hook';
import {macRect, winRect} from './shared/layout';
import {C} from './shared/theme';
import {SCENE} from './shared/timeline.js';
import {TerminalPane} from './terminal/TerminalPane';

export const Video = ({withAudio}: {withAudio: boolean}) => {
  const frame = useCurrentFrame();
  const ready = useFontsReady();

  return (
    <AbsoluteFill style={{background: C.bg}}>
      {withAudio && <Audio src={staticFile('audio/soundtrack.wav')} />}
      {ready && (
        <>
          <Hook />
          {frame >= SCENE.reveal && (
            <>
              <TerminalPane platform="mac" rect={macRect(frame)} focused={frame >= SCENE.mac && frame < SCENE.windows} />
              <TerminalPane platform="windows" rect={winRect(frame)} focused={frame >= SCENE.windows && frame < SCENE.finale} />
            </>
          )}
          <HUD />
        </>
      )}
    </AbsoluteFill>
  );
};
