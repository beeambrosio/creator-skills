# Porquinho Capitalista: Reels "O que é a taxa Selic?"

## Pastas

- **videos/**
  - `1_html_boca_sincronizada.mp4`: versão final preferida (boca segue as sílabas)
  - `1_html_original.mp4`: primeira versão (boca de "fantoche")
  - `2_remotion.mp4`: versão feita no Remotion (transições e legenda karaokê)
- **versao1-html/**: código da versão 1
  - `index.html`: animação inteira (porquinho, cenas, legendas, sincronia da boca)
  - `render.js`: renderiza os quadros com Playwright + Chrome
  - `index_boca_antiga.html`: versão anterior, com a boca antiga
- **versao2-remotion/**: projeto Remotion (sem `node_modules`)
  - `src/data.ts`: textos, tempos e poses de todas as cenas
  - `src/Pig.tsx`: desenho do porquinho
  - `src/scenes.tsx`: as 7 cenas
- **vozes/**: testes de voz gratuitos (animado, grave, natural) + a amostra do Voice Design
- **personagem/capitalist_pig.json**: ficha do personagem

## Como gerar os vídeos de novo

### Versão 1 (HTML)
Precisa de Node 20+, Playwright, Google Chrome e ffmpeg.
```
cd versao1-html
node render.js frames 0 -1
ffmpeg -framerate 30 -i frames/%05d.jpg -c:v libx264 -crf 19 -pix_fmt yuv420p video.mp4
```
Ajuste o caminho do Playwright e do Chrome no topo de `render.js` se for preciso.
Para mudar uma fala ou o tempo dela, edite a lista `SCENES` em `index.html`.

### Versão 2 (Remotion)
```
cd versao2-remotion
npm install
npx remotion studio      # pré-visualizar e editar
npx remotion render SelicReel video.mp4
```

## Atenção
- Selic usada: **13,75% a.a.** (Copom de 04/11/2026). Confira o valor depois da reunião de 09/12/2026.
- Os vídeos não têm áudio. A narração com a voz "Thiago" está no ElevenLabs (fluxo "Reels Selic – Porquinho Capitalista").
- Roteiro completo, com os prompts de cada cena: documento "Reels: O que é a taxa Selic?" no Claude.
