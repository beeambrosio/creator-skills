# Porquinho Capitalista: Reels "CDI: o que é?"

Mesmo porquinho e estilo do vídeo da Selic, com 7 cenas novas: bancos emprestando entre si, gráfico Selic x CDI,
régua 100%/110% do CDI, onde encontrar (CDB, LCI, LCA, fundos DI, FGC), CDI x poupança e a dica final.

- `versao1-html/index.original.html`: cenas, falas (lista `SCENES`) e animações. `index.html` é gerado pelo `montar.py`.
- `narracao/`: voz Gemini (Puck, `gemini-3.8-flash-tts`), passo a passo em `narracao/COMO-FAZER.md`, mais:
  - `cortes.py` escolhe os 20 pontos de corte e grava `cortes.json`;
  - `verificar.py` transcreve cada pedaço para conferir os cortes antes de renderizar.

## Antes de postar
- O valor do FGC (R$ 250 mil por CPF, por instituição) e as regras de IR citadas valiam em dez/2026: confira se mudaram.
