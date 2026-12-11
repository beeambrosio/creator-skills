"""Molde dos vídeos do Porquinho Capitalista.

Cada vídeo novo tem um `cenas.py` com SCENES (JS), PROPS (SVG) e DRAW (JS). Este molde pega a página do
vídeo da Selic (porquinho, poses, boca, legendas, partículas), troca as cenas e injeta os objetos novos.

    python3 projetos/<video>/cenas.py   ->  projetos/<video>/versao1-html/index.original.html
"""
import re, shutil
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / "porquinho-capitalista-selic" / "versao1-html" / "index.original.html"
FT = 'font-family="Archivo Black"'
FM = 'font-family="Montserrat" font-weight="800"'


def base_html() -> str:
    return BASE.read_text()


def bank(id_: str, flag: bool = False) -> str:
    """The bank building from the Selic reel, under a new id (flag=True adds a Brazilian flag: government)."""
    g = re.search(r'<g id="bank" filter="url\(#soft\)">.*?\n    </g>', base_html(), re.S).group(0)
    g = g.replace('id="bank"', f'id="{id_}"')
    if flag:
        f = ('<g transform="translate(0,-330)"><rect x="-4" y="0" width="8" height="80" fill="#5b4a42"/>'
             '<rect x="4" y="0" width="110" height="74" rx="6" fill="#16a34a"/>'
             '<path d="M59 8 L106 37 L59 66 L12 37Z" fill="#f4c430"/><circle cx="59" cy="37" r="17" fill="#1d4ed8"/></g>')
        g = g.replace("\n    </g>", "\n" + f + "\n    </g>")
    return g


def pill(id_, txt, w, fill="url(#gWhiteCard)", col="#3b2a22", fs=44, stroke="#d9c3a0"):
    # grow to fit the text (Archivo Black is ~0.6 em per character; emoji ~1.1 em)
    emo = sum(1 for ch in txt if ord(ch) > 0x2000)
    w = max(w, (len(txt) - emo) * fs * 0.6 + emo * fs * 1.1 + 70)
    return (f'<g id="{id_}" filter="url(#softS)"><rect x="{-w/2}" y="-46" width="{w}" height="92" rx="46" fill="{fill}" stroke="{stroke}" stroke-width="3"/>'
            f'<text x="0" y="2" text-anchor="middle" dominant-baseline="central" {FT} font-size="{fs}" fill="{col}">{txt}</text></g>')


def coin(id_, r=40):
    return (f'<g id="{id_}"><circle r="{r}" fill="url(#gGold)" stroke="#b47f0b" stroke-width="4"/>'
            f'<text x="0" y="2" text-anchor="middle" dominant-baseline="central" {FT} font-size="{r}" fill="#8a5d06">$</text></g>')


def shield(id_, l1, l2, l3):
    return (f'<g id="{id_}" filter="url(#soft)">'
            '<path d="M0 -150 L130 -105 L130 0 Q130 105 0 160 Q-130 105 -130 0 L-130 -105 Z" fill="url(#gGreen)" stroke="#16a34a" stroke-width="6" stroke-linejoin="round"/>'
            f'<text x="0" y="-40" text-anchor="middle" dominant-baseline="central" {FT} font-size="58" fill="#fff">{l1}</text>'
            f'<text x="0" y="30" text-anchor="middle" dominant-baseline="central" {FM} font-size="30" fill="#fff">{l2}</text>'
            f'<text x="0" y="78" text-anchor="middle" dominant-baseline="central" {FT} font-size="36" fill="#fff">{l3}</text></g>')


def card(id_, inner, w=480, h=440):
    return (f'<g id="{id_}" filter="url(#soft)"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="32" fill="url(#gWhiteCard)"/>'
            f'{inner}</g>')


HELPERS = r"""
function chunkStart(s,k){ const n=s.chunks.length; let a=0; for(let i=0;i<Math.min(k,n-1);i++) a+=s.chunks[i][1]; return k<n ? a : a+0.7*(k-n+1); } // scenes cut down to fewer lines (short versions): later items pop in one after another
function tr(id,x,y,sc=1,rot=0){ $(id).setAttribute('transform',`translate(${x},${y}) rotate(${rot}) scale(${sc})`); }
"""


def build(scenes_js: str, props_svg: str, draw_js: str, prop_ids: list[str], out: Path) -> None:
    h = base_html()
    # the thumbs-up hand is so small on screen that it reads as a raised middle finger: use open arms instead
    scenes_js = scenes_js.replace("pose:'thumb'", "pose:'open'")
    h = re.sub(r"const SCENES = \[.*?\n\];", lambda m: scenes_js.strip(), h, count=1, flags=re.S)
    idx = h.index('<g id="particles"></g>')
    close = h.rindex("</g>", 0, idx)  # end of propsBack
    h = h[:close] + props_svg + "\n" + h[close:]
    js = (HELPERS + "function drawExtra(s,lt,t,pin,fadeOut){\n"
          f"  {json_list(prop_ids)}.forEach(id=>$(id).setAttribute('opacity',0));\n"
          f"  if(!s.prop || !{json_list(prop_ids)}.includes(s.prop)) return;\n"
          "  $(s.prop).setAttribute('opacity',fadeOut);\n"
          "  const c1=chunkStart(s,1), c2=chunkStart(s,2);\n" + draw_js + "\n}\n")
    h = h.replace("let lastCap='',lastHead='';", js + "\nlet lastCap='',lastHead='';", 1)
    h = h.replace("  // particles\n", "  drawExtra(s,lt,t,pin,fadeOut);\n  // particles\n", 1)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(h)
    # fonts + renderer next to the page; index.html (with fonts) for previews, montar.py rewrites it later
    src = BASE.parent
    if not (out.parent / "fonts").exists():
        shutil.copytree(src / "fonts", out.parent / "fonts")
    shutil.copy(src / "render.js", out.parent / "render.js")
    css = "@font-face{font-family:'Archivo Black';src:url(fonts/archivo-black-latin-400-normal.woff2) format('woff2');}\n"
    for w in [400, 500, 600, 700, 800, 900]:
        css += f"@font-face{{font-family:'Montserrat';font-weight:{w};src:url(fonts/montserrat-latin-{w}-normal.woff2) format('woff2');}}\n"
    (out.parent / "index.html").write_text(h.replace("<style>", "<style>\n" + css, 1))
    print("ok", out, len(h))


def json_list(xs):
    return "[" + ",".join(f"'{x}'" for x in xs) + "]"
