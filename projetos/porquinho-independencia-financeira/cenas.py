# Gera versao1-html/index.original.html deste vídeo a partir do molde (projetos/porquinho-base/molde.py).
# Regra dos 4%: patrimônio = gasto anual × 25 = gasto mensal × 300. R$ 5 mil × 300 = R$ 1,5 mi; 4% = R$ 60 mil/ano = R$ 5 mil/mês.
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "porquinho-base"))
from molde import FT, FM, build, card, pill
from simples import std_draw, calc, warn

SCENES = r"""const SCENES = [
  {bg:'b1', head:'VIVER DE RENDA', sub:'', big:'', pose:'point', prop:null, pig:{x:540,y:1380,s:1.5},
   chunks:[['Quer saber quanto precisa pra <b>viver de renda</b>?',2.6],['Pega quanto você gasta por mês',1.8],['e multiplica por <b>300</b>! 🐷',1.8]]},
  {bg:'b2', head:'EXEMPLO', sub:'', big:'', pose:'present', prop:'f2', pig:{x:300,y:1390,s:1.25},
   chunks:[['Gasta <b>R$ 5 mil</b> por mês?',1.8],['Vezes 300 dá <b>R$ 1,5 milhão</b>.',2.2],['Esse é o seu número da <b>liberdade</b>. 🗽',2.4]]},
  {bg:'b3', head:'POR QUE 300?', sub:'regra dos 4%', big:'', pose:'point', prop:'f3', pig:{x:780,y:1390,s:1.2},
   chunks:[['Vem da <b>regra dos 4%</b>:',1.8],['você tira só <b>4% por ano</b> do que juntou,',2.4],['e o resto continua <b>rendendo</b> pra repor.',2.4]]},
  {bg:'b5', head:'A CONTA FECHA', sub:'', big:'', pose:'present', prop:'f4', pig:{x:300,y:1390,s:1.25},
   chunks:[['4% de R$ 1,5 milhão são <b>R$ 60 mil por ano</b>,',2.8],['ou seja, <b>R$ 5 mil por mês</b>.',2],['Exatamente o que você gasta! ✅',2]]},
  {bg:'b6', head:'ATENÇÃO', sub:'é uma referência', big:'', pose:'point', prop:'f5', pig:{x:780,y:1390,s:1.2},
   chunks:[['Mas é uma <b>referência</b>, não uma garantia.',2.4],['A regra nasceu de estudos nos <b>Estados Unidos</b>,',2.4],['e a <b>inflação</b> precisa entrar na conta.',2.2]]},
  {bg:'b1', head:'SEU NÚMERO', sub:'gasto do mês ×', big:'300', pose:'open', prop:'p7', pig:{x:540,y:1400,s:1.22},
   chunks:[['Faz a sua conta e comenta o resultado!',2.2],['Quanto <b>menos</b> você gasta, mais perto você chega.',2.8],['Me segue pra chegar lá comigo! 🐷',2.2]]},
];"""

PIE = ('<g id="pieF3" filter="url(#soft)"><circle r="160" fill="url(#gGreen)" stroke="#16a34a" stroke-width="6"/>'
       '<path id="sliceF3" d="M0 0 L0 -160 A160 160 0 0 1 39.6 -155 Z" fill="url(#gGold)" stroke="#b47f0b" stroke-width="5"/>'
       f'<text x="0" y="40" text-anchor="middle" dominant-baseline="central" {FT} font-size="54" fill="#fff">96%</text>'
       '</g>')

PROPS = f"""
  <g id="f2" opacity="0">
    {calc("calcF2", "gasto por mês", "R$ 5 mil", "× 300", 60)}
    {pill("totF2", "= R$ 1,5 milhão", 360, "url(#gGreen)", "#fff", 42, "#16a34a")}
    {pill("libF2", "🗽 seu número da liberdade", 460, "url(#gWhiteCard)", "#3b2a22", 32)}
  </g>
  <g id="f3" opacity="0">
    {PIE}
    {pill("anoF3", "4% por ano", 280, "url(#gGold)", "#5a3d05", 42, "#b47f0b")}
    {pill("rendeF3", "📈 o resto rende", 340, "url(#gGreen)", "#fff", 40, "#16a34a")}
  </g>
  <g id="f4" opacity="0">
    {calc("calcF4", "4% de R$ 1,5 milhão", "R$ 60 mil", "por ano", 60)}
    {pill("mesF4", "= R$ 5 mil por mês", 400, "url(#gGreen)", "#fff", 40, "#16a34a")}
    {pill("okF4", "✅ paga seus gastos", 380, "url(#gWhiteCard)", "#3b2a22", 38)}
  </g>
  <g id="f5" opacity="0">
    {warn("warnF5")}
    {pill("refF5", "📏 não é garantia", 360, "url(#gWhiteCard)", "#3b2a22", 38)}
    {pill("inflF5", "🎈 conta a inflação", 380, "url(#gRed)", "#fff", 38, "#8c1016")}
  </g>
"""

DRAW = (std_draw("f2", "calcF2", "totF2", "libF2", x=800)
        + std_draw("f3", "pieF3", "anoF3", "rendeF3", x=285, main_scale=0.95)
        + std_draw("f4", "calcF4", "mesF4", "okF4", x=800)
        + std_draw("f5", "warnF5", "refF5", "inflF5", x=285))

build(SCENES, PROPS, DRAW, ["f2", "f3", "f4", "f5"], HERE / "versao1-html" / "index.original.html")
