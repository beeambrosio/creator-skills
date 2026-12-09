# uso: python3 projetos/porquinho-base/narracao/alinhar.py <pasta do vídeo> narracao/<narração>.wav [modelo whisper]
# Transcreve a narração aqui mesmo (faster-whisper, com o tempo de cada palavra), alinha as palavras com o
# roteiro e grava narracao/cortes.json com o ponto de corte entre cada fala. Não usa a cota do Gemini.
# Mostra, para cada fala, o que o Whisper ouviu: confira antes de renderizar.
import difflib, json, re, subprocess, sys, unicodedata
import numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from falas import load_chunks, spoken
from faster_whisper import WhisperModel

W, rel = sys.argv[1], sys.argv[2]; src = f"{W}/{rel}"
size = sys.argv[3] if len(sys.argv) > 3 else "small"

from num2words import num2words

def norm(w):
    w = unicodedata.normalize("NFKD", w.lower()).encode("ascii", "ignore").decode()
    w = re.sub(r"[^a-z0-9]", "", w)
    return {"pra": "para", "pro": "para"}.get(w, w)  # "pro" ~ "para o": close enough to align

def expand(word):
    """Whisper writes numbers as digits ("85%", "$250"): spell them out so they line up with the script."""
    m = re.search(r"(\d+(?:[.,]\d+)?)(%?)", word)
    if not m:
        return [word]
    n = m.group(1).replace(".", "").replace(",", ".")
    words = num2words(float(n) if "." in n else int(n), lang="pt_BR").split()
    return words + (["por", "cento"] if m.group(2) else [])

lines = [spoken(t, W) for t, _ in load_chunks(W)]
script = []  # (word, line index)
for i, l in enumerate(lines):
    script += [(norm(w), i) for w in l.split() if norm(w)]

model = WhisperModel(size, device="cpu", compute_type="int8")
pcm = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
audio = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
segs, _ = model.transcribe(audio, language="pt", word_timestamps=True, vad_filter=False)
heard = [(norm(x), w.start, w.end, w.word.strip() if k == 0 else "")
         for s in segs for w in s.words for k, x in enumerate(expand(w.word.strip())) if norm(x)]

sm = difflib.SequenceMatcher(a=[w for w, _ in script], b=[h[0] for h in heard], autojunk=False)
match = {}  # script word index -> heard word index
for blk in sm.get_matching_blocks():
    for k in range(blk.size):
        match[blk.a + k] = blk.b + k

def time_of(si, end=True):
    """Time of script word si, from the nearest matched word (searching backwards for ends, forwards for starts)."""
    rng = range(si, -1, -1) if end else range(si, len(script))
    for j in rng:
        if j in match:
            h = heard[match[j]]; return h[2] if end else h[1]
    return None

cuts, n = [], len(lines)
last_of = [max(k for k, (_, li) in enumerate(script) if li == i) for i in range(n)]
for i in range(n - 1):
    e, s = time_of(last_of[i], True), time_of(last_of[i] + 1, False)
    cuts.append(round((e + s) / 2, 3))
json.dump(cuts, open(f"{W}/narracao/cortes.json", "w"))
bounds = [0] + cuts + [heard[-1][2] + 0.5]
for i in range(n):
    said = " ".join(h[3] for h in heard if h[3] and bounds[i] <= (h[1] + h[2]) / 2 < bounds[i + 1])
    ok = [norm(x) for w in said.split() for x in expand(w) if norm(x)] == [norm(w) for w in lines[i].split() if norm(w)]
    print(f"{i:2d} [{bounds[i]:6.2f}-{bounds[i+1]:6.2f}] {'OK ' if ok else '?? '} ouvi: {said}\n{'':22}roteiro: {lines[i]}")
