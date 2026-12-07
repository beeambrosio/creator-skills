import re, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "skills" / "gemini-voice"))
import gemini_tts as g
# uso: python3 narracao/narracao_unica.py <pasta do projeto> <modelo>
W = sys.argv[1]; model = sys.argv[2]
html = open(f"{W}/versao1-html/index.original.html").read()
chunks = re.findall(r"\['((?:[^'\\]|\\.)*)',\s*([\d.]+)\]", html.split("const SCENES = [")[1].split("];")[0])
NUM = [("R$ 250 mil", "duzentos e cinquenta mil reais"), ("110%", "cento e dez por cento"),
       ("100%", "cem por cento"), ("10%", "dez por cento"), ("13,75%", "treze vírgula setenta e cinco por cento"),
       ("~45", "uns quarenta e cinco"), ("1 minuto", "um minuto"), ("8 vezes", "oito vezes")]
def spoken(t):
    t = re.sub(r"<[^>]+>", "", t); t = re.sub(r"[\U0001F300-\U0001FAFF\u2600-\u27BF\uFE0F]", "", t)
    for a, b in NUM: t = t.replace(a, b)
    return t.replace("—", ",").strip().lstrip("…").strip()
lines = [spoken(c[0]) for c in chunks]
text = "\n[pausa longa]\n".join(lines)
prompt = g.build_prompt(text, "pt-BR", "normal",
    "simpático, carismático e confiante, como um apresentador animado explicando finanças", "conversacional",
    "voz de um personagem de desenho animado, um porquinho empresário de terno, amigável e inteligente; faça uma pausa clara de um segundo em cada pausa longa")
pcm, rate = g.synthesize(prompt, "Puck", model)
print(g.save(pcm, rate, g.Path(f"{W}/narracao/narracao-{model}"), "both"))
