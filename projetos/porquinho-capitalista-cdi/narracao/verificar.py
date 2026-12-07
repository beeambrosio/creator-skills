# uso: python3 narracao/verificar.py <pasta do projeto> narracao/<narracao>.wav
# Corta o áudio nos pontos de narracao/cortes.json e pede ao Gemini (modelo de texto) para transcrever
# cada pedaço: cada linha deve conter exatamente uma frase do roteiro.
import base64, json, subprocess, sys, tempfile, urllib.request
W, rel = sys.argv[1], sys.argv[2]; src = f"{W}/{rel}"
total = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",src]))
cuts = [0] + json.load(open(f"{W}/narracao/cortes.json")) + [total]
parts = []; tmp = tempfile.mkdtemp()
for i in range(len(cuts) - 1):
    out = f"{tmp}/seg{i:02d}.mp3"
    subprocess.run(["ffmpeg","-y","-loglevel","error","-ss",str(cuts[i]),"-to",str(cuts[i+1]),"-i",src,"-b:a","64k",out], check=True)
    parts += [{"text": f"Áudio {i}:"}, {"inline_data": {"mime_type": "audio/mp3", "data": base64.b64encode(open(out,"rb").read()).decode()}}]
parts.append({"text": "Transcreva literalmente cada áudio acima, inclusive palavras cortadas pela metade. Responda só JSON: [{\"i\":0,\"texto\":\"...\"}, ...]"})
body = {"contents": [{"parts": parts}], "generationConfig": {"responseMimeType": "application/json", "temperature": 0}}
import os, time, urllib.error
r = None
for model in ["gemini-3.8-flash", "gemini-3.5-flash", "gemini-2.5-flash"]:  # tries the next one when busy
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
          data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "proxy-injected")})
    for tentativa in range(2):
        try:
            r = json.load(urllib.request.urlopen(req, timeout=300)); break
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 503): raise
            print(f"{model}: erro {e.code}, tentando de novo...", file=sys.stderr); time.sleep(8)
    if r: print(f"(transcrito com {model})"); break
if not r: sys.exit("ERRO: nenhum modelo de texto do Gemini respondeu; tente mais tarde.")
for x in json.loads(r["candidates"][0]["content"]["parts"][0]["text"]):
    print(f"{x['i']:2d} [{cuts[x['i']]:6.2f}-{cuts[x['i']+1]:6.2f}] {x['texto']}")
