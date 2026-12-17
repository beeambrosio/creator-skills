"""Atalho pra cenas comuns: um objeto principal que entra primeiro e dois selos (pílulas) que entram
no 2º e no 3º trecho da fala. O objeto fica do lado oposto ao porquinho."""


def std_draw(prop, main, top=None, bottom=None, x=800, wobble=True, main_scale=1.0):
    y = "1000+Math.sin(t*2)*8" if wobble else "1000"
    js = f"  if(s.prop==='{prop}'){{\n    tr('{main}',{x},{y},{main_scale}*pin(0.2));\n"
    if top:
        js += f"    tr('{top}',{x},720,pin(c1));\n"
    if bottom:
        js += f"    tr('{bottom}',{x},1320,pin(c2));\n"
    return js + "  }\n"


def bar(id_, label, value, h, fill, stroke, w=150, lfs=30):
    """A bar standing on y=0 that grows upward to height h; animate it with growbar(id, x, base, k, h) in DRAW."""
    from molde import FT, FM
    return (f'<g id="{id_}"><rect id="{id_}R" x="{-w/2}" y="{-h}" width="{w}" height="{h}" rx="18" fill="{fill}" stroke="{stroke}" stroke-width="5"/>'
            f'<text id="{id_}V" x="0" y="{-h-40}" text-anchor="middle" dominant-baseline="central" {FT} font-size="40" fill="#3b2a22" '
            f'stroke="#fff" stroke-width="8" paint-order="stroke">{value}</text>'
            f'<text x="0" y="40" text-anchor="middle" dominant-baseline="central" {FM} font-size="{lfs}" fill="#3b2a22">{label}</text></g>')


GROWBAR_JS = r"""
  function growbar(id,x,base,k,h){ const hh=Math.max(h*k,1);
    $(id).setAttribute('transform',`translate(${x},${base})`); $(id).setAttribute('opacity',k>0.02?1:0);
    $(id+'R').setAttribute('y',-hh); $(id+'R').setAttribute('height',hh); $(id+'V').setAttribute('y',-hh-40); }
"""


def bigtxt(id_, txt, fs, col="#3b2a22", y=0):
    from molde import FT
    return (f'<g id="{id_}"><text x="0" y="{y}" text-anchor="middle" dominant-baseline="central" {FT} font-size="{fs}" fill="{col}" '
            f'stroke="#fff" stroke-width="10" paint-order="stroke">{txt}</text></g>')


def warn(id_):
    from molde import FT
    return (f'<g id="{id_}" filter="url(#soft)"><path d="M0 -130 L145 120 L-145 120 Z" fill="#f4c430" stroke="#b47f0b" stroke-width="10" stroke-linejoin="round"/>'
            f'<text x="0" y="38" text-anchor="middle" dominant-baseline="central" {FT} font-size="130" fill="#3b2a22">!</text></g>')


def calc(id_, l1, l2, l3="", fs=76, w=460, h=380):
    """A white card with a small label, a big line and a green result line."""
    from molde import FT, FM, card
    inner = (f'<text x="0" y="-110" text-anchor="middle" dominant-baseline="central" {FM} font-size="34" fill="#7a6a5e">{l1}</text>'
             f'<text x="0" y="0" text-anchor="middle" dominant-baseline="central" {FT} font-size="{fs}" fill="#3b2a22">{l2}</text>'
             f'<text x="0" y="110" text-anchor="middle" dominant-baseline="central" {FT} font-size="52" fill="#16a34a">{l3}</text>')
    return card(id_, inner, w, h)


def cofrinho(id_, body="#f4a3b4", dark="#d9748a", label="", lfs=40):
    """A piggy bank (cofrinho) seen from the side, about 360 x 280, centered on (0,0), with an optional label on its belly."""
    from molde import FT
    lab = (f'<text x="-10" y="30" text-anchor="middle" dominant-baseline="central" {FT} font-size="{lfs}" fill="#fff" '
           f'stroke="{dark}" stroke-width="6" paint-order="stroke">{label}</text>') if label else ""
    return (f'<g id="{id_}" filter="url(#soft)">'
            f'<rect x="-110" y="70" width="46" height="70" rx="16" fill="{dark}"/><rect x="50" y="70" width="46" height="70" rx="16" fill="{dark}"/>'
            f'<path d="M-150 -20 q-50 -20 -40 30" stroke="{dark}" stroke-width="12" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="-10" cy="10" rx="160" ry="120" fill="{body}" stroke="{dark}" stroke-width="7"/>'
            f'<path d="M60 -95 L95 -160 L120 -85 Z" fill="{body}" stroke="{dark}" stroke-width="7" stroke-linejoin="round"/>'
            f'<ellipse cx="150" cy="15" rx="34" ry="42" fill="{dark}"/><circle cx="143" cy="2" r="7" fill="#7a3046"/><circle cx="143" cy="28" r="7" fill="#7a3046"/>'
            f'<circle cx="95" cy="-30" r="11" fill="#3b2a22"/>'
            f'<rect x="-60" y="-112" width="80" height="14" rx="7" fill="#7a3046"/>{lab}</g>')
