import re, subprocess, json, sys
# uso: python3 projetos/porquinho-base/narracao/montar.py <pasta do vídeo> narracao/<narração>.wav
# Recria versao1-html/index.html a partir de index.original.html (fontes embutidas + tempos da voz).
import os
W = sys.argv[1]; src = f"{W}/{sys.argv[2]}"
os.makedirs(f"{W}/narracao/falas", exist_ok=True)
LEAD, PAD = 0.12, 0.45
HOLD = 1.5  # the last scene stays on screen this long after the last word, so the video doesn't end abruptly
_blk = open(f"{W}/versao1-html/index.original.html").read().split("const SCENES = [")[1].split("];")[0]
N = len(re.findall(r"\['((?:[^'\\]|\\.)*)',\s*([\d.]+)\]", _blk))  # spoken lines in this video
log = subprocess.run(["ffmpeg","-hide_banner","-i",src,"-af","silencedetect=noise=-40dB:d=0.3","-f","null","-"],capture_output=True,text=True).stderr
starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+) \| silence_duration: ([\d.]+)", log) and [m[0] for m in re.findall(r"silence_end: ([\d.]+) \| silence_duration: ([\d.]+)", log)]]
durs = [float(m[1]) for m in re.findall(r"silence_end: ([\d.]+) \| silence_duration: ([\d.]+)", log)]
total = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",src]))
import numpy as np
_pcm = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",src,"-f","s16le","-ac","1","-ar","16000","-"],capture_output=True).stdout,np.int16).astype(float)
_fr = 160  # 10 ms frames
_lv = 20*np.log10(np.sqrt((_pcm[:len(_pcm)//_fr*_fr].reshape(-1,_fr)**2).mean(1))+1e-9)
def snap(t, reach=0.6):
    """Move a cut to the middle of the quietest stretch near t, so it never splits a word (a split word sounds like the voice glitching)."""
    i = int(t*100); lo, hi = max(0, i-int(reach*100)), min(len(_lv)-1, i+int(reach*100))
    sm = np.convolve(_lv, np.ones(8)/8, mode="same")  # 80 ms smoothing: prefer real pauses over a single quiet frame
    seg = sm[lo:hi+1] + np.abs(np.arange(lo, hi+1)-i)*0.02  # slight preference for staying close
    return (lo + int(np.argmin(seg)))/100
cortes = os.path.join(os.path.dirname(src), "cortes.json")
if os.path.exists(cortes):  # cut points chosen/checked by hand (see COMO-FAZER.md)
    cuts = [0.0] + [snap(c) for c in json.load(open(cortes))] + [total]
else:
    sil = [(s, e) for s, e, d in zip(starts, ends, durs) if d >= 0.8 and e < total - 0.05]
    assert len(sil) == N - 1, f"achei {len(sil)} pausas longas, preciso de {N - 1}: crie narracao/cortes.json"
    cuts = [0.0] + [(s + e) / 2 for s, e in sil] + [total]
# Gemini TTS ends every narration with a ~0.2 s noise burst: drop the last 0.25 s
cuts[-1] = total - 0.25
assert len(cuts) == N + 1, f"cortes.json tem {len(cuts) - 2} cortes, preciso de {N - 1}"
html_p = f"{W}/versao1-html/index.html"
css = "@font-face{font-family:'Archivo Black';src:url(fonts/archivo-black-latin-400-normal.woff2) format('woff2');}\n"
for w in [400,500,600,700,800,900]:
    css += f"@font-face{{font-family:'Montserrat';font-weight:{w};src:url(fonts/montserrat-latin-{w}-normal.woff2) format('woff2');}}\n"
html = open(f"{W}/versao1-html/index.original.html").read().replace("<style>", "<style>\n" + css, 1)
block = html.split("const SCENES = [")[1].split("];")[0]
segs = []; i = 0
def repl(m):
    global i
    a, b = cuts[i], cuts[i + 1]
    out = f"{W}/narracao/falas/s{i:02d}.wav"
    subprocess.run(["ffmpeg","-y","-loglevel","error","-ss",str(a),"-to",str(b),"-i",src,"-af",
      "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse",out],check=True)
    d = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",out]))
    slot = round(d + PAD + (HOLD if i == len(cuts) - 2 else 0), 2); segs.append((out, d, slot)); i += 1
    return f"['{m.group(1)}',{slot}]"
newblock = re.sub(r"\['((?:[^'\\]|\\.)*)',\s*([\d.]+)\]", repl, block)
open(html_p, "w").write(html.replace(block, newblock))
# audio track: each line starts LEAD seconds into its slot
t = 0; inputs = []; filt = []
for k, (f, d, slot) in enumerate(segs):
    inputs += ["-i", f]; filt.append(f"[{k}]adelay={int((t+LEAD)*1000)}:all=1[a{k}]"); t += slot
filt.append("".join(f"[a{k}]" for k in range(len(segs))) + f"amix=inputs={len(segs)}:normalize=0,apad=whole_dur={t}[out]")
subprocess.run(["ffmpeg","-y","-loglevel","error",*inputs,"-filter_complex",";".join(filt),"-map","[out]","-ar","48000",f"{W}/narracao/trilha.wav"],check=True)
for k,(f,d,slot) in enumerate(segs): print(k, round(d,2), slot)
print("TOTAL", round(t,2))
