# Gera versao1-html/index.original.html deste vídeo a partir do molde (projetos/porquinho-base/molde.py).
# INSS 2026 (empregado): 7,5% até 1.621,00; 9% até 2.902,84; 12% até 4.354,27; 14% até 8.475,55 (progressivo).
# Salário R$ 3.000: INSS sobre o 13º = 248,60 -> 2ª parcela = 1.500 - 248,60 = 1.251,40. IR: isento até R$ 5 mil (Lei 15.270/2025), redução até 7.350.
# 2ª parcela: até 20/12; em 2026 o dia 20 é domingo -> pagamento até sexta, 18/12.
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "porquinho-base"))
from molde import FT, FM, build, card, pill
from simples import std_draw, calc, bar, warn, GROWBAR_JS

SCENES = r"""const SCENES = [
  {bg:'b1', head:'VEIO MENOR?', sub:'2ª parcela do 13º', big:'', pose:'point', prop:null, pig:{x:540,y:1380,s:1.5},
   chunks:[['Sua <b>2ª parcela do 13º</b> veio menor?',2.2],['Calma, não é erro. 🐷',1.6]]},
  {bg:'b2', head:'COMO FUNCIONA', sub:'', big:'', pose:'present', prop:'t2', pig:{x:250,y:1390,s:1.15},
   chunks:[['A 1ª parcela vem <b>inteira</b>, sem desconto.',2.2],['Na 2ª, descontam o <b>INSS</b> do 13º todo.',2.4]]},
  {bg:'b5', head:'NA PRÁTICA', sub:'salário de R$ 3 mil', big:'', pose:'present', prop:'t3', pig:{x:260,y:1390,s:1.12},
   chunks:[['Salário de <b>R$ 3 mil</b>: a 1ª parcela foi de <b>R$ 1.500</b>.',3],['A 2ª vem uns <b>R$ 1.250</b>, porque saem uns R$ 250 de INSS.',3.4]]},
  {bg:'b3', head:'NOVIDADE', sub:'13º de 2026', big:'', pose:'point', prop:'t4', pig:{x:780,y:1390,s:1.2},
   chunks:[['E tem novidade boa: quem ganha até <b>R$ 5 mil</b>',2.4],['não paga mais <b>Imposto de Renda</b> no 13º.',2.2],['Até R$ 7.350, o desconto ficou <b>menor</b>.',2.2]]},
  {bg:'b1', head:'FIQUE DE OLHO', sub:'a 2ª parcela cai até sexta,', big:'DIA 18', pose:'open', prop:'p7', pig:{x:540,y:1400,s:1.22},
   chunks:[['Como o dia 20 cai num domingo, a 2ª parcela vem até <b>sexta, dia 18</b>.',3.4],['Manda pra quem tá esperando o 13º! 🐷',2.2]]},
];"""

PROPS = f"""
  <g id="t2" opacity="0">
    {calc("calcT2", "1ª parcela", "inteira", "sem desconto", 70, 440)}
    {pill("novT2", "📅 até 30 de novembro", 380, "url(#gWhiteCard)", "#3b2a22", 34)}
    {pill("inssT2", "➖ INSS na 2ª", 300, "url(#gRed)", "#fff", 40, "#8c1016")}
  </g>
  <g id="t3" opacity="0">
    {bar("b3a", "1ª parcela", "R$ 1.500", 300, "url(#gGreen)", "#16a34a", 140, 28)}
    {bar("b3b", "2ª parcela", "R$ 1.250", 250, "url(#gGold)", "#b47f0b", 140, 28)}
    {pill("inssT3", "➖ R$ 250 de INSS", 340, "url(#gRed)", "#fff", 36, "#8c1016")}
  </g>
  <g id="t4" opacity="0">
    {calc("calcT4", "ganha até R$ 5 mil?", "IR zero", "no 13º", 76)}
    {pill("leiT4", "🎉 novidade de 2026", 360, "url(#gGreen)", "#fff", 36, "#16a34a")}
    {pill("redT4", "até R$ 7.350: IR menor", 400, "url(#gWhiteCard)", "#3b2a22", 34)}
  </g>
"""

DRAW = GROWBAR_JS + (std_draw("t2", "calcT2", "novT2", "inssT2", x=800)
        + std_draw("t4", "calcT4", "leiT4", "redT4", x=285)) + r"""
  if(s.prop==='t3'){
    growbar('b3a',740,1300,easeOut(clamp((lt-0.3)/0.8)),300);
    growbar('b3b',950,1300,easeOut(clamp((lt-c1)/0.8)),250);
    tr('inssT3',820,640,pin(c1+1.2));
  }
"""

build(SCENES, PROPS, DRAW, ["t2", "t3", "t4"], HERE / "versao1-html" / "index.original.html")
