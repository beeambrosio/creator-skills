# Gera versao1-html/index.original.html deste vídeo a partir do molde (projetos/porquinho-base/molde.py).
# IPVA SP: alíquota de 4% do valor venal (Fipe) para carro de passeio -> R$ 60 mil = R$ 2.400. Desconto de 3% pagando em janeiro (IPVA 2027).
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "porquinho-base"))
from molde import FT, FM, build, card, pill
from simples import std_draw, calc, bar, warn, GROWBAR_JS

SCENES = r"""const SCENES = [
  {bg:'b1', head:'R$ 2.400', sub:'só de IPVA em janeiro', big:'', pose:'point', prop:null, pig:{x:540,y:1380,s:1.5},
   chunks:[['Tem carro de <b>R$ 60 mil</b> em São Paulo?',2.2],['Janeiro vai te cobrar uns <b>R$ 2.400</b> de IPVA. 😱',2.6]]},
  {bg:'b6', head:'NÃO É SÓ ISSO', sub:'', big:'', pose:'low', prop:'j2', pig:{x:780,y:1390,s:1.2},
   chunks:[['E ainda tem o <b>IPTU</b>,',1.6],['<b>material escolar</b>, matrícula',2],['e a fatura das <b>compras de Natal</b>.',2.2]]},
  {bg:'b2', head:'O PLANO', sub:'', big:'', pose:'present', prop:'j3', pig:{x:250,y:1390,s:1.15},
   chunks:[['Faz agora uma <b>lista</b> com todas essas contas',2.4],['e separa uma parte do <b>13º</b> pra pagar.',2.2]]},
  {bg:'b3', head:'ECONOMIZE', sub:'', big:'', pose:'point', prop:'j4', pig:{x:780,y:1390,s:1.2},
   chunks:[['Pagando o IPVA em janeiro, São Paulo dá <b>3% de desconto</b>.',3],['No material, pesquisa preço e <b>reaproveita</b> o do ano passado.',3]]},
  {bg:'b1', head:'PREPARE-SE', sub:'dezembro é hora de pensar em', big:'JANEIRO', pose:'open', prop:'p7', pig:{x:540,y:1400,s:1.22},
   chunks:[['Comenta qual conta mais pesa no seu janeiro!',2.4],['E manda pra quem precisa se organizar! 🐷',2.2]]},
];"""

PROPS = f"""
  <g id="j2" opacity="0">
    {calc("calcJ2", "janeiro tem", "IPTU", "+ IPVA", 90)}
    {pill("escJ2", "🎒 material e matrícula", 400, "url(#gWhiteCard)", "#3b2a22", 34)}
    {pill("natJ2", "💳 fatura do Natal", 340, "url(#gRed)", "#fff", 38, "#8c1016")}
  </g>
  <g id="j3" opacity="0">
    {calc("calcJ3", "passo 1", "lista", "de contas", 90, 440)}
    {pill("listaJ3", "📝 anota tudo", 280, "url(#gWhiteCard)", "#3b2a22", 40)}
    {pill("trezeJ3", "💰 separa do 13º", 320, "url(#gGreen)", "#fff", 38, "#16a34a")}
  </g>
  <g id="j4" opacity="0">
    {calc("calcJ4", "IPVA em janeiro (SP)", "− 3%", "de desconto", 96)}
    {pill("compJ4", "🔎 compara preços", 340, "url(#gWhiteCard)", "#3b2a22", 38)}
    {pill("reapJ4", "♻️ reaproveita", 300, "url(#gGreen)", "#fff", 40, "#16a34a")}
  </g>
"""

DRAW = GROWBAR_JS + (std_draw("j2", "calcJ2", "escJ2", "natJ2", x=285)
        + std_draw("j3", "calcJ3", "listaJ3", "trezeJ3", x=800)
        + std_draw("j4", "calcJ4", "compJ4", "reapJ4", x=285))

build(SCENES, PROPS, DRAW, ["j2", "j3", "j4"], HERE / "versao1-html" / "index.original.html")
