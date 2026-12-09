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


def bar(id_, label, value, h, fill, stroke, w=150):
    """A bar standing on y=0 that grows upward to height h; animate it with growbar(id, x, base, k, h) in DRAW."""
    from molde import FT, FM
    return (f'<g id="{id_}"><rect id="{id_}R" x="{-w/2}" y="{-h}" width="{w}" height="{h}" rx="18" fill="{fill}" stroke="{stroke}" stroke-width="5"/>'
            f'<text id="{id_}V" x="0" y="{-h-40}" text-anchor="middle" dominant-baseline="central" {FT} font-size="40" fill="#3b2a22" '
            f'stroke="#fff" stroke-width="8" paint-order="stroke">{value}</text>'
            f'<text x="0" y="40" text-anchor="middle" dominant-baseline="central" {FM} font-size="30" fill="#3b2a22">{label}</text></g>')


GROWBAR_JS = r"""
  function growbar(id,x,base,k,h){ const hh=Math.max(h*k,1);
    $(id).setAttribute('transform',`translate(${x},${base})`); $(id).setAttribute('opacity',k>0.02?1:0);
    $(id+'R').setAttribute('y',-hh); $(id+'R').setAttribute('height',hh); $(id+'V').setAttribute('y',-hh-40); }
"""


def bigtxt(id_, txt, fs, col="#3b2a22", y=0):
    from molde import FT
    return (f'<g id="{id_}"><text x="0" y="{y}" text-anchor="middle" dominant-baseline="central" {FT} font-size="{fs}" fill="{col}" '
            f'stroke="#fff" stroke-width="10" paint-order="stroke">{txt}</text></g>')
