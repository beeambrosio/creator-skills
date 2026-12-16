# Gera versao1-html/index.original.html deste vídeo a partir do molde (projetos/porquinho-base/molde.py).
# Simulação: R$ 1.000/mês = R$ 12.000/ano. Dividend yield hipotético de 8% ao ano -> R$ 150 mil; de 6% -> R$ 200 mil.
# Versão editada (pedido da usuária, 16/12): sem as cenas do conceito de dividendo e do 'atenção', e sem a fala 'esses números são só uma simulação'.
# Sem citar ações (pauta: não soar como recomendação); dividendos variam e podem ser cortados.
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "porquinho-base"))
from molde import FT, FM, build, card, pill
from simples import std_draw, calc, bar, warn, GROWBAR_JS

SCENES = r"""const SCENES = [
  {bg:'b1', head:'VIVER DE DIVIDENDOS', sub:'', big:'', pose:'point', prop:null, pig:{x:540,y:1380,s:1.5},
   chunks:[['Quanto precisa investir',1.6],['pra receber <b>R$ 1.000 por mês</b> em dividendos?',2.6],['Bora fazer a conta. 🐷',1.6]]},
  {bg:'b3', head:'A CONTA', sub:'simulação', big:'', pose:'point', prop:'d3', pig:{x:780,y:1390,s:1.2},
   chunks:[['R$ 1.000 por mês são <b>R$ 12 mil</b> por ano.',2.4],['Se as ações pagarem <b>8% ao ano</b>,',2],['você precisa de uns <b>R$ 150 mil</b> investidos.',2.4]]},
  {bg:'b5', head:'E SE PAGAR MENOS?', sub:'', big:'', pose:'present', prop:'d4', pig:{x:260,y:1390,s:1.12},
   chunks:[['Se pagarem <b>6%</b>,',1.4],['já precisa de uns <b>R$ 200 mil</b>.',2],['Quanto menor o dividendo, <b>mais dinheiro</b> você precisa.',2.8]]},
  {bg:'b1', head:'O SEGREDO', sub:'reinvestir e dar', big:'TEMPO', pose:'open', prop:'p7', pig:{x:540,y:1400,s:1.22},
   chunks:[['O segredo é começar com pouco e <b>reinvestir</b> os dividendos.',3],['Me segue pra mais contas! 🐷',2]]},
];"""

PROPS = f"""
  <g id="d2" opacity="0">
    {calc("calcD2", "empresa teve", "lucro", "e divide", 76, 440)}
    {pill("acoesD2", "📈 você tem ações", 340, "url(#gWhiteCard)", "#3b2a22", 38)}
    {pill("yieldD2", "💰 dividend yield", 340, "url(#gGreen)", "#fff", 38, "#16a34a")}
  </g>
  <g id="d3" opacity="0">
    {calc("calcD3", "R$ 12 mil por ano ÷ 8%", "R$ 150 mil", "investidos", 66)}
    {pill("mesD3", "🗓️ R$ 1.000 × 12", 320, "url(#gWhiteCard)", "#3b2a22", 38)}
    {pill("taxaD3", "📊 8% ao ano (hipotético)", 440, "url(#gGold)", "#5a3d05", 32, "#b47f0b")}
  </g>
  <g id="d4" opacity="0">
    {bar("b4a", "8% ao ano", "R$ 150 mil", 225, "url(#gGreen)", "#16a34a", 130, 28)}
    {pill("variaD4", "📉 dividendos variam", 380, "url(#gWhiteCard)", "#3b2a22", 36)}
    {bar("b4b", "6% ao ano", "R$ 200 mil", 300, "url(#gRed)", "#8c1016", 130, 28)}
    
  </g>
  <g id="d5" opacity="0">
    {warn("warnD5")}
    {pill("mudaD5", "📉 muda todo ano", 340, "url(#gWhiteCard)", "#3b2a22", 38)}
    {pill("diversD5", "🧺 não põe tudo numa só", 420, "url(#gGold)", "#5a3d05", 34, "#b47f0b")}
  </g>
"""

DRAW = GROWBAR_JS + (std_draw("d2", "calcD2", "acoesD2", "yieldD2", x=800)
        + std_draw("d3", "calcD3", "mesD3", "taxaD3", x=285)
        + std_draw("d5", "warnD5", "mudaD5", "diversD5", x=285)) + r"""
  if(s.prop==='d4'){
    growbar('b4a',750,1300,easeOut(clamp((lt-0.3)/0.8)),225);
    growbar('b4b',960,1300,easeOut(clamp((lt-c1)/1.0)),300);
    tr('variaD4',800,620,pin(c2));
  }
"""

build(SCENES, PROPS, DRAW, ["d2", "d3", "d4", "d5"], HERE / "versao1-html" / "index.original.html")
