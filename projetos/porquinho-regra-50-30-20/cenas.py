# Gera versao1-html/index.original.html deste vídeo a partir do molde (projetos/porquinho-base/molde.py).
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "porquinho-base"))
from molde import FT, FM, build, card, pill
from simples import std_draw, calc, bar, GROWBAR_JS

SCENES = r"""const SCENES = [
  {bg:'b1', head:'REGRA 50-30-20', sub:'', big:'', pose:'point', prop:null, pig:{x:540,y:1380,s:1.5},
   chunks:[['Divide seu salário em <b>3 partes</b>.',2],['É a regra <b>50-30-20</b>,',1.8],['e ela organiza sua vida financeira. 🐷',2.4]]},
  {bg:'b2', head:'50% ESSENCIAL', sub:'', big:'', pose:'present', prop:'h2', pig:{x:300,y:1390,s:1.25},
   chunks:[['<b>50%</b> vai pro que é <b>essencial</b>:',2],['aluguel, mercado, contas, transporte.',2.6],['O que você não pode deixar de pagar.',2.2]]},
  {bg:'b3', head:'30% DESEJOS', sub:'', big:'', pose:'point', prop:'h3', pig:{x:780,y:1390,s:1.2},
   chunks:[['<b>30%</b> é pros seus <b>desejos</b>:',2],['lazer, delivery, roupa nova, viagem.',2.6],['Sim, aproveitar a vida faz parte! 🎉',2.2]]},
  {bg:'b5', head:'20% FUTURO', sub:'', big:'', pose:'present', prop:'h4', pig:{x:300,y:1390,s:1.25},
   chunks:[['E <b>20%</b> vai pro seu <b>futuro</b>:',2],['reserva de emergência, investimentos,',2.4],['ou quitar dívidas.',1.6]]},
  {bg:'b2', head:'EXEMPLO', sub:'salário de R$ 3 mil', big:'', pose:'point', prop:'h5', pig:{x:780,y:1390,s:1.2},
   chunks:[['Ganha <b>R$ 3 mil</b>?',1.6],['R$ 1.500 pro essencial, R$ 900 pros desejos',3],['e <b>R$ 600</b> pro futuro.',1.8]]},
  {bg:'b1', head:'NÃO FECHOU?', sub:'ajusta, mas sempre', big:'GUARDA', pose:'open', prop:'p7', pig:{x:540,y:1400,s:1.22},
   chunks:[['Se o essencial passa de 50%, tudo bem:',2.2],['ajusta os desejos, mas tenta <b>guardar algo todo mês</b>.',3],['Me segue pra mais dicas! 🐷',2]]},
];"""

def donut(id_, hi):
    # three arcs (pathLength 100): 50 / 30 / 20; the highlighted one is solid, the others faded
    segs = [("50%", 50, 0, "url(#gRed)"), ("30%", 30, 50, "url(#gGold)"), ("20%", 20, 80, "url(#gGreen)")]
    g = f'<g id="{id_}" filter="url(#soft)"><circle r="150" fill="none" stroke="#f1e4cf" stroke-width="90"/>'
    for k, (lab, n, off, col) in enumerate(segs):
        op = 1 if k == hi else 0.25
        g += (f'<circle r="150" fill="none" stroke="{col}" stroke-width="90" pathLength="100" stroke-dasharray="{n - 0.6} {100 - n + 0.6}" '
              f'stroke-dashoffset="{-off}" transform="rotate(-90)" opacity="{op}"/>')
    lab = segs[hi][0]
    g += (f'<circle r="100" fill="url(#gWhiteCard)"/><text x="0" y="4" text-anchor="middle" dominant-baseline="central" {FT} font-size="70" fill="#3b2a22">{lab}</text></g>')
    return g

PROPS = f"""
  <g id="h2" opacity="0">
    {donut("donH2", 0)}
    {pill("listaH2", "🏠 🛒 💡 🚌", 300, "url(#gWhiteCard)", "#3b2a22", 44)}
    {pill("obrigaH2", "não dá pra cortar", 360, "url(#gRed)", "#fff", 38, "#8c1016")}
  </g>
  <g id="h3" opacity="0">
    {donut("donH3", 1)}
    {pill("listaH3", "🎬 🍔 👗 ✈️", 300, "url(#gWhiteCard)", "#3b2a22", 44)}
    {pill("vidaH3", "🎉 aproveitar a vida", 400, "url(#gGold)", "#5a3d05", 38, "#b47f0b")}
  </g>
  <g id="h4" opacity="0">
    {donut("donH4", 2)}
    {pill("listaH4", "🆘 reserva · 📈 investir", 440, "url(#gWhiteCard)", "#3b2a22", 34)}
    {pill("divH4", "✅ quitar dívidas", 340, "url(#gGreen)", "#fff", 40, "#16a34a")}
  </g>
  <g id="h5" opacity="0">
    {bar("b5a", "essencial", "R$ 1.500", 330, "url(#gRed)", "#8c1016", 130)}
    {bar("b5b", "desejos", "R$ 900", 200, "url(#gGold)", "#b47f0b", 130)}
    {bar("b5c", "futuro", "R$ 600", 130, "url(#gGreen)", "#16a34a", 130)}
  </g>
"""

DRAW = GROWBAR_JS + (std_draw("h2", "donH2", "listaH2", "obrigaH2", x=800, main_scale=0.95)
        + std_draw("h3", "donH3", "listaH3", "vidaH3", x=285, main_scale=0.95)
        + std_draw("h4", "donH4", "listaH4", "divH4", x=800, main_scale=0.95)) + r"""
  if(s.prop==='h5'){
    growbar('b5a',120,1300,easeOut(clamp((lt-c1)/0.8)),330);
    growbar('b5b',290,1300,easeOut(clamp((lt-c1-0.9)/0.8)),200);
    growbar('b5c',460,1300,easeOut(clamp((lt-c2)/0.8)),130);
  }
"""

build(SCENES, PROPS, DRAW, ["h2", "h3", "h4", "h5"], HERE / "versao1-html" / "index.original.html")
