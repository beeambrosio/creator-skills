# Narração do vídeo (voz Gemini, Puck)

Rodar a partir da raiz do repositório. `P=projetos/porquinho-capitalista-selic`

1. Gerar a narração inteira numa só chamada (o plano grátis dá 10 por dia em cada modelo):
   `python3 $P/narracao/narracao_unica.py $P gemini-3.8-flash-tts`
2. Cortar em 21 falas, ajustar os tempos das legendas/boca e montar a trilha:
   `python3 $P/narracao/montar.py $P narracao/narracao-gemini-3.8-flash-tts.wav`
3. Renderizar os quadros (Playwright + Chromium) e juntar com a trilha:
   `cd $P/versao1-html && node render.js ../frames 0 -1`
   `ffmpeg -framerate 30 -i ../frames/%05d.jpg -i ../narracao/trilha.wav -c:v libx264 -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest video.mp4`

`index.original.html` guarda os tempos originais; `index.html` é gerado pelo passo 2.
As fontes (Archivo Black, Montserrat) estão em `versao1-html/fonts`.

## Quando as pausas entre falas são curtas
O `montar.py` procura 20 pausas longas (0,8 s ou mais). O modelo novo pausa menos, então os pontos de corte
ficam em `narracao/cortes.json` (20 tempos, em segundos). Confira cada pedaço transcrevendo-o antes de renderizar:
um corte no meio de uma frase desalinha legenda e boca. Para gerar uma narração nova, apague o `cortes.json` antigo.
