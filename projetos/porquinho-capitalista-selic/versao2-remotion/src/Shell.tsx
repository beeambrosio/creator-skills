import React from 'react';
import {AbsoluteFill, Easing, interpolate, random, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {Defs, Pig} from './Pig';
import {CAPTION_DELAY, FPS, HEIGHT, POSES, REST, SCENE_CHUNKS, SCENE_STARTS, TOTAL_DURATION, WIDTH} from './data';

export const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

// Spring-in helper used by props: 0 → 1 with a little overshoot, starting at `at` frames.
export const usePop = (at: number, damping = 11) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  return spring({frame: frame - at, fps, config: {damping, mass: 0.7}});
};

// ---------- backgrounds
export const Gradient: React.FC<{from: string; to: string; mid?: string}> = ({from, to, mid}) => (
  <AbsoluteFill style={{background: `linear-gradient(180deg, ${from} 0%, ${mid ?? from} 55%, ${to} 100%)`}} />
);

// ---------- floating coins / confetti
export const Particles: React.FC<{confetti?: boolean; opacity?: number}> = ({confetti, opacity = 0.9}) => {
  const frame = useCurrentFrame();
  const t = frame / FPS;
  const items = new Array(confetti ? 30 : 12).fill(0).map((_, i) => {
    const kind = i < 12 ? 'coin' : 'conf';
    const x0 = random(`x${i}`) * WIDTH;
    const y0 = random(`y${i}`) * HEIGHT;
    const sp = 40 + random(`s${i}`) * 80;
    const ph = random(`p${i}`) * 6.28;
    const vr = (random(`r${i}`) - 0.5) * 200;
    const y = ((y0 + t * sp) % 2100) - 120;
    const x = x0 + Math.sin(t * 1.3 + ph) * 30;
    const spin = Math.cos(t * 3 + ph);
    return kind === 'coin' ? (
      <g key={i} transform={`translate(${x},${y}) scale(${spin},1)`}>
        <circle r={26} fill="url(#gGold)" stroke="#b47f0b" strokeWidth={3} />
        <text textAnchor="middle" dominantBaseline="central" fontFamily="Archivo Black" fontSize={26} fill="#8a5d06">$</text>
      </g>
    ) : (
      <rect key={i} x={-10} y={-5} width={20} height={10} rx={3} fill={['#e2333a', '#f4c430', '#5aa9f0', '#7cd992', '#f08bb0'][i % 5]}
        transform={`translate(${x},${y}) rotate(${t * vr})`} />
    );
  });
  return <g opacity={opacity * interpolate(frame, [0, 12], [0, 1], clamp)}>{items}</g>;
};

// ---------- karaoke caption
const Caption: React.FC<{index: number}> = ({index}) => {
  const frame = useCurrentFrame();
  const chunks = SCENE_CHUNKS[index];
  let start = CAPTION_DELAY;
  let current = -1;
  let cStart = 0;
  let cLen = 1;
  chunks.forEach((c, i) => {
    const len = Math.round(c[1] * FPS);
    if (frame >= start) {
      current = i;
      cStart = start;
      cLen = len;
    }
    start += len;
  });
  if (current < 0) return null;
  const local = frame - cStart;
  let bold = false;
  const words = chunks[current][0].split(' ').map((w) => {
    const startsBold = w.startsWith('**');
    if (startsBold) bold = true;
    const isBold = bold;
    if (w.endsWith('**') || w.match(/\*\*[,.!?:]*$/)) bold = false;
    return {text: w.replace(/\*\*/g, ''), bold: isBold};
  });
  const active = Math.min(words.length - 1, Math.floor((local / (cLen * 0.85)) * words.length));
  const pop = spring({frame: local, fps: FPS, config: {damping: 14}});
  return (
    <div style={{position: 'absolute', left: 70, right: 70, top: 1440, display: 'flex', justifyContent: 'center'}}>
      <div style={{
        background: '#2f231d', color: '#fff', fontFamily: 'Montserrat', fontWeight: 800, fontSize: 54, lineHeight: 1.3,
        textAlign: 'center', padding: '24px 34px', borderRadius: 34, boxShadow: '0 14px 30px rgba(60,25,10,.35)',
        maxWidth: 900, scale: String(interpolate(pop, [0, 1], [0.85, 1])), opacity: interpolate(local, [0, 4], [0, 1], clamp),
      }}>
        {words.map((w, i) => (
          <span key={i} style={{
            color: i === active ? '#2f231d' : w.bold ? '#ffcf3a' : i < active ? '#fff' : 'rgba(255,255,255,.75)',
            background: i === active ? '#ffcf3a' : 'transparent',
            borderRadius: 12, padding: '0 6px', margin: '0 1px', display: 'inline-block',
          }}>{w.text}</span>
        ))}
      </div>
    </div>
  );
};

// ---------- scene shell: background, props, pig, texts
type ShellProps = {
  index: number;
  pose: keyof typeof POSES;
  pig: {x: number; y: number; s: number};
  background: React.ReactNode;
  back?: React.ReactNode;
  front?: React.ReactNode;
  particles?: React.ReactNode;
  head: React.ReactNode;
  sub?: string;
  big?: string;
  hideLegs?: boolean;
  lookX?: number;
  winkFrom?: number;
};

