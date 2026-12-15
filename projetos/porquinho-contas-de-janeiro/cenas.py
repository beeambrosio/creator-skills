# Gera versao1-html/index.original.html deste vídeo a partir do molde (projetos/porquinho-base/molde.py).
# IPVA SP 2027: 3% de desconto pagando em janeiro (Decreto 70.960/2026); parcelado sem juros, atraso tem multa e juros.
# Lei 12.886/2013 (art. 1º, § 7º da Lei 9.870/1999): escola não pode exigir material de uso coletivo; nem marca ou papelaria (Procon).
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "porquinho-base"))
from molde import FT, FM, build, card, pill
from simples import std_draw, calc, bar, warn, GROWBAR_JS

SCENES = r"""const SCENES = [
  {bg:'b1', head:'4 CONTAS', sub:'chegando em janeiro', big:'', pose:'point', prop:null, pig:{x:540,y:1380,s:1.5},
   chunks:[['Janeiro chega com <b>4 contas</b> de uma vez.',2.2],['Já separou o dinheiro? 🐷',1.8]]},
  {bg:'b6', head:'AS 4 CONTAS', sub:'', big:'', pose:'low', prop:'j2', pig:{x:780,y:1390,s:1.2},
   chunks:[['<b>IPVA</b>, <b>IPTU</b>,',1.6],['<b>material escolar</b>',1.4],['e a fatura das <b>compras de Natal</b>.',2.2]]},
  {bg:'b2', head:'O PLANO', sub:'', big:'', pose:'present', prop:'j3', pig:{x:250,y:1390,s:1.15},
   chunks:[['Soma tudo e separa do <b>13º</b> agora,',2.2],['antes que ele suma nas festas.',1.8]]},
  {bg:'b3', head:'IPVA E IPTU', sub:'', big:'', pose:'point', prop:'j4', pig:{x:780,y:1390,s:1.2},
   chunks:[['Confere o desconto à vista: em SP, o IPVA tem <b>3%</b> em janeiro.',3.2],['Não dá? Parcela: é <b>sem juros</b>.',2],['O que não pode é <b>atrasar</b>: aí vem multa e juros.',2.6]]},
  {bg:'b5', head:'MATERIAL ESCOLAR', sub:'é lei!', big:'', pose:'point', prop:'j5', pig:{x:780,y:1390,s:1.2},
   chunks:[['E sabia que a escola <b>não pode</b> pedir material de uso coletivo,',3.2],['como papel higiênico e produto de limpeza?',2.2],['Nem obrigar marca ou papelaria. <b>É lei!</b>',2.4]]},
  {bg:'b1', head:'FATURA DO NATAL', sub:'pague a fatura', big:'INTEIRA', pose:'open', prop:'p7', pig:{x:540,y:1400,s:1.22},
   chunks:[['E a fatura do Natal: paga <b>inteira</b>, nunca o mínimo.',2.8],['Manda pra quem precisa se organizar pra janeiro! 🐷',2.6]]},
];"""

PROPS = f"""
  <g id="j2" opacity="0">
    {calc("calcJ2", "janeiro tem", "IPVA", "+ IPTU", 100)}
    {pill("escJ2", "🎒 material escolar", 360, "url(#gWhiteCard)", "#3b2a22", 36)}
    {pill("natJ2", "💳 fatura do Natal", 340, "url(#gRed)", "#fff", 38, "#8c1016")}
  </g>
  <g id="j3" opacity="0">
    {calc("calcJ3", "soma as 4 contas", "separa", "do 13º", 90, 440)}
    {pill("listaJ3", "📝 lista de contas", 320, "url(#gWhiteCard)", "#3b2a22", 38)}
    {pill("trezeJ3", "🎉 antes das festas", 340, "url(#gGreen)", "#fff", 38, "#16a34a")}
  </g>
  <g id="j4" opacity="0">
    {calc("calcJ4", "IPVA em janeiro (SP)", "− 3%", "à vista", 96)}
    {pill("parcJ4", "parcelado: sem juros", 380, "url(#gWhiteCard)", "#3b2a22", 34)}
    {pill("atrasoJ4", "🚫 atrasar: multa", 320, "url(#gRed)", "#fff", 38, "#8c1016")}
  </g>
  <g id="j5" opacity="0">
    {warn("warnJ5")}
    {pill("colJ5", "🧻 uso coletivo: não", 360, "url(#gRed)", "#fff", 36, "#8c1016")}
    {pill("leiJ5", "⚖️ Lei 12.886/2013", 340, "url(#gWhiteCard)", "#3b2a22", 36)}
  </g>
"""

DRAW = GROWBAR_JS + (std_draw("j2", "calcJ2", "escJ2", "natJ2", x=285)
        + std_draw("j3", "calcJ3", "listaJ3", "trezeJ3", x=800)
        + std_draw("j4", "calcJ4", "parcJ4", "atrasoJ4", x=285)
        + std_draw("j5", "warnJ5", "colJ5", "leiJ5", x=285))

build(SCENES, PROPS, DRAW, ["j2", "j3", "j4", "j5"], HERE / "versao1-html" / "index.original.html")
