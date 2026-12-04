// Shared timing + content for the Selic reel.
export const FPS = 30;
export const WIDTH = 1080;
export const HEIGHT = 1920;
export const TRANSITION = 14; // frames of overlap between scenes
export const CAPTION_DELAY = 8; // frames before the first caption appears in a scene

// Caption chunks: text (use **x** for gold emphasis) + seconds on screen
export type Chunk = [string, number];

export type Pose = {
  L: [number, number]; // [shoulder, elbow] degrees, 0 = arm hanging down, + = toward viewer's left
  R: [number, number];
  hL: Hand;
  hR: Hand;
  brow: number;
  tilt: number;
};
export type Hand = 'fist' | 'open' | 'point' | 'thumb';

export const REST: Pose = {L: [14, 4], R: [-14, -4], hL: 'fist', hR: 'fist', brow: 0, tilt: 0};

export const POSES: Record<string, Pose> = {
  point: {L: [130, 40], R: [-14, -4], hL: 'point', hR: 'fist', brow: 1, tilt: -3},
  open: {L: [72, 38], R: [-72, -38], hL: 'open', hR: 'open', brow: 0.4, tilt: 0},
  present: {L: [14, 4], R: [-98, -14], hL: 'fist', hR: 'open', brow: 0.3, tilt: 4},
  drive: {L: [-8, -74], R: [8, 74], hL: 'fist', hR: 'fist', brow: 0.6, tilt: 0},
  high: {L: [135, 40], R: [-14, -4], hL: 'open', hR: 'fist', brow: 0.9, tilt: -4},
  low: {L: [34, 8], R: [-126, -40], hL: 'open', hR: 'open', brow: -0.4, tilt: 3},
  thumb: {L: [40, 112], R: [-140, -98], hL: 'thumb', hR: 'fist', brow: 0.5, tilt: -3},
};

export const SCENE_CHUNKS: Chunk[][] = [
  [
    ['Já reparou que quando a **Selic sobe**, tudo fica mais caro…', 2.7],
    ['…mas a sua poupança **rende mais**? 🤔', 2.1],
    ['Bora entender em 1 minuto! 🐷', 1.6],
  ],
  [
    ['A Selic é a **taxa básica de juros** do Brasil.', 3],
    ['Ela é a referência pra quase todos os outros juros:', 3],
    ['empréstimo, financiamento, cartão e investimentos.', 3],
  ],
  [
    ['Quem define a Selic é o **Copom**,', 2.5],
    ['um comitê do **Banco Central**,', 2.5],
    ['que se reúne **8 vezes por ano** — a cada ~45 dias.', 3],
  ],
  [
    ['O objetivo é **controlar a inflação**.', 2.8],
    ['Pensa na economia como um carro:', 2.6],
    ['Selic alta é o **freio**. Selic baixa é o **acelerador**.', 3.6],
  ],
  [
    ['Com a Selic alta, pegar dinheiro emprestado **fica caro**.', 3.2],
    ['As pessoas compram menos e os preços sobem mais devagar.', 3.4],
    ['E a renda fixa, tipo **Tesouro Selic e CDB**, rende mais! 💰', 3.4],
  ],
  [
    ['Já com a Selic baixa, o crédito **fica barato**,', 2.8],
    ['o consumo aumenta e a economia acelera.', 2.8],
    ['Bom pra crescer… mas se exagerar, a **inflação volta**. ⚠️', 3.4],
  ],
  [
    ['Hoje a Selic está em **13,75% ao ano**.', 3],
    ['Hora de fugir de dívida cara e fazer seu dinheiro trabalhar!', 3.2],
    ['Me segue que eu explico cada investimento! 🐷', 3.0],
  ],
];

const chunkFrames = (c: Chunk[]) => Math.round(c.reduce((a, x) => a + x[1], 0) * FPS);

// Every scene except the last gets extra frames to absorb the transition overlap.
export const SCENE_DURATIONS = SCENE_CHUNKS.map(
  (c, i) => chunkFrames(c) + CAPTION_DELAY + (i < SCENE_CHUNKS.length - 1 ? TRANSITION : 0),
);

export const SCENE_STARTS = SCENE_DURATIONS.map((_, i) =>
  SCENE_DURATIONS.slice(0, i).reduce((a, d) => a + d - TRANSITION, 0),
);

export const TOTAL_DURATION =
  SCENE_DURATIONS.reduce((a, d) => a + d, 0) - TRANSITION * (SCENE_DURATIONS.length - 1);
