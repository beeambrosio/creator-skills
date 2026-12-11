# Gera versao1-html/index.original.html deste vídeo a partir do molde (projetos/porquinho-base/molde.py).
# IPVA 2027 SP (Decreto 70.960/2026, Sefaz-SP): 3% de desconto em janeiro; ou até 5 parcelas sem desconto: mar, mai, jul, ago, set (dia 22).
# IPVA R$ 3.000: desconto R$ 90. Parcelado com o dinheiro num CDB 100% do CDI (13,65% a.a., IR 22,5%/20%): rende ~R$ 141.
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "porquinho-base"))
from molde import FT, FM, build, card, pill
from simples import std_draw, calc, bar, warn, GROWBAR_JS

SCENES = r"""const SCENES = [
  {bg:'b1', head:'IPVA E IPTU', sub:'à vista ou parcelado?', big:'', pose:'point', prop:null, pig:{x:540,y:1380,s:1.5},
   chunks:[['<b>Desconto à vista</b> ou deixar o dinheiro rendendo?',2.6],['Fiz a conta do <b>IPVA 2027</b> de São Paulo,',2.2],['e o resultado surpreende. 🐷',1.8]]},
  {bg:'b2', head:'AS OPÇÕES', sub:'IPVA 2027 · SP', big:'', pose:'present', prop:'i2', pig:{x:300,y:1390,s:1.25},
   chunks:[['Pagando em janeiro, você ganha <b>3% de desconto</b>.',2.6],['Ou parcela em até <b>5 vezes</b>, sem desconto,',2.2],['de março a setembro.',1.6]]},
  {bg:'b3', head:'A CONTA', sub:'IPVA de R$ 3 mil', big:'', pose:'point', prop:'i3', pig:{x:780,y:1390,s:1.2},
   chunks:[['Num IPVA de <b>R$ 3 mil</b>, o desconto dá <b>R$ 90</b>.',2.6],['Mas se o dinheiro fica num CDB que rende 100% do CDI',2.8],['enquanto você paga as parcelas, rende uns <b>R$ 140</b>, já sem imposto.',3.4]]},
  {bg:'b5', head:'RESULTADO', sub:'', big:'', pose:'present', prop:'i4', pig:{x:300,y:1390,s:1.25},
   chunks:[['Ou seja: dessa vez, <b>parcelar ganha</b>!',2.2],['Mas só se o dinheiro ficar <b>guardado rendendo</b>',2.4],['e não for gasto no caminho. 😅',1.8]]},
  {bg:'b6', head:'ATENÇÃO', sub:'cada lugar tem sua regra', big:'', pose:'point', prop:'i5', pig:{x:780,y:1390,s:1.2},
   chunks:[['Cada estado e cidade tem <b>regras diferentes</b>,',2.4],['e no IPTU tem prefeitura com desconto bem maior.',2.6],['A regra: desconto <b>maior</b> que o rendimento? Paga à vista.',3]]},
  {bg:'b1', head:'FAZ A CONTA', sub:'antes de pagar o', big:'IPVA', pose:'open', prop:'p7', pig:{x:540,y:1400,s:1.22},
   chunks:[['Confere as datas no site do seu estado e da prefeitura.',2.8],['Comenta se você paga à vista ou parcela!',2.2],['E me segue pra mais contas! 🐷',2]]},
];"""

PROPS = f"""
  <g id="i2" opacity="0">
    {calc("calcI2", "pagando em janeiro", "3% off", "à vista", 80)}
    {pill("parcI2", "ou 5x sem desconto", 380, "url(#gWhiteCard)", "#3b2a22", 38)}
    {pill("mesesI2", "📅 março → setembro", 380, "url(#gGold)", "#5a3d05", 38, "#b47f0b")}
  </g>
  <g id="i3" opacity="0">
    {calc("calcI3", "IPVA de R$ 3 mil", "− R$ 90", "desconto à vista", 76)}
    {pill("cdbI3", "💰 CDB 100% do CDI", 380, "url(#gWhiteCard)", "#3b2a22", 38)}
    {pill("rendeI3", "rende ≈ R$ 140", 340, "url(#gGreen)", "#fff", 40, "#16a34a")}
  </g>
  <g id="i4" opacity="0">
    {bar("b4a", "desconto", "R$ 90", 180, "url(#gGold)", "#b47f0b")}
    {bar("b4b", "rendendo", "R$ 140", 280, "url(#gGreen)", "#16a34a")}
    {pill("gastaI4", "😅 só se não gastar", 380, "url(#gRed)", "#fff", 38, "#8c1016")}
  </g>
  <g id="i5" opacity="0">
    {warn("warnI5")}
    {pill("regraI5", "🗺️ regra muda por lugar", 400, "url(#gWhiteCard)", "#3b2a22", 34)}
    {pill("vistaI5", "desconto maior? à vista", 420, "url(#gGreen)", "#fff", 32, "#16a34a")}
  </g>
"""

DRAW = GROWBAR_JS + (std_draw("i2", "calcI2", "parcI2", "mesesI2", x=800)
        + std_draw("i3", "calcI3", "cdbI3", "rendeI3", x=285)
        + std_draw("i5", "warnI5", "regraI5", "vistaI5", x=285)) + r"""
  if(s.prop==='i4'){
    growbar('b4a',690,1300,easeOut(clamp((lt-0.3)/0.8)),180);
    growbar('b4b',910,1300,easeOut(clamp((lt-0.9)/1.0)),280);
    tr('gastaI4',800,700,pin(c1));
  }
"""

build(SCENES, PROPS, DRAW, ["i2", "i3", "i4", "i5"], HERE / "versao1-html" / "index.original.html")
