#!/bin/bash
# uso: bash projetos/porquinho-base/renderizar.sh <pasta do vídeo> <saida.mp4>
# Renderiza os quadros de versao1-html/index.html em 4 processos e junta com narracao/trilha.wav.
set -e
V=$(cd "$1" && pwd); OUT=$(realpath -m "$2")
cd "$V/versao1-html"; rm -rf ../frames
T=$(node -e "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://'+process.cwd()+'/index.html');console.log(await p.evaluate(()=>window.TOTAL_FRAMES));await b.close()})()")
step=$(( (T+3)/4 ))
for k in 0 1 2 3; do e=$(( (k+1)*step )); [ $e -gt $T ] && e=$T; node render.js ../frames $((k*step)) $e > /dev/null & done; wait
# a render process can die quietly (e.g. low memory): re-render any missing frame, one process, until all exist
for try in 1 2 3; do
  miss=$(python3 -c "
import os
m=[i for i in range($T) if not os.path.exists('../frames/%05d.jpg'%i)]
r=[]
for i in m:
    if r and r[-1][1]==i: r[-1][1]=i+1
    else: r.append([i,i+1])
print(' '.join(f'{a}:{b}' for a,b in r))")
  [ -z "$miss" ] && break
  echo "faltam quadros ($miss), refazendo (tentativa $try)" >&2
  for r in $miss; do node render.js ../frames ${r%:*} ${r#*:} > /dev/null; done
done
n=$(ls ../frames | wc -l); [ "$n" -eq "$T" ] || { echo "ERRO: só $n de $T quadros" >&2; exit 1; }
cd "$V"; ffmpeg -loglevel error -y -framerate 30 -i frames/%05d.jpg -i narracao/trilha.wav -c:v libx264 -crf 19 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT"
echo "$T quadros -> $OUT"
