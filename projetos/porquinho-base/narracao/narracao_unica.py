# uso: python3 projetos/porquinho-base/narracao/narracao_unica.py <pasta do vídeo> [modelo] [voz]
# Gera a narração inteira numa só chamada (o plano grátis do Gemini dá 10 por dia em cada modelo).
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[2] / "skills" / "gemini-voice")]
import gemini_tts as g
from falas import load_chunks, spoken

W = sys.argv[1]; model = sys.argv[2] if len(sys.argv) > 2 else "gemini-3.8-flash-tts"
voice = sys.argv[3] if len(sys.argv) > 3 else "Puck"
lines = [spoken(t, W) for t, _ in load_chunks(W)]
prompt = g.build_prompt("\n[pausa longa]\n".join(lines), "pt-BR", "normal",
    "simpático, carismático e confiante, como um apresentador animado explicando finanças", "conversacional",
    "voz de um personagem de desenho animado, um porquinho empresário de terno, amigável e inteligente; faça uma pausa clara de um segundo em cada pausa longa")
pcm, rate = g.synthesize(prompt, voice, model)
print(g.save(pcm, rate, Path(W) / "narracao" / f"narracao-{model}", "both"))
