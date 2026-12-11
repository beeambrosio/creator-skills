"""Versão curta (15-20 s) de um vídeo pronto, reaproveitando a narração dele (não gasta voz do Gemini).

uso: python3 projetos/porquinho-base/curto.py <pasta do vídeo> <cenas> [falas a pular]
  <cenas>: números das cenas a manter, começando em 0, ex.: 0,3,5
  [falas a pular]: opcional, ex.: 5.0 tira a 1ª fala da cena 5
Cria <pasta do vídeo>-curto/ com a página e a narração; depois rode montar.py e renderizar.sh nela.
"""
import json, re, shutil, subprocess, sys, wave
from pathlib import Path

W = Path(sys.argv[1]).resolve()
keep = [int(x) for x in sys.argv[2].split(",")]
skip = {tuple(int(p) for p in x.split(".")) for x in sys.argv[3].split(",")} if len(sys.argv) > 3 else set()
OUT = W.parent / (W.name + "-curto")
(OUT / "narracao").mkdir(parents=True, exist_ok=True)
if (OUT / "versao1-html").exists():
    shutil.rmtree(OUT / "versao1-html")
shutil.copytree(W / "versao1-html", OUT / "versao1-html", ignore=shutil.ignore_patterns("index.html"))
html = (W / "versao1-html" / "index.original.html").read_text()
html = html.replace('function chunkStart(s,k){ let a=0; for(let i=0;i<k;i++) a+=s.chunks[i][1]; return a; }',
                    'function chunkStart(s,k){ const n=s.chunks.length; let a=0; for(let i=0;i<Math.min(k,n-1);i++) a+=s.chunks[i][1]; return k<n ? a : a+0.7*(k-n+1); } // scenes cut down to fewer lines (short versions): later items pop in one after another')  # same fix as molde.py, for pages built before it
block = html.split("const SCENES = [")[1].split("];")[0]
scenes = re.findall(r"\n  \{bg:.*?\]\]\},", block, re.S)
chunk_re = r"\['((?:[^'\\]|\\.)*)',\s*([\d.]+)\]"
# global line index of each (scene, chunk), to find the matching narration piece falas/sNN.wav
idx, n = {}, 0
for si, sc in enumerate(scenes):
    for ci, _ in enumerate(re.findall(chunk_re, sc)):
        idx[(si, ci)] = n; n += 1
new, pieces = [], []
for si in keep:
    sc = scenes[si]
    chunks = re.findall(r"\['(?:[^'\\]|\\.)*',\s*[\d.]+\]", sc)
    kept = [c for ci, c in enumerate(chunks) if (si, ci) not in skip]
    pieces += [idx[(si, ci)] for ci in range(len(chunks)) if (si, ci) not in skip]
    sc = re.sub(r"chunks:\[.*\]\]\}", "chunks:[" + ",".join(kept) + "]}", sc, flags=re.S)
    new.append(sc)
(OUT / "versao1-html" / "index.original.html").write_text(html.replace(block, "".join(new) + "\n"))
# narration: the chosen pieces with 0.9 s of silence between them (montar.py cuts in the middle of each silence)
gap, sr = 0.9, 24000
inputs, filt, t, cuts = [], [], 0.0, []
for k, p in enumerate(pieces):
    f = W / "narracao" / "falas" / f"s{p:02d}.wav"
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)]))
    inputs += ["-i", str(f)]
    filt.append(f"[{k}]aresample={sr},aformat=channel_layouts=mono,adelay={int(t*1000)}:all=1[a{k}]")
    t += d
    if k < len(pieces) - 1:
        cuts.append(round(t + gap / 2, 3))
    t += gap
filt.append("".join(f"[a{k}]" for k in range(len(pieces))) + f"amix=inputs={len(pieces)}:normalize=0,apad=whole_dur={t + 0.3}[out]")
src = OUT / "narracao" / "narracao-curta.wav"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(filt), "-map", "[out]", "-ar", str(sr), str(src)], check=True)
(OUT / "narracao" / "cortes.json").write_text(json.dumps(cuts))
print(OUT, len(pieces), "falas,", round(t, 1), "s de voz")