export const Shell: React.FC<ShellProps> = (props) => {
  const frame = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  const t = frame / fps;
  const target = POSES[props.pose];
  const k = spring({frame: frame - 4, fps, config: {damping: 10, mass: 0.8}});
  const mix = (a: [number, number], b: [number, number]): [number, number] => [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k];
  const armL = mix(REST.L, target.L);
  const armR = mix(REST.R, target.R);
  armL[0] += Math.sin(t * 2.2) * 2;
  armR[0] -= Math.sin(t * 2.2 + 1) * 2;

  // talking mouth synced to caption chunks
  const chunks = SCENE_CHUNKS[props.index];
  const talkEnd = CAPTION_DELAY + Math.round(chunks.reduce((a, c) => a + c[1], 0) * fps);
  const talking = frame > CAPTION_DELAY + 3 && frame < talkEnd - 4;
  let boundary = false;
  let acc = CAPTION_DELAY;
  chunks.forEach((c) => {
    acc += Math.round(c[1] * fps);
    if (Math.abs(frame - acc) < 4) boundary = true;
  });
  const flap = Math.abs(0.5 + 0.5 * Math.sin(t * 2 * Math.PI * 4.3) * Math.sin(t * 2 * Math.PI * 1.7 + 0.5));
  const mouth = talking ? (boundary ? 0.15 : 0.25 + 0.75 * flap) : 0.35;

  const bt = t % 3.7;
  const blink = bt < 0.14 ? Math.abs(Math.cos((bt / 0.14) * Math.PI)) : 1;
  const nod = talking ? Math.sin(t * 2 * Math.PI * 1.3) * 2.2 : 0;
  const drop = spring({frame, fps, config: {damping: 12}});
  const winking = props.winkFrom !== undefined && frame > props.winkFrom && frame < props.winkFrom + 30;

  const head = spring({frame: frame - 2, fps, config: {damping: 12}});
  const sub = spring({frame: frame - 12, fps, config: {damping: 12}});
  const big = spring({frame: frame - 16, fps, config: {damping: 9}});
  const {x, y, s} = props.pig;
  const progress = (SCENE_STARTS[props.index] + frame) / TOTAL_DURATION;

  return (
    <AbsoluteFill style={{overflow: 'hidden', fontFamily: 'Montserrat'}}>
      {props.background}
      <svg width={WIDTH} height={HEIGHT} viewBox={`0 0 ${WIDTH} ${HEIGHT}`} style={{position: 'absolute', inset: 0}}>
        <Defs />
        <rect width={WIDTH} height={HEIGHT} fill="url(#glow)" />
        {props.back}
        {props.particles}
        <g transform={`translate(${x - 200 * s},${y - 550 * s - interpolate(drop, [0, 1], [70, 0])}) scale(${s})`}>
          <Pig armL={armL} armR={armR} hL={k > 0.5 ? target.hL : 'fist'} hR={k > 0.5 ? target.hR : 'fist'}
            mouth={mouth} blink={winking ? 1 : blink} winkR={winking} brow={target.brow * 10 * k + (talking ? Math.max(0, Math.sin(t * 5)) * 3 : 0)}
            browRExtra={props.pose === 'high' ? 8 : 0} tilt={target.tilt * k + nod} breathe={Math.sin(t * 2 * Math.PI * 0.7)}
            ear={t * 3.1} lookX={props.lookX} hideLegs={props.hideLegs} />
        </g>
        {props.front}
      </svg>

      <div style={{position: 'absolute', left: 0, top: 0, height: 10, width: `${progress * 100}%`, background: 'linear-gradient(90deg,#e2333a,#f4c430)'}} />
      <div style={{position: 'absolute', left: 0, right: 0, top: 120, textAlign: 'center', fontWeight: 800, fontSize: 30, letterSpacing: 6, color: 'rgba(59,42,34,.55)'}}>
        PORQUINHO CAPITALISTA
      </div>
      <div style={{position: 'absolute', left: 60, right: 60, top: 210, textAlign: 'center'}}>
        <div style={{fontFamily: 'Archivo Black', fontSize: 92, lineHeight: 1.02, color: '#3b2a22', letterSpacing: -1,
          textShadow: '0 5px 0 rgba(255,255,255,.75),0 10px 24px rgba(90,40,20,.18)', scale: String(head)}}>{props.head}</div>
        {props.sub ? <div style={{marginTop: 18, fontWeight: 800, fontSize: 44, color: '#7a3b2e', scale: String(sub)}}>{props.sub}</div> : null}
        {props.big ? (
          <div style={{fontFamily: 'Archivo Black', fontSize: 170, lineHeight: 1, marginTop: 6,
            background: 'linear-gradient(180deg,#fff1a8 0%,#f4c430 45%,#c18a0e 100%)', WebkitBackgroundClip: 'text', backgroundClip: 'text', color: 'transparent',
            filter: 'drop-shadow(0 8px 0 #8a5d06) drop-shadow(0 18px 20px rgba(90,50,0,.35))', scale: String(big), rotate: `${Math.sin(t * 2) * 1.5}deg`}}>{props.big}</div>
        ) : null}
      </div>
      <Caption index={props.index} />
      {frame === durationInFrames ? null : null}
    </AbsoluteFill>
  );
};

export const ease = Easing.bezier(0.16, 1, 0.3, 1);
