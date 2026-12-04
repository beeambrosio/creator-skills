import React from 'react';
import type {Hand} from './data';

// Gradients/filters shared by every scene's SVG.
export const Defs: React.FC = () => (
  <defs>
    <radialGradient id="gSkin" cx="42%" cy="35%" r="70%">
      <stop offset="0" stopColor="#ffd0c0" />
      <stop offset=".55" stopColor="#f6a08f" />
      <stop offset="1" stopColor="#d9776b" />
    </radialGradient>
    <radialGradient id="gSkinLimb" cx="40%" cy="30%" r="80%">
      <stop offset="0" stopColor="#ffc6b5" />
      <stop offset="1" stopColor="#e0806f" />
    </radialGradient>
    <radialGradient id="gSnout" cx="45%" cy="35%" r="70%">
      <stop offset="0" stopColor="#f7a596" />
      <stop offset="1" stopColor="#d06a5d" />
    </radialGradient>
    <linearGradient id="gEarIn" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#e98177" />
      <stop offset="1" stopColor="#c95e57" />
    </linearGradient>
    <radialGradient id="gSuit" cx="40%" cy="30%" r="80%">
      <stop offset="0" stopColor="#6a5850" />
      <stop offset=".6" stopColor="#4a3c35" />
      <stop offset="1" stopColor="#2f2621" />
    </radialGradient>
    <linearGradient id="gSleeve" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#3a2f29" />
      <stop offset=".45" stopColor="#5e4d45" />
      <stop offset="1" stopColor="#352b26" />
    </linearGradient>
    <linearGradient id="gLapel" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#5c4b43" />
      <stop offset="1" stopColor="#3d322c" />
    </linearGradient>
    <linearGradient id="gTie" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#f0434a" />
      <stop offset="1" stopColor="#a3161d" />
    </linearGradient>
    <linearGradient id="gGold" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#fff1a8" />
      <stop offset=".45" stopColor="#f4c430" />
      <stop offset="1" stopColor="#b47f0b" />
    </linearGradient>
    <linearGradient id="gGoldH" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#b47f0b" />
      <stop offset=".5" stopColor="#ffe58a" />
      <stop offset="1" stopColor="#b47f0b" />
    </linearGradient>
    <linearGradient id="gShoe" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#6b4330" />
      <stop offset="1" stopColor="#2e1b12" />
    </linearGradient>
    <linearGradient id="gShirt" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#fffaf1" />
      <stop offset="1" stopColor="#e9dfcf" />
    </linearGradient>
    <linearGradient id="gRed" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#ff5a5f" />
      <stop offset="1" stopColor="#b3141c" />
    </linearGradient>
    <linearGradient id="gCar" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#ff6a6e" />
      <stop offset=".5" stopColor="#e2333a" />
      <stop offset="1" stopColor="#9c1219" />
    </linearGradient>
    <linearGradient id="gGreen" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#7cf0a0" />
      <stop offset="1" stopColor="#16a34a" />
    </linearGradient>
    <linearGradient id="gWhiteCard" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#ffffff" />
      <stop offset="1" stopColor="#f1e8dc" />
    </linearGradient>
    <radialGradient id="glow" cx="50%" cy="45%" r="50%">
      <stop offset="0" stopColor="#fff" stopOpacity=".75" />
      <stop offset="1" stopColor="#fff" stopOpacity="0" />
    </radialGradient>
    <filter id="soft" x="-30%" y="-30%" width="160%" height="160%">
      <feDropShadow dx="0" dy="10" stdDeviation="12" floodColor="#5a2a18" floodOpacity=".25" />
    </filter>
    <filter id="softS" x="-30%" y="-30%" width="160%" height="160%">
      <feDropShadow dx="0" dy="4" stdDeviation="4" floodColor="#5a2a18" floodOpacity=".25" />
    </filter>
    <filter id="blur8">
      <feGaussianBlur stdDeviation="8" />
    </filter>
  </defs>
);

const SHOULDER = {L: [100, 292], R: [300, 292]} as const;

