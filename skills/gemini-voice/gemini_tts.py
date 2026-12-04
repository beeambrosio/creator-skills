#!/usr/bin/env python3
"""Gemini text-to-speech: pick a voice, steer speed/tone/emotion/pauses,
pt-BR or English, keep the same voice across runs (presets), export WAV/MP3.

Only the Python standard library is needed; MP3 export needs ffmpeg.

Key: GEMINI_API_KEY in the environment. In a Claude cloud session the network
proxy injects the real key, so any placeholder value works there.
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import re
import shutil
import subprocess
import sys
import time
import unicodedata
import urllib.error
import urllib.request
import wave
from pathlib import Path

API = "https://generativelanguage.googleapis.com/v1beta"
DEFAULT_MODEL = "gemini-3.8-flash-tts"
PRESETS_FILE = Path(os.environ.get("GEMINI_VOICE_PRESETS",
                                   Path.home() / ".creator-skills" / "voice-presets.json"))
OUT_DIR = Path(os.environ.get("GEMINI_VOICE_OUT", "audios"))

# Prebuilt voices and their character, as Google describes them.
VOICES = {
    "Zephyr": "brilhante", "Puck": "animada", "Charon": "informativa",
    "Kore": "firme", "Fenrir": "empolgada", "Leda": "jovem",
    "Orus": "firme", "Aoede": "leve", "Callirrhoe": "tranquila",
    "Autonoe": "brilhante", "Enceladus": "sussurrada", "Iapetus": "clara",
    "Umbriel": "tranquila", "Algieba": "suave", "Despina": "suave",
    "Erinome": "clara", "Algenib": "rouca", "Rasalgethi": "informativa",
    "Laomedeia": "animada", "Achernar": "macia", "Alnilam": "firme",
    "Schedar": "equilibrada", "Gacrux": "madura", "Pulcherrima": "direta",
    "Achird": "amigável", "Zubenelgenubi": "casual", "Vindemiatrix": "gentil",
    "Sadachbia": "viva", "Sadaltager": "sábia", "Sulafat": "calorosa",
}

LANGS = {
    "pt-BR": "em português do Brasil, com sotaque brasileiro natural",
    "en-US": "in American English",
    "en-GB": "in British English",
}
SPEEDS = {
    "muito-lento": "muito devagar", "lento": "devagar", "normal": "em ritmo natural",
    "rapido": "um pouco mais rápido que o normal", "muito-rapido": "bem rápido",
}


def build_prompt(text: str, lang: str, speed: str, emotion: str, tone: str, style: str) -> str:
    # Pause markers the user can type: [pausa] and [pausa longa].
    text = re.sub(r"\[pausa longa\]", "... ... ", text, flags=re.I)
    text = re.sub(r"\[pausa\]", "... ", text, flags=re.I)
    parts = [f"Leia o texto {LANGS.get(lang, lang)}", SPEEDS.get(speed, speed)]
    if emotion:
        parts.append(f"com emoção: {emotion}")
    if tone:
        parts.append(f"com entonação {tone}")
    if style:
        parts.append(style)
    parts.append("respeitando as pausas marcadas com reticências")
    return ", ".join(parts) + ". Leia apenas o texto abaixo, sem acrescentar nada.\n\n" + text


def synthesize(prompt: str, voice: str, model: str, retries: int = 3) -> tuple[bytes, int]:
    body = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}},
        },
    }
    key = os.environ.get("GEMINI_API_KEY", "proxy-injected")
    req = urllib.request.Request(
        f"{API}/models/{model}:generateContent",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "x-goog-api-key": key},
    )
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                data = json.load(r)
            break
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:600]
            if e.code in (429, 500, 503) and attempt < retries - 1:
                time.sleep(5 * (attempt + 1))
                continue
            sys.exit(f"ERRO {e.code} da API do Gemini: {msg}")
    part = data["candidates"][0]["content"]["parts"][0]["inlineData"]
    rate = int(re.search(r"rate=(\d+)", part.get("mimeType", "")).group(1)) if "rate=" in part.get("mimeType", "") else 24000
    return base64.b64decode(part["data"]), rate


def save(pcm: bytes, rate: int, out: Path, fmt: str) -> list[Path]:
    out.parent.mkdir(parents=True, exist_ok=True)
    wav = out.parent / (out.name + ".wav")
    with wave.open(str(wav), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(pcm)
    files = [wav]
    if fmt in ("mp3", "both"):
        if not shutil.which("ffmpeg"):
            sys.exit("ERRO: para MP3 instale o ffmpeg (Mac: brew install ffmpeg).")
        mp3 = out.parent / (out.name + ".mp3")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav),
                        "-codec:a", "libmp3lame", "-b:a", "192k", str(mp3)], check=True)
        files.append(mp3)
        if fmt == "mp3":
            wav.unlink()
            files = [mp3]
    return files


def load_presets() -> dict:
    return json.loads(PRESETS_FILE.read_text()) if PRESETS_FILE.exists() else {}


def slug(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:40] or "audio"


def cmd_voices(_):
    for name, desc in VOICES.items():
        print(f"{name:15} {desc}")


def cmd_presets(_):
    p = load_presets()
    if not p:
        print(f"Nenhum preset salvo ainda ({PRESETS_FILE}).")
    for name, cfg in p.items():
        print(f"{name}: {json.dumps(cfg, ensure_ascii=False)}")


def resolve(args) -> dict:
    cfg = {"voice": "Kore", "lang": "pt-BR", "speed": "normal", "emotion": "",
           "tone": "", "style": "", "model": DEFAULT_MODEL}
    if args.preset:
        presets = load_presets()
        if args.preset not in presets:
            sys.exit(f"ERRO: preset '{args.preset}' não existe. Veja: gemini_tts.py presets")
        cfg.update(presets[args.preset])
    for k in cfg:
        v = getattr(args, k, None)
        if v:
            cfg[k] = v
    if cfg["voice"] not in VOICES:
        sys.exit(f"ERRO: voz '{cfg['voice']}' não existe. Veja: gemini_tts.py voices")
    return cfg


def read_text(args) -> str:
    if args.file:
        return Path(args.file).read_text()
    if args.text:
        return args.text
    sys.exit("ERRO: passe --text \"...\" ou --file roteiro.txt")


def cmd_say(args):
    cfg = resolve(args)
    text = read_text(args)
    if args.save_preset:
        presets = load_presets()
        presets[args.save_preset] = {k: v for k, v in cfg.items() if v}
        PRESETS_FILE.parent.mkdir(parents=True, exist_ok=True)
        PRESETS_FILE.write_text(json.dumps(presets, ensure_ascii=False, indent=2))
        print(f"Preset '{args.save_preset}' salvo em {PRESETS_FILE}")
    prompt = build_prompt(text, cfg["lang"], cfg["speed"], cfg["emotion"], cfg["tone"], cfg["style"])
    pcm, rate = synthesize(prompt, cfg["voice"], cfg["model"])
    name = args.out or f"{time.strftime('%Y%m%d-%H%M%S')}-{cfg['voice']}-{slug(text)}"
    for f in save(pcm, rate, OUT_DIR / name, args.format):
        print(f)


def cmd_compare(args):
    text = read_text(args)
    voices = args.voices or ["Kore", "Puck", "Charon", "Aoede", "Achird", "Sulafat"]
    for v in voices:
        args.voice = v
        cfg = resolve(args)
        prompt = build_prompt(text, cfg["lang"], cfg["speed"], cfg["emotion"], cfg["tone"], cfg["style"])
        pcm, rate = synthesize(prompt, v, cfg["model"])
        for f in save(pcm, rate, OUT_DIR / "comparar" / f"{v}-{slug(text)}", args.format):
            print(f"{v:15} {VOICES[v]:12} {f}")


def main():
    ap = argparse.ArgumentParser(description="Vozes com o Gemini (texto para fala).")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("voices", help="lista as vozes").set_defaults(fn=cmd_voices)
    sub.add_parser("presets", help="lista os presets salvos").set_defaults(fn=cmd_presets)

    def common(p):
        p.add_argument("--text")
        p.add_argument("--file")
        p.add_argument("--preset", help="usa uma voz salva")
        p.add_argument("--lang", choices=list(LANGS))
        p.add_argument("--speed", help="muito-lento, lento, normal, rapido, muito-rapido ou livre")
        p.add_argument("--emotion", help="ex.: alegre, séria, empolgada, triste, misteriosa")
        p.add_argument("--tone", help="ex.: conversacional, de locutor, sussurrada")
        p.add_argument("--style", help="instrução livre extra")
        p.add_argument("--model")
        p.add_argument("--format", choices=["wav", "mp3", "both"], default="both")

    s = sub.add_parser("say", help="gera um áudio")
    common(s)
    s.add_argument("--voice")
    s.add_argument("--out", help="nome do arquivo (sem extensão)")
    s.add_argument("--save-preset", help="salva essa configuração com um nome")
    s.set_defaults(fn=cmd_say)

    c = sub.add_parser("compare", help="mesmo texto em várias vozes")
    common(c)
    c.add_argument("--voices", nargs="+")
    c.set_defaults(fn=cmd_compare, voice=None)

    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
