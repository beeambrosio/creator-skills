# Gera versao1-html/index.original.html deste vídeo a partir do molde (projetos/porquinho-base/molde.py).
# Banco Central, SGS 25471 (aquisição de veículos PF, % ao mês): 1,97% em out/2026. R$ 100 mil em 48x: parcela R$ 3.240, total R$ 155.535.
# Consórcio: exemplo com 15% de taxa de administração: R$ 115.000 (sem contar fundo de reserva, seguro e reajustes).
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "porquinho-base"))
from molde import FT, FM, build, card, pill
from simples import std_draw, calc, bar, GROWBAR_JS

SCENES = r"""const SCENES = [
  {bg:'b1', head:'COMO COMPRAR?', sub:'', big:'', pose:'point', prop:null, pig:{x:540,y:1380,s:1.5},
   chunks:[['Carro: <b>à vista</b>, <b>financiado</b> ou <b>consórcio</b>?',2.6],['Cada um tem um custo escondido.',1.8],['Bora comparar um carro de <b>R$ 100 mil</b>. 🐷',2.4]]},
  {bg:'b6', head:'FINANCIAMENTO', sub:'taxa média BC, out/2026', big:'', pose:'low', prop:'c2', pig:{x:780,y:1390,s:1.2},
   chunks:[['No financiamento, a taxa média é de <b>2% ao mês</b>.',2.6],['Em 48 parcelas de uns <b>R$ 3.240</b>,',2.2],['você paga uns <b>R$ 155 mil</b> no total. 😱',2.4]]},
  {bg:'b2', head:'CONSÓRCIO', sub:'exemplo', big:'', pose:'present', prop:'c3', pig:{x:250,y:1390,s:1.15},
   chunks:[['No consórcio <b>não tem juros</b>, mas tem <b>taxa de administração</b>.',3],['Com 15% de taxa, você paga uns <b>R$ 115 mil</b>.',2.4],['O porém: você só pega o carro quando for <b>sorteado</b> ou der um lance.',3.2]]},
  {bg:'b3', head:'À VISTA', sub:'', big:'', pose:'point', prop:'c4', pig:{x:780,y:1390,s:1.2},
   chunks:[['À vista, você paga <b>R$ 100 mil</b> e ainda pode pedir <b>desconto</b>.',3],['Mas precisa ter o dinheiro guardado,',1.8],['sem usar a sua <b>reserva de emergência</b>.',2.2]]},
  {bg:'b5', head:'RESUMINDO', sub:'em reais', big:'', pose:'present', prop:'c5', pig:{x:260,y:1390,s:1.12},
   chunks:[['À vista é o <b>mais barato</b>,',1.8],['consórcio é bom pra quem <b>pode esperar</b>,',2.2],['e o financiamento é o mais caro, mas te dá o carro <b>na hora</b>.',3.2]]},
  {bg:'b1', head:'E VOCÊ?', sub:'qual escolheria?', big:'COMENTA', pose:'open', prop:'p7', pig:{x:540,y:1400,s:1.22},
   chunks:[['Antes de assinar, confere o custo total, o famoso <b>CET</b>.',2.8],['Comenta qual você escolheria!',1.8],['E me segue pra mais contas! 🐷',2]]},
];"""

PROPS = f"""
  <g id="c2" opacity="0">
    {calc("calcC2", "48 parcelas de", "R$ 3.240", "total R$ 155 mil", 66, 520)}
    {pill("taxaC2", "📊 2% ao mês", 280, "url(#gWhiteCard)", "#3b2a22", 40)}
    {pill("jurosC2", "😱 R$ 55 mil de juros", 400, "url(#gRed)", "#fff", 36, "#8c1016")}
  </g>
  <g id="c3" opacity="0">
    {calc("calcC3", "com 15% de taxa", "R$ 115 mil", "sem juros", 58, 440)}
    {pill("admC3", "🧾 taxa de administração", 440, "url(#gWhiteCard)", "#3b2a22", 34)}
    {pill("sorteioC3", "⏳ só quando contemplado", 440, "url(#gGold)", "#5a3d05", 34, "#b47f0b")}
  </g>
  <g id="c4" opacity="0">
    {calc("calcC4", "à vista", "R$ 100 mil", "peça desconto", 66, 520)}
    {pill("guardC4", "💰 dinheiro guardado", 380, "url(#gWhiteCard)", "#3b2a22", 38)}
    {pill("resC4", "🆘 sem usar a reserva", 400, "url(#gRed)", "#fff", 36, "#8c1016")}
  </g>
  <g id="c5" opacity="0">
    {bar("b5a", "à vista", "100 mil", 250, "url(#gGreen)", "#16a34a", 110, 26)}
    {bar("b5b", "consórcio", "115 mil", 288, "url(#gGold)", "#b47f0b", 110, 26)}
    {bar("b5c", "financiado", "155 mil", 390, "url(#gRed)", "#8c1016", 110, 26)}
  </g>
"""

DRAW = GROWBAR_JS + (std_draw("c2", "calcC2", "taxaC2", "jurosC2", x=285)
        + std_draw("c3", "calcC3", "admC3", "sorteioC3", x=800)
        + std_draw("c4", "calcC4", "guardC4", "resC4", x=285)) + r"""
  if(s.prop==='c5'){
    growbar('b5a',670,1300,easeOut(clamp((lt-0.2)/0.8)),250);
    growbar('b5b',830,1300,easeOut(clamp((lt-c1)/0.8)),288);
    growbar('b5c',990,1300,easeOut(clamp((lt-c2)/0.8)),390);
  }
"""

build(SCENES, PROPS, DRAW, ["c2", "c3", "c4", "c5"], HERE / "versao1-html" / "index.original.html")
