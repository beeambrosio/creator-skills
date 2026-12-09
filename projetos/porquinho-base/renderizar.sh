#!/bin/bash
# uso: bash projetos/porquinho-base/renderizar.sh <pasta do vídeo> <saida.mp4>
# Renderiza os quadros de versao1-html/index.html em 4 processos e junta com narracao/trilha.wav.
set -e
V=$(cd "$1" && pwd); OUT=$(realpath -m "$2")
cd "$V/versao1-html"; rm -rf ../frames
T=$(node -e "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://'+process.cwd()+'/index.html');console.log(await p.evaluate(()=>window.TOTAL_FRAMES));await b.close()})()")
step=$(( (T+3)/4 ))
for k in 0 1 2 3; do e=$(( (k+1)*step )); [ $e -gt $T ] && e=$T; node render.js ../frames $((k*step)) $e > /dev/null & done; wait
cd "$V"; ffmpeg -loglevel error -y -framerate 30 -i frames/%05d.jpg -i narracao/trilha.wav -c:v libx264 -crf 19 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT"
echo "$T quadros -> $OUT"