const Arm: React.FC<{side: 'L' | 'R'; angle: number; elbow: number; hand: Hand}> = ({side, angle, elbow, hand}) => {
  const [sx, sy] = SHOULDER[side];
  const cuffX = side === 'L' ? -12 : 12;
  return (
    <g transform={`translate(${sx},${sy})`}>
      <g transform={`rotate(${angle})`}>
        <rect x={-24} y={-14} width={48} height={90} rx={24} fill="url(#gSleeve)" />
        <g transform={`translate(0,68) rotate(${elbow})`}>
          <rect x={-22} y={-14} width={44} height={78} rx={22} fill="url(#gSleeve)" />
          <rect x={-20} y={52} width={40} height={16} rx={7} fill="url(#gShirt)" />
          {side === 'L' ? <rect x={-21} y={64} width={42} height={9} rx={4} fill="url(#gGoldH)" /> : null}
          <circle cx={cuffX} cy={44} r={3.5} fill="url(#gGold)" />
          <circle cx={cuffX} cy={34} r={3.5} fill="url(#gGold)" />
          <circle cx={0} cy={88} r={hand === 'open' ? 28 : 25} fill="url(#gSkinLimb)" />
          {hand === 'point' ? <rect x={-7} y={96} width={14} height={38} rx={7} fill="url(#gSkinLimb)" /> : null}
          {hand === 'thumb' ? (
            <g transform={`translate(0,88) rotate(${-(angle + elbow)})`}>
              <rect x={-8} y={-46} width={16} height={40} rx={8} fill="url(#gSkinLimb)" />
            </g>
          ) : null}
        </g>
      </g>
    </g>
  );
};

export type PigProps = {
  armL: [number, number];
  armR: [number, number];
  hL: Hand;
  hR: Hand;
  mouth: number; // 0 closed .. 1 wide open
  blink: number; // 1 open .. 0 closed
  winkR?: boolean;
  brow: number;
  browRExtra?: number;
  tilt: number;
  breathe: number; // -1..1
  ear: number; // ear wiggle phase
  lookX?: number;
  hideLegs?: boolean;
};

const Mouth: React.FC<{o: number}> = ({o}) => {
  if (o < 0.08) {
    return <path d="M170 254 Q200 276 230 254" stroke="#6b1f24" strokeWidth={7} fill="none" strokeLinecap="round" />;
  }
  const by = 262 + 30 * o;
  const w = 38 + 4 * o;
  const d = `M${200 - w} 250 Q200 258 ${200 + w} 250 C ${200 + w - 4} ${by + 14}, ${200 - w + 4} ${by + 14}, ${200 - w} 250 Z`;
  return (
    <g>
      <path d={d} fill="#6b1f24" />
      {o > 0.3 ? <ellipse cx={200} cy={252 + 24 * o} rx={10 + 12 * o} ry={4 + 6 * o} fill="#f07f86" /> : null}
      <path d="M170 251 Q200 258 230 251 L228 257 Q200 263 172 257Z" fill="#fff" />
    </g>
  );
};

const Eye: React.FC<{cx: number; irisX: number; open: number}> = ({cx, irisX, open}) => (
  <g transform={`translate(0,146) scale(1,${Math.max(0.06, open)}) translate(0,-146)`}>
    <ellipse cx={cx} cy={146} rx={29} ry={33} fill="#fff" />
    <circle cx={irisX} cy={150} r={20} fill="#5a3218" />
    <circle cx={irisX} cy={150} r={11} fill="#120805" />
    <circle cx={irisX - 7} cy={141} r={6.5} fill="#fff" />
    <circle cx={irisX + 7} cy={158} r={3} fill="#fff" opacity={0.8} />
  </g>
);

