import React from 'react';
import {Composition, Folder} from 'remotion';
import {FPS, HEIGHT, SCENE_DURATIONS, TOTAL_DURATION, WIDTH} from './data';
import {SCENE_COMPONENTS} from './scenes';
import {SelicReel} from './SelicReel';

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="SelicReel" component={SelicReel} width={WIDTH} height={HEIGHT} fps={FPS} durationInFrames={TOTAL_DURATION} />
    <Folder name="Cenas">
      {SCENE_COMPONENTS.map((C, i) => (
        <Composition key={i} id={`Cena${i + 1}`} component={C} width={WIDTH} height={HEIGHT} fps={FPS} durationInFrames={SCENE_DURATIONS[i]} />
      ))}
    </Folder>
  </>
);
