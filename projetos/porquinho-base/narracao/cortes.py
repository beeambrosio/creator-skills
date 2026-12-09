# uso: python3 projetos/porquinho-base/narracao/cortes.py <pasta do vídeo> narracao/<narração>.wav
# Escolhe os pontos de corte entre as falas comparando o tamanho de cada frase com as pausas do áudio.
# Grava narracao/cortes.json. Confira depois com verificar.py.
import json, re, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from falas import load_chunks, spoken

W, rel = sys.argv[1], sys.argv[2]; src = f"{W}/{rel}"
log = subprocess.run(["ffmpeg","-hide_banner","-i",src,"-af","silencedetect=noise=-38dB:d=0.12","-f","null","-"],capture_output=True,text=True).stderr
S = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
E = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
total = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",src]))
cands = [((s+e)/2, e-s) for s, e in zip(S, E) if s > 0.3 and e < total-0.1]
L = [len(re.sub(r"[^\w]", "", spoken(t, W))) for t, _ in load_chunks(W)]
n = len(L); tot = sum(L); m = len(cands)
exp = [total * sum(L[:k+1]) / tot for k in range(n-1)]
cost = lambda k, j: (cands[j][0]-exp[k])**2 / 4 - 3*cands[j][1]
INF = 1e18; dp = [[INF]*m for _ in range(n-1)]; bk = [[-1]*m for _ in range(n-1)]
for j in range(m): dp[0][j] = cost(0, j)
for k in range(1, n-1):
    best, bj = INF, -1
    for j in range(m):
        if j > 0 and dp[k-1][j-1] < best: best, bj = dp[k-1][j-1], j-1
        if bj >= 0: dp[k][j] = best + cost(k, j); bk[k][j] = bj
j = min(range(m), key=lambda j: dp[n-2][j]); cuts = []
for k in range(n-2, -1, -1): cuts.append(cands[j]); j = bk[k][j]
cuts.reverse()
for k, (e, (pos, d)) in enumerate(zip(exp, cuts)): print(f"{k:2d} esperado {e:5.1f}  corte {pos:5.2f}  pausa {d:.2f}")
json.dump([round(c[0], 3) for c in cuts], open(f"{W}/narracao/cortes.json", "w"))
