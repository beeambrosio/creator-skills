import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame} from 'remotion';
import {CAPTION_DELAY, FPS} from './data';
import {clamp, ease, Gradient, Particles, Shell, usePop} from './Shell';

const sec = (s: number) => Math.round(s * FPS) + CAPTION_DELAY;
const useT = () => useCurrentFrame() / FPS;

// ---------------- 1. Hook
export const SceneHook: React.FC = () => (
  <Shell index={0} pose="point" pig={{x: 540, y: 1380, s: 1.5}} head="SELIC: O QUE É?"
    background={<Gradient from="#ffe3d4" mid="#ffc9b0" to="#f7c27a" />} particles={<Particles />} />
);

// ---------------- 2. O que é
const ICONS = ['🏠', '🚗', '💳', '🐖'];
const Percent: React.FC = () => {
  const t = useT();
  const pop = usePop(sec(0.2));
  const icons = [usePop(sec(0.6)), usePop(sec(0.75)), usePop(sec(0.9)), usePop(sec(1.05))];
  return (
    <g transform={`translate(790,${780 + Math.sin(t * 2) * 12}) scale(${pop})`}>
      {[['#8a5d06', 8, 14], ['#b47f0b', 4, 7], ['url(#gGold)', 0, 0]].map(([fill, dx, dy], i) => (
        <text key={i} textAnchor="middle" dominantBaseline="central" fontFamily="Archivo Black" fontSize={280} fill={fill as string}
          transform={`translate(${dx},${dy})`}>%</text>
      ))}
      <ellipse cx={-50} cy={-80} rx={26} ry={10} fill="#fff" opacity={0.7} transform="rotate(-30 -50 -80)" />
      {ICONS.map((ic, i) => {
        const a = t * 0.9 + (i * Math.PI) / 2;
        return (
          <g key={ic} transform={`translate(${Math.cos(a) * 210},${Math.sin(a) * 120 + 30}) scale(${icons[i]})`}>
            <circle r={58} fill="#fff" filter="url(#softS)" />
            <text textAnchor="middle" dominantBaseline="central" fontSize={60} fontFamily="Noto Color Emoji">{ic}</text>
          </g>
        );
      })}
    </g>
  );
};
export const SceneWhat: React.FC = () => (
  <Shell index={1} pose="open" pig={{x: 420, y: 1390, s: 1.32}} head="TAXA BÁSICA DE JUROS"
    background={<Gradient from="#fff6ee" to="#ffd3cb" />} back={<Percent />} />
);

