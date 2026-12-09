"""Shared helpers: read the caption lines of a video and turn them into what the voice should say."""
import json, re
from pathlib import Path

PRONUNCIA = [  # longest first: "110%" before "10%"
    ("R$ 250 mil", "duzentos e cinquenta mil reais"), ("R$ 30", "trinta reais"),
    ("13,75%", "treze vírgula setenta e cinco por cento"), ("110%", "cento e dez por cento"),
    ("100%", "cem por cento"), ("90%", "noventa por cento"), ("85%", "oitenta e cinco por cento"),
    ("10%", "dez por cento"), ("~45", "uns quarenta e cinco"), ("1 minuto", "um minuto"),
    ("8 vezes", "oito vezes"), ("IPCA+", "IPCA mais"),
]


def load_chunks(W):
    html = (Path(W) / "versao1-html" / "index.original.html").read_text()
    block = html.split("const SCENES = [")[1].split("];")[0]
    return [(t, float(d)) for t, d in re.findall(r"\['((?:[^'\\]|\\.)*)',\s*([\d.]+)\]", block)]


def spoken(text, W=None):
    t = re.sub(r"<[^>]+>", "", text)
    t = re.sub(r"[\U0001F300-\U0001FAFF☀-➿️]", "", t)
    extra = Path(W) / "narracao" / "pronuncia.json" if W else None
    pairs = (json.loads(extra.read_text()) if extra and extra.exists() else []) + PRONUNCIA
    for a, b in pairs:
        t = t.replace(a, b)
    t = re.sub(r"\bIR\b", "Imposto de Renda", t)
    return t.replace("—", ",").strip().lstrip("…").strip()
