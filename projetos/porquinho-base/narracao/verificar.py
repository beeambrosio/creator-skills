# uso: python3 projetos/porquinho-base/narracao/verificar.py <pasta do vídeo> narracao/<narração>.wav [de até]
# Corta nos pontos de narracao/cortes.json e transcreve cada pedaço, um por vez, com um modelo de texto do
# Gemini: cada linha tem de ser exatamente uma frase do roteiro. Com "de até", só esses pedaços.
import base64, json, os, subprocess, sys, tempfile, time, urllib.error, urllib.request
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from falas import load_chunks, spoken

W, rel = sys.argv[1], sys.argv[2]; src = f"{W}/{rel}"
total = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",src]))
cuts = [0] + json.load(open(f"{W}/narracao/cortes.json")) + [total]
lines = [spoken(t, W) for t, _ in load_chunks(W)]
a, b = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, len(cuts) - 2)
MODELS = ["gemini-3.5-flash", "gemini-2.5-flash", "gemini-3.8-flash"]
tmp = tempfile.mkdtemp()

def transcribe(path):
    body = {"contents": [{"parts": [{"inline_data": {"mime_type": "audio/mp3", "data": base64.b64encode(open(path, "rb").read()).decode()}},
            {"text": "Transcreva literalmente este áudio curto, inclusive palavras cortadas. Responda só o texto."}]}],
            "generationConfig": {"temperature": 0}}
    for model in MODELS:
        for _ in range(2):
            req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                  data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "proxy-injected")})
            try:
                r = json.load(urllib.request.urlopen(req, timeout=40))
                return r["candidates"][0]["content"]["parts"][0]["text"].strip()
            except urllib.error.HTTPError as e:
                if e.code == 404: break  # model gone: next one
                if e.code not in (429, 500, 503): raise
                time.sleep(5)
            except (TimeoutError, urllib.error.URLError):  # slow or dropped answer: try again
                time.sleep(3)
    return "(nenhum modelo respondeu)"

for i in range(a, b + 1):
    out = f"{tmp}/seg{i:02d}.mp3"
    subprocess.run(["ffmpeg","-y","-loglevel","error","-ss",str(cuts[i]),"-to",str(cuts[i+1]),"-i",src,"-b:a","64k",out], check=True)
    print(f"{i:2d} [{cuts[i]:6.2f}-{cuts[i+1]:6.2f}] ouvi:    {transcribe(out)}\n   {'':15} roteiro: {lines[i]}", flush=True)