// ---------------- 3. Quem decide
const CIRCLED = [1, 6, 11, 14, 19, 22, 25, 27];
const BankAndCalendar: React.FC = () => {
  const t = useT();
  const bank = usePop(sec(0.2));
  const cal = usePop(sec(5.0));
  return (
    <g>
      <g transform={`translate(800,1230) scale(${bank})`} filter="url(#soft)">
        <path d="M-200 -150 L0 -260 L200 -150 Z" fill="url(#gWhiteCard)" stroke="#c9a46a" strokeWidth={6} strokeLinejoin="round" />
        <circle cx={0} cy={-190} r={30} fill="url(#gGold)" />
        <text y={-189} textAnchor="middle" dominantBaseline="central" fontFamily="Archivo Black" fontSize={40} fill="#8a5d06">$</text>
        <rect x={-190} y={-150} width={380} height={30} rx={6} fill="#f3e6d2" />
        {[-165, -75, 31, 121].map((cx) => (
          <rect key={cx} x={cx} y={-118} width={44} height={210} rx={8} fill="url(#gWhiteCard)" stroke="#d9c3a0" strokeWidth={3} />
        ))}
        <rect x={-210} y={92} width={420} height={28} rx={6} fill="#efdcc0" />
        <rect x={-230} y={120} width={460} height={30} rx={6} fill="#e5cba6" />
      </g>
      <g transform={`translate(800,${800 + Math.sin(t * 2) * 10}) rotate(${Math.sin(t * 1.5) * 3}) scale(${cal})`} filter="url(#soft)">
        <rect x={-150} y={-130} width={300} height={270} rx={28} fill="url(#gWhiteCard)" />
        <path d="M-150 -102 Q-150 -130 -122 -130 L122 -130 Q150 -130 150 -102 L150 -60 L-150 -60Z" fill="url(#gRed)" />
        <rect x={-90} y={-150} width={16} height={44} rx={8} fill="#7a3b2e" />
        <rect x={74} y={-150} width={16} height={44} rx={8} fill="#7a3b2e" />
        {new Array(28).fill(0).map((_, i) => {
          const x = -114 + (i % 7) * 38;
          const y = -26 + Math.floor(i / 7) * 40;
          const n = CIRCLED.indexOf(i);
          const ring = n >= 0 ? interpolate(t, [5.4 + n * 0.12, 5.6 + n * 0.12], [0, 1], clamp) : 0;
          return (
            <g key={i}>
              {n >= 0 ? <circle cx={x} cy={y} r={16 * ring} fill="none" stroke="#e2333a" strokeWidth={5} /> : null}
              <circle cx={x} cy={y} r={6} fill="#c9b29a" />
            </g>
          );
        })}
      </g>
    </g>
  );
};
const City: React.FC = () => (
  <AbsoluteFill>
    <Gradient from="#ffeedd" to="#ffcdb0" />
    <svg width={1080} height={1920} style={{position: 'absolute'}}>
      <g fill="#f8c4a6" opacity={0.8} style={{filter: 'blur(8px)'}}>
        <rect x={20} y={760} width={150} height={620} rx={10} /><rect x={190} y={880} width={120} height={500} rx={10} />
        <rect x={760} y={700} width={140} height={680} rx={10} /><rect x={920} y={840} width={160} height={540} rx={10} />
      </g>
      <rect y={1330} width={1080} height={590} fill="#f3b493" />
    </svg>
  </AbsoluteFill>
);
export const SceneWho: React.FC = () => (
  <Shell index={2} pose="present" pig={{x: 330, y: 1390, s: 1.3}} head="QUEM DECIDE?" sub="O COPOM, do Banco Central" lookX={5}
    background={<City />} back={<BankAndCalendar />} />
);

