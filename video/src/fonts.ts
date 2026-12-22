// Fonts ship inside node_modules, so rendering needs no network.
import '@fontsource/inter/400.css';
import '@fontsource/inter/600.css';
import '@fontsource/jetbrains-mono/400.css';
import '@fontsource/jetbrains-mono/700.css';
import '@fontsource/space-grotesk/500.css';
import '@fontsource/space-grotesk/700.css';
import {useEffect, useState} from 'react';
import {cancelRender, continueRender, delayRender} from 'remotion';

const FACES = [
  '400 28px Inter',
  '600 28px Inter',
  '400 28px "JetBrains Mono"',
  '700 28px "JetBrains Mono"',
  '500 28px "Space Grotesk"',
  '700 28px "Space Grotesk"',
];

/** Canvas 2D will silently fall back to another font unless the face is loaded first. */
export function useFontsReady() {
  const [ready, setReady] = useState(false);
  const [handle] = useState(() => delayRender('Loading fonts'));
  useEffect(() => {
    Promise.all(FACES.map((f) => document.fonts.load(f, 'Aa➜✓…◆'))).then(
      () => {
        setReady(true);
        continueRender(handle);
      },
      (err) => cancelRender(err),
    );
  }, [handle]);
  return ready;
}
