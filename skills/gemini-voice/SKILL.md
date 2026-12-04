---
name: gemini-voice
description: Generate voiceovers with Gemini text-to-speech. Pick and compare voices, steer speed, intonation, emotion and pauses, Brazilian Portuguese or English, keep the same voice across takes with saved presets, export WAV and MP3. Trigger when the user asks to generate a voice, a voiceover, narration or audio from a text or script with Gemini.
---

# Gemini voice

The script is `gemini_tts.py`, next to this file. It reads `GEMINI_API_KEY` (in a Claude cloud
session a network secret for generativelanguage.googleapis.com, header `x-goog-api-key`, supplies it).
Audio goes to `./audios/` (or `$GEMINI_VOICE_OUT`); presets to `~/.creator-skills/voice-presets.json`.

```bash
S="${CLAUDE_SKILL_DIR}/gemini_tts.py"
python3 "$S" voices                                   # 30 voices + character
python3 "$S" compare --text "Olá, tudo bem?"          # same line in 6 voices (or --voices A B C)
python3 "$S" say --text "Oi! [pausa] Vamos lá." --voice Kore --lang pt-BR \
  --speed lento --emotion alegre --tone conversacional --format both
python3 "$S" say --file roteiro.txt --voice Kore --emotion calma --save-preset minha-voz
python3 "$S" say --file roteiro2.txt --preset minha-voz   # same voice and style again
```

- `--lang`: pt-BR, en-US, en-GB. `--speed`: muito-lento, lento, normal, rapido, muito-rapido (or free text).
- Pauses: type `[pausa]` or `[pausa longa]` inside the text.
- `--format`: wav, mp3 or both (MP3 needs ffmpeg).
- Same voice across takes: always reuse the same preset. The timbre stays; delivery varies a little per take, so generate 2-3 takes and keep the best.

After generating, send the files to the user so they can listen and download them.