// ---------------- 4. Freio x acelerador
const Road: React.FC = () => {
  const t = useT();
  const dash = (t * 400) % 260;
  return (
    <AbsoluteFill>
      <Gradient from="#ffe2a8" mid="#ffbe90" to="#f6a07c" />
      <svg width={1080} height={1920} style={{position: 'absolute'}}>
        <circle cx={540} cy={900} r={200} fill="#fff3c4" opacity={0.8} style={{filter: 'blur(8px)'}} />
        <path d="M0 1080 Q 250 960 520 1060 T 1080 1020 L1080 1920 L0 1920Z" fill="#f0a27c" />
        <path d="M0 1160 Q 300 1080 600 1150 T 1080 1120 L1080 1920 L0 1920Z" fill="#e8916d" />
        <path d="M470 1100 L610 1100 L1080 1920 L0 1920Z" fill="#7d655b" />
        {[0, 1, 2, 3].map((i) => {
          const p = ((i * 260 + dash) % 1040) / 1040; // 0 far → 1 near
          const y = 1110 + p * p * 800;
          const w = 8 + p * 70;
          return <rect key={i} x={540 - w / 2} y={y} width={w} height={20 + p * 140} fill="#ffe08a" />;
        })}
      </svg>
    </AbsoluteFill>
  );
};
const TrafficLight: React.FC<{x: number; at: number; red: boolean; label: string; sub: string}> = ({x, at, red, label, sub}) => {
  const pop = usePop(sec(at));
  return (
    <g transform={`translate(${x},1000) scale(${pop})`}>
      <text y={-290} textAnchor="middle" fontFamily="Archivo Black" fontSize={44} fill="#3b2a22">{label}</text>
      <text y={-245} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={32} fill="#7a3b2e">{sub}</text>
      <rect x={-12} y={0} width={24} height={330} fill="#5b4a42" />
      <rect x={-60} y={-210} width={120} height={230} rx={30} fill="#3b302b" filter="url(#softS)" />
      <circle cx={0} cy={-145} r={38} fill={red ? 'url(#gRed)' : '#5c4f49'} />
      <circle cx={0} cy={-50} r={38} fill={red ? '#5c4f49' : 'url(#gGreen)'} />
      <circle cx={0} cy={red ? -145 : -50} r={60} fill={red ? '#ff4b4b' : '#3ee07a'} opacity={0.25} />
    </g>
  );
};
const Car: React.FC = () => {
  const t = useT();
  const pop = usePop(3, 13);
  const vib = Math.sin(t * 40) * 1.5;
  return (
    <g>
      <g transform={`translate(540,${1250 + vib}) scale(${pop})`} filter="url(#soft)">
        <ellipse cx={0} cy={210} rx={330} ry={26} fill="#3b2a22" opacity={0.3} />
        <rect x={-300} y={150} width={90} height={70} rx={26} fill="#2a201c" />
        <rect x={210} y={150} width={90} height={70} rx={26} fill="#2a201c" />
        <path d="M-300 30 Q-300 -40 -220 -50 L220 -50 Q300 -40 300 30 L300 150 Q300 190 260 190 L-260 190 Q-300 190 -300 150 Z" fill="url(#gCar)" />
        <path d="M-270 -40 L270 -40" stroke="#ffb1b3" strokeWidth={10} strokeLinecap="round" opacity={0.7} />
        {[-200, 200].map((cx) => (
          <g key={cx}>
            <circle cx={cx} cy={50} r={46} fill="#fff6d6" stroke="#9c1219" strokeWidth={8} />
            <circle cx={cx - 10} cy={40} r={14} fill="#fff" />
          </g>
        ))}
        <rect x={-110} y={60} width={220} height={70} rx={26} fill="#5b1013" />
        <path d="M-90 80 L90 80 M-90 100 L90 100 M-90 120 L90 120" stroke="#9c4a4e" strokeWidth={5} />
        <rect x={-90} y={140} width={180} height={34} rx={8} fill="#fff8e6" />
        <text y={158} textAnchor="middle" dominantBaseline="central" fontFamily="Archivo Black" fontSize={26} fill="#3b2a22">SELIC</text>
      </g>
      <g transform={`translate(540,${1088 + vib}) rotate(${Math.sin(t * 1.6) * 12}) scale(${pop})`}>
        <circle r={80} fill="none" stroke="#2a201c" strokeWidth={20} />
        <path d="M-78 0 L78 0 M0 0 L0 78" stroke="#2a201c" strokeWidth={14} />
        <circle r={18} fill="url(#gGold)" />
      </g>
    </g>
  );
};
export const SceneBrake: React.FC = () => (
  <Shell index={3} pose="drive" pig={{x: 540, y: 1330, s: 1.15}} hideLegs
    head={<>FREIO <span style={{fontSize: '.6em'}}>vs</span> ACELERADOR</>}
    background={<Road />}
    back={<><TrafficLight x={165} at={5.3} red label="FREIO" sub="Selic alta" /><TrafficLight x={915} at={6.6} red={false} label="ACELERA" sub="Selic baixa" /></>}
    front={<Car />} />
);

// ---------------- 5. Selic alta
const CoinStack: React.FC<{x: number; n: number}> = ({x, n}) => (
  <g transform={`translate(${x},0)`}>
    {new Array(n).fill(0).map((_, i) => {
      const y = -i * 20;
      return (
        <g key={i}>
          <rect x={-52} y={y - 14} width={104} height={20} fill="#c18a0e" />
          <ellipse cx={0} cy={y + 6} rx={52} ry={13} fill="#a87a0c" />
          <ellipse cx={0} cy={y - 14} rx={52} ry={13} fill="url(#gGold)" stroke="#b47f0b" strokeWidth={2} />
        </g>
      );
    })}
  </g>
);
const UpArrow: React.FC = () => {
  const frame = useCurrentFrame();
  const grow = interpolate(frame, [sec(0.3), sec(1.5)], [0, 1], {...clamp, easing: ease});
  const l = usePop(sec(6.6));
  const r = usePop(sec(7.0));
  return (
    <g>
      <g transform={`translate(200,1380) scale(1,${grow})`} filter="url(#soft)">
        <path d="M-60 0 L-60 -380 L-120 -380 L0 -520 L120 -380 L60 -380 L60 0 Z" fill="url(#gGoldH)" stroke="#b47f0b" strokeWidth={6} strokeLinejoin="round" />
      </g>
      <g transform={`translate(240,1400) scale(${l})`}><CoinStack x={-70} n={6} /><CoinStack x={60} n={9} /></g>
      <g transform={`translate(930,1400) scale(${r})`}><CoinStack x={-60} n={7} /><CoinStack x={60} n={4} /></g>
    </g>
  );
};
export const SceneHigh: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <Shell index={4} pose="high" pig={{x: 610, y: 1390, s: 1.3}} head="SELIC ALTA ⬆️" sub="crédito caro • renda fixa rende mais" lookX={-4}
      background={<Gradient from="#ffe8dc" to="#f6cf74" />} back={<UpArrow />}
      particles={frame > sec(6.6) ? <Particles opacity={0.8} /> : null} />
  );
};

