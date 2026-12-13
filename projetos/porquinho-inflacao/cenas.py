# Gera versao1-html/index.original.html deste vídeo a partir do molde (projetos/porquinho-base/molde.py).
# IBGE/SIDRA tabela 1737: IPCA acumulado em 12 meses até nov/2026 = 4,82%.
# Número-índice IPCA: nov/2020 = 5486,52; nov/2026 = 7734,33 -> preços subiram 41% (R$ 100 -> R$ 141).
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "porquinho-base"))
from molde import FT, FM, build, card, pill
from simples import std_draw, calc, bar, warn, GROWBAR_JS

SCENES = r"""const SCENES = [
  {bg:'b1', head:'INFLAÇÃO', sub:'', big:'', pose:'point', prop:null, pig:{x:540,y:1380,s:1.5},
   chunks:[['Se todo mundo ganhasse <b>R$ 1 milhão</b>,',2.2],['por que ninguém ficaria <b>rico</b>?',2],['A resposta se chama <b>inflação</b>. 🐷',2]]},
  {bg:'b2', head:'IMAGINA', sub:'', big:'', pose:'present', prop:'f2', pig:{x:250,y:1390,s:1.15},
   chunks:[['Imagina todo mundo com mais dinheiro,',2.2],['mas a mesma quantidade de pão na padaria.',2.4],['Todo mundo quer comprar, e o <b>preço sobe</b>.',2.4]]},
  {bg:'b3', head:'O QUE É', sub:'', big:'', pose:'point', prop:'f3', pig:{x:780,y:1390,s:1.2},
   chunks:[['Inflação é a <b>alta dos preços</b>.',2],['Com ela, o mesmo dinheiro compra <b>menos coisas</b>.',2.6],['É o seu dinheiro perdendo força.',2]]},
  {bg:'b6', head:'NO BRASIL', sub:'IBGE, nov/2026', big:'', pose:'low', prop:'f4', pig:{x:260,y:1390,s:1.12},
   chunks:[['No Brasil, quem mede é o <b>IPCA</b>.',2],['Em 12 meses, até novembro de 2026, foi de <b>4,8%</b>.',3],['E o que custava <b>R$ 100</b> em 2020 hoje custa uns <b>R$ 141</b>.',3.2]]},
  {bg:'b5', head:'COMO SE PROTEGER', sub:'', big:'', pose:'present', prop:'f5', pig:{x:780,y:1390,s:1.2},
   chunks:[['Por isso, dinheiro <b>parado</b> na conta perde valor.',2.4],['Pra se proteger, ele precisa render',1.8],['<b>mais que a inflação</b>.',1.6]]},
  {bg:'b1', head:'AGORA VOCÊ SABE', sub:'imprimir dinheiro gera', big:'INFLAÇÃO', pose:'open', prop:'p7', pig:{x:540,y:1400,s:1.22},
   chunks:[['Imprimir dinheiro não deixa ninguém rico:',2.2],['só deixa tudo mais caro.',1.6],['Me segue pra mais dicas! 🐷',2]]},
];"""

PROPS = f"""
  <g id="f2" opacity="0">
    {calc("calcF2", "todo mundo com", "R$ 1 milhão", "mesmo pão", 60, 440)}
    {pill("maisF2", "💸 mais dinheiro", 340, "url(#gWhiteCard)", "#3b2a22", 38)}
    {pill("sobeF2", "📈 preço sobe", 300, "url(#gRed)", "#fff", 40, "#8c1016")}
  </g>
  <g id="f3" opacity="0">
    {calc("calcF3", "inflação é a", "alta dos", "preços", 66)}
    {pill("menosF3", "🛒 compra menos", 340, "url(#gWhiteCard)", "#3b2a22", 38)}
    {pill("forcaF3", "💸 dinheiro perde força", 420, "url(#gRed)", "#fff", 34, "#8c1016")}
  </g>
  <g id="f4" opacity="0">
    {bar("b4a", "2020", "R$ 100", 200, "url(#gGold)", "#b47f0b")}
    {bar("b4b", "2026", "R$ 141", 282, "url(#gRed)", "#8c1016")}
    {pill("ipcaF4", "📊 IPCA 12 meses: 4,8%", 420, "url(#gWhiteCard)", "#3b2a22", 34)}
  </g>
  <g id="f5" opacity="0">
    {calc("calcF5", "pra se proteger", "render mais", "que a inflação", 62)}
    {pill("paradoF5", "🏦 parado perde valor", 400, "url(#gRed)", "#fff", 34, "#8c1016")}
    {pill("rendeF5", "📈 rendendo acima dela", 420, "url(#gGreen)", "#fff", 34, "#16a34a")}
  </g>
"""

DRAW = GROWBAR_JS + (std_draw("f2", "calcF2", "maisF2", "sobeF2", x=800)
        + std_draw("f3", "calcF3", "menosF3", "forcaF3", x=285)
        + std_draw("f5", "calcF5", "paradoF5", "rendeF5", x=285)) + r"""
  if(s.prop==='f4'){
    tr('ipcaF4',780,640,pin(c1));
    growbar('b4a',730,1300,easeOut(clamp((lt-c2)/0.8)),200);
    growbar('b4b',930,1300,easeOut(clamp((lt-c2-0.8)/1.0)),282);
  }
"""

build(SCENES, PROPS, DRAW, ["f2", "f3", "f4", "f5"], HERE / "versao1-html" / "index.original.html")
