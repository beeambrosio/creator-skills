import React from 'react';
import {springTiming, TransitionSeries} from '@remotion/transitions';
import {fade} from '@remotion/transitions/fade';
import {slide} from '@remotion/transitions/slide';
import {wipe} from '@remotion/transitions/wipe';
import {SCENE_DURATIONS, TRANSITION} from './data';
import {SceneBrake, SceneHigh, SceneHook, SceneLow, SceneToday, SceneWhat, SceneWho} from './scenes';

const timing = springTiming({config: {damping: 200}, durationInFrames: TRANSITION});

export const SelicReel: React.FC = () => (
  <TransitionSeries>
    <TransitionSeries.Sequence name="Gancho" durationInFrames={SCENE_DURATIONS[0]}>
      <SceneHook />
    </TransitionSeries.Sequence>
    <TransitionSeries.Transition presentation={slide({direction: 'from-right'})} timing={timing} />
    <TransitionSeries.Sequence name="O que é" durationInFrames={SCENE_DURATIONS[1]}>
      <SceneWhat />
    </TransitionSeries.Sequence>
    <TransitionSeries.Transition presentation={wipe({direction: 'from-left'})} timing={timing} />
    <TransitionSeries.Sequence name="Quem decide" durationInFrames={SCENE_DURATIONS[2]}>
      <SceneWho />
    </TransitionSeries.Sequence>
    <TransitionSeries.Transition presentation={slide({direction: 'from-bottom'})} timing={timing} />
    <TransitionSeries.Sequence name="Freio x acelerador" durationInFrames={SCENE_DURATIONS[3]}>
      <SceneBrake />
    </TransitionSeries.Sequence>
    <TransitionSeries.Transition presentation={slide({direction: 'from-top'})} timing={timing} />
    <TransitionSeries.Sequence name="Selic alta" durationInFrames={SCENE_DURATIONS[4]}>
      <SceneHigh />
    </TransitionSeries.Sequence>
    <TransitionSeries.Transition presentation={slide({direction: 'from-bottom'})} timing={timing} />
    <TransitionSeries.Sequence name="Selic baixa" durationInFrames={SCENE_DURATIONS[5]}>
      <SceneLow />
    </TransitionSeries.Sequence>
    <TransitionSeries.Transition presentation={fade()} timing={timing} />
    <TransitionSeries.Sequence name="Hoje + CTA" durationInFrames={SCENE_DURATIONS[6]}>
      <SceneToday />
    </TransitionSeries.Sequence>
  </TransitionSeries>
);