// ---------------- 6. Selic baixa
const DownAndCart: React.FC = () => {
  const frame = useCurrentFrame();
  const fall = interpolate(frame, [sec(0.3), sec(1.3)], [0, 1], {...clamp, easing: ease});
  const pop = usePop(sec(0.3));
  const cartIn = interpolate(frame, [sec(2.6), sec(3.4)], [400, 0], {...clamp, easing: ease});
  return (
    <g>
      <g transform={`translate(170,${900 + fall * 480}) scale(${pop})`} filter="url(#soft)">
        <path d="M-55 -420 L55 -420 L55 -120 L110 -120 L0 0 L-110 -120 L-55 -120 Z" fill="url(#gRed)" stroke="#8c1016" strokeWidth={6} strokeLinejoin="round" />
      </g>
      <g transform={`translate(${870 - cartIn},1400)`} opacity={interpolate(frame, [sec(2.6), sec(2.9)], [0, 1], clamp)} filter="url(#soft)">
        <rect x={-95} y={-215} width={70} height={80} rx={8} fill="#5aa9f0" transform="rotate(-8 -60 -175)" />
        <rect x={-20} y={-245} width={80} height={110} rx={8} fill="#f4c430" />
        <rect x={55} y={-200} width={60} height={65} rx={8} fill="#7cd992" transform="rotate(10 85 -165)" />
        <rect x={-60} y={-290} width={60} height={60} rx={8} fill="#f08bb0" transform="rotate(12 -30 -260)" />
        <path d="M-150 -175 L-120 -175 L-90 -10 L110 -10 L135 -140 L-115 -140" fill="none" stroke="#5b4a42" strokeWidth={14} strokeLinecap="round" strokeLinejoin="round" />
        <path d="M-112 -100 L126 -100 M-104 -55 L118 -55" stroke="#5b4a42" strokeWidth={8} />
        <circle cx={-70} cy={25} r={22} fill="#3b302b" /><circle cx={90} cy={25} r={22} fill="#3b302b" />
      </g>
    </g>
  );
};
export const SceneLow: React.FC = () => (
  <Shell index={5} pose="low" pig={{x: 470, y: 1390, s: 1.28}} head="SELIC BAIXA ⬇️" sub="crédito barato • risco de inflação"
    background={<Gradient from="#fff3ea" to="#ffc8c4" />} back={<DownAndCart />} />
);

// ---------------- 7. Hoje + CTA
export const SceneToday: React.FC = () => (
  <Shell index={6} pose="thumb" pig={{x: 540, y: 1400, s: 1.22}} head="SELIC HOJE" big="13,75%" winkFrom={sec(3.4)}
    background={<Gradient from="#ffe3d4" mid="#ffc9b0" to="#f7c27a" />} particles={<Particles confetti opacity={1} />} />
);

export const SCENE_COMPONENTS = [SceneHook, SceneWhat, SceneWho, SceneBrake, SceneHigh, SceneLow, SceneToday];
export const SCENE_NAMES = ['Gancho', 'O que é', 'Quem decide', 'Freio x acelerador', 'Selic alta', 'Selic baixa', 'Hoje + CTA'];
