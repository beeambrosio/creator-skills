# uso: python3 narracao/cortes.py <pasta do projeto> <pasta do projeto>/narracao/<narracao>.wav
# Escolhe os 20 pontos de corte comparando o tamanho de cada frase com as pausas do áudio; grava narracao/cortes.json.
import re, subprocess, sys, json
W, src = sys.argv[1], sys.argv[2]
log = subprocess.run(["ffmpeg","-hide_banner","-i",src,"-af","silencedetect=noise=-38dB:d=0.12","-f","null","-"],capture_output=True,text=True).stderr
S = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
E = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
total = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",src]))
cands = [((s+e)/2, e-s) for s,e in zip(S,E) if s > 0.3 and e < total-0.1]
html = open(f"{W}/versao1-html/index.original.html").read()
chunks = re.findall(r"\['((?:[^'\\]|\\.)*)',\s*([\d.]+)\]", html.split("const SCENES = [")[1].split("];")[0])
def spoken(t):
    t = re.sub(r"<[^>]+>", "", t); t = re.sub(r"[\U0001F300-\U0001FAFF☀-➿️]", "", t)
    for a, b in [("R$ 250 mil", "duzentos e cinquenta mil reais"), ("110%", "cento e dez por cento"), ("100%", "cem por cento"),
                 ("10%", "dez por cento"), ("13,75%", "treze vírgula setenta e cinco por cento"), ("~45", "uns quarenta e cinco")]:
        t = t.replace(a, b)
    return t
L = [len(re.sub(r"[^\w]", "", spoken(c[0]))) for c in chunks]
n = len(L); tot = sum(L)
# expected cumulative boundary positions
exp = [total * sum(L[:k+1]) / tot for k in range(n-1)]
# DP: pick n-1 increasing candidates; cost = (pos-exp)^2 - bonus*duration
m = len(cands); INF = 1e18
dp = [[INF]*m for _ in range(n-1)]; bk = [[-1]*m for _ in range(n-1)]
cost = lambda k, j: (cands[j][0]-exp[k])**2 / 4 - 3*cands[j][1]
for j in range(m): dp[0][j] = cost(0, j)
for k in range(1, n-1):
    best, bj = INF, -1
    for j in range(m):
        if j > 0 and dp[k-1][j-1] < best: best, bj = dp[k-1][j-1], j-1
        if bj >= 0: dp[k][j] = best + cost(k, j); bk[k][j] = bj
j = min(range(m), key=lambda j: dp[n-2][j]); cuts = []
for k in range(n-2, -1, -1): cuts.append(cands[j]); j = bk[k][j]
cuts.reverse()
for k,(c,(pos,d)) in enumerate(zip(exp, cuts)): print(f"{k:2d} esperado {c:5.1f}  corte {pos:5.2f}  silêncio {d:.2f}")
json.dump([c[0] for c in cuts], open(f"{W}/narracao/cortes.json","w"))
