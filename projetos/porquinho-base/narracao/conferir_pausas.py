"""Procura sons estranhos (ex.: "huuum") nas pausas da narração: trechos de 0,3 s ou mais
com som acima de -40 dB onde o transcritor não ouviu nenhuma palavra.
uso: python3 conferir_pausas.py <arquivo.wav> [...]   (sai com erro se achar algum)"""
import sys, subprocess
import numpy as np
from faster_whisper import WhisperModel

SR, FR = 16000, 0.05
model = WhisperModel("medium", device="cpu", compute_type="int8")
ruim_total = 0
for f in sys.argv[1:]:
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"],
                                     capture_output=True).stdout, dtype=np.float32)
    segs, _ = model.transcribe(a, language="pt", word_timestamps=True)
    fala = np.zeros(int(len(a) / SR / FR) + 1, bool)
    for s in segs:
        for w in s.words:  # palavra + uma folga de 0,15 s de cada lado
            fala[max(0, int((w.start - 0.15) / FR)):int((w.end + 0.15) / FR) + 1] = True
    n = int(FR * SR)
    db = np.array([20 * np.log10(np.sqrt(np.mean(a[i:i + n] ** 2)) + 1e-9) for i in range(0, len(a) - n, n)])
    som = (db > -40) & ~fala[:len(db)]
    achados, i = [], 0
    while i < len(som):
        if som[i]:
            j = i
            while j < len(som) and som[j]: j += 1
            if (j - i) * FR >= 0.3: achados.append(f"{i*FR:.1f}-{j*FR:.1f}s ({db[i:j].max():.0f} dB)")
            i = j
        else: i += 1
    print(f, "OK" if not achados else "SOM NAS PAUSAS: " + ", ".join(achados))
    ruim_total += len(achados)
sys.exit(1 if ruim_total else 0)