// The Capitalist Pig, drawn in a 400x560 local box (feet at y≈550).
export const Pig: React.FC<PigProps> = (p) => {
  const squash = 1 + 0.012 * p.breathe;
  const look = p.lookX ?? 0;
  return (
    <g>
      <ellipse cx={200} cy={550} rx={140} ry={16} fill="#5a2a18" opacity={0.18} />
      <g transform={`translate(200,550) scale(${2 - squash},${squash}) translate(-200,-550)`}>
        {p.hideLegs ? null : (
          <g>
            <rect x={138} y={420} width={54} height={110} rx={24} fill="url(#gSleeve)" />
            <rect x={208} y={420} width={54} height={110} rx={24} fill="url(#gSleeve)" />
            <ellipse cx={160} cy={532} rx={46} ry={20} fill="url(#gShoe)" />
            <ellipse cx={240} cy={532} rx={46} ry={20} fill="url(#gShoe)" />
            <ellipse cx={150} cy={524} rx={16} ry={5} fill="#fff" opacity={0.35} />
            <ellipse cx={230} cy={524} rx={16} ry={5} fill="#fff" opacity={0.35} />
          </g>
        )}
        <ellipse cx={200} cy={362} rx={132} ry={120} fill="url(#gSuit)" />
        <path d="M150 262 L200 372 L250 262 Q200 250 150 262Z" fill="url(#gShirt)" />
        <path d="M190 296 L210 296 L216 312 L200 320 L184 312 Z" fill="#b3141c" />
        <path d="M186 314 L214 314 L224 392 L200 414 L176 392 Z" fill="url(#gTie)" />
        <path d="M200 330 L214 340 M200 350 L218 362" stroke="#ff8a8e" strokeWidth={3} opacity={0.5} />
        <path d="M140 262 Q120 300 128 330 L158 318 L146 345 L200 420 L170 300 Z" fill="url(#gLapel)" />
        <path d="M260 262 Q280 300 272 330 L242 318 L254 345 L200 420 L230 300 Z" fill="url(#gLapel)" />
        <path d="M200 420 L200 478" stroke="#2a201c" strokeWidth={3} opacity={0.6} />
        <circle cx={208} cy={436} r={7} fill="#2a201c" />
        <circle cx={208} cy={462} r={7} fill="#2a201c" />
        <path d="M248 322 L292 322 L276 302 Z" fill="#f7efe2" />
        <path d="M244 322 L296 322" stroke="#3a2f29" strokeWidth={4} />
        <g transform="translate(142,334)">
          <circle r={15} fill="url(#gGold)" stroke="#a87a0c" strokeWidth={2} />
          <rect x={-8} y={2} width={4} height={6} fill="#8a5d06" />
          <rect x={-2} y={-2} width={4} height={10} fill="#8a5d06" />
          <rect x={4} y={-7} width={4} height={15} fill="#8a5d06" />
          <path d="M-9 -2 L6 -10" stroke="#8a5d06" strokeWidth={2} />
        </g>
      </g>

      <g transform={`translate(0,${-2 * p.breathe}) rotate(${p.tilt} 200 290)`}>
        <g transform={`rotate(${Math.sin(p.ear) * 4} 130 70)`}>
          <path d="M104 98 Q 58 34 52 6 Q 98 6 166 50 Q 132 70 104 98 Z" fill="url(#gSkin)" />
          <path d="M110 84 Q 80 44 74 24 Q 104 26 148 54 Q 126 66 110 84 Z" fill="url(#gEarIn)" />
        </g>
        <g transform={`rotate(${-Math.sin(p.ear + 1) * 4} 270 70)`}>
          <path d="M296 98 Q 342 34 348 6 Q 302 6 234 50 Q 268 70 296 98 Z" fill="url(#gSkin)" />
          <path d="M290 84 Q 320 44 326 24 Q 296 26 252 54 Q 274 66 290 84 Z" fill="url(#gEarIn)" />
        </g>
        <ellipse cx={200} cy={168} rx={138} ry={126} fill="url(#gSkin)" />
        <ellipse cx={160} cy={92} rx={50} ry={22} fill="#fff" opacity={0.22} transform="rotate(-18 160 92)" />
        <ellipse cx={112} cy={222} rx={30} ry={20} fill="#ff7b7b" opacity={0.28} />
        <ellipse cx={288} cy={222} rx={30} ry={20} fill="#ff7b7b" opacity={0.28} />
        <Eye cx={152} irisX={155 + look} open={p.blink} />
        {p.winkR ? (
          <path d="M222 150 Q 248 166 274 150" stroke="#4a2a18" strokeWidth={7} fill="none" strokeLinecap="round" />
        ) : (
          <Eye cx={248} irisX={245 + look} open={p.blink} />
        )}
        <g>
          <rect x={110} y={106} width={86} height={80} rx={24} fill="#fff" fillOpacity={0.1} stroke="#4a2a18" strokeWidth={10} />
          <rect x={204} y={106} width={86} height={80} rx={24} fill="#fff" fillOpacity={0.1} stroke="#4a2a18" strokeWidth={10} />
          <path d="M194 142 Q 200 134 206 142" stroke="#4a2a18" strokeWidth={9} fill="none" />
          <path d="M110 132 L 70 124 M290 132 L 330 124" stroke="#4a2a18" strokeWidth={8} strokeLinecap="round" />
          <path d="M124 120 L 140 112 M218 120 L 234 112" stroke="#fff" strokeWidth={5} strokeLinecap="round" opacity={0.6} />
        </g>
        <path d="M122 92 Q 152 74 184 88" stroke="#4a2a18" strokeWidth={11} fill="none" strokeLinecap="round" transform={`translate(0,${-p.brow})`} />
        <path d="M216 88 Q 248 74 278 92" stroke="#4a2a18" strokeWidth={11} fill="none" strokeLinecap="round" transform={`translate(0,${-p.brow - (p.browRExtra ?? 0)})`} />
        <ellipse cx={200} cy={214} rx={52} ry={33} fill="url(#gSnout)" />
        <ellipse cx={190} cy={202} rx={20} ry={7} fill="#fff" opacity={0.25} />
        <ellipse cx={183} cy={216} rx={7.5} ry={13} fill="#8c3f3a" />
        <ellipse cx={217} cy={216} rx={7.5} ry={13} fill="#8c3f3a" />
        <Mouth o={p.mouth} />
      </g>

      <Arm side="L" angle={p.armL[0]} elbow={p.armL[1]} hand={p.hL} />
      <Arm side="R" angle={p.armR[0]} elbow={p.armR[1]} hand={p.hR} />
    </g>
  );
};
