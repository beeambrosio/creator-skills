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
