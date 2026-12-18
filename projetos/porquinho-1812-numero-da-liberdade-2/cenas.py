# Gera versao1-html/index.original.html deste vídeo a partir do molde (projetos/porquinho-base/molde.py).
# Roteiro do pacote (roteiros-reels.md, 18/12 18h). Regra dos 4%: 4% ao ano = custo anual × 25 = custo mensal × 300.
# R$ 3 mil × 300 = R$ 900 mil; R$ 5 mil = R$ 1,5 mi; R$ 8 mil = R$ 2,4 mi.
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "porquinho-base"))
from molde import FT, FM, build, card, pill
from simples import std_draw, calc, bar, bigtxt, GROWBAR_JS

SCENES = r"""const SCENES = [
  {bg:'b1', head:'SEU NÚMERO DA LIBERDADE', sub:'', big:'', pose:'point', prop:'h0', pig:{x:780,y:1400,s:1.15},
   chunks:[['Gasta <b>R$ 3 mil</b> por mês?',1.6],['Seu número da liberdade pode ser <b>R$ 900 mil</b>.',2.6]]},
  {bg:'b6', head:'NÃO É O SALÁRIO', sub:'é o seu custo de vida', big:'', pose:'present', prop:'k1', pig:{x:250,y:1390,s:1.15},
   chunks:[['Não é o salário que manda. É o seu <b>custo de vida</b>.',3],['Pela <b>regra dos 4%</b>,',1.4],['você multiplica o custo mensal por <b>300</b>.',2.4]]},
  {bg:'b5', head:'GASTA MAIS?', sub:'o número sobe', big:'', pose:'point', prop:'k2', pig:{x:820,y:1390,s:1.1},
   chunks:[['Gasta <b>R$ 5 mil</b>? O número sobe para <b>R$ 1,5 milhão</b>.',3.2],['Gasta <b>R$ 8 mil</b>? Vai para <b>R$ 2,4 milhões</b>.',3]]},
  {bg:'b3', head:'É UMA REFERÊNCIA', sub:'pra planejar', big:'', pose:'point', prop:'k3', pig:{x:780,y:1390,s:1.2},
   chunks:[['É uma <b>referência</b> para planejar, não uma garantia.',2.8],['Mas quem conhece o próprio número',1.8],['sabe para onde está indo.',1.6]]},
  {bg:'b1', head:'E O SEU CUSTO?', sub:'', big:'3, 5, 8?', pose:'open', prop:'p7', pig:{x:540,y:1400,s:1.22},
   chunks:[['Seu custo fica mais perto de <b>R$ 3 mil</b>, <b>R$ 5 mil</b> ou <b>R$ 8 mil</b>?',3.2],['Me conta nos comentários e me segue! 🐷',2.4]]},
];"""

PROPS = f"""
  <g id="h0" opacity="0">
    {card("c0", f'<text x="0" y="-95" text-anchor="middle" dominant-baseline="central" {FT} font-size="54" fill="#3b2a22">R$ 3.000 × 300</text>'
           f'<text x="0" y="-15" text-anchor="middle" dominant-baseline="central" {FT} font-size="54" fill="#7a6a5e">=</text>'
           f'<text x="0" y="70" text-anchor="middle" dominant-baseline="central" {FT} font-size="64" fill="#16a34a">R$ 900.000</text>', 500, 330)}
  </g>
  <g id="k1" opacity="0">
    {calc("c1", "regra dos 4%", "custo × 300", "", 62, 440, 300)}
    {pill("e1a", "💸 custo mensal", 340, "url(#gWhiteCard)", "#3b2a22", 36)}
    {pill("e1b", "não o salário", 300, "url(#gRed)", "#fff", 36, "#8c1016")}
  </g>
  <g id="k2" opacity="0">
    {bar("ba", "R$ 3 mil", "900 mil", 180, "url(#gGreen)", "#16a34a", 150, 30)}
    {bar("bb", "R$ 5 mil", "1,5 mi", 300, "url(#gGold)", "#b47f0b", 150, 30)}
    {bar("bc", "R$ 8 mil", "2,4 mi", 480, "url(#gRed)", "#8c1016", 150, 30)}
  </g>
  <g id="k3" opacity="0">
    {bigtxt("m3", "🧭", 200)}
    {pill("e3a", "📌 referência", 300, "url(#gWhiteCard)", "#3b2a22", 40)}
    {pill("e3b", "⚠️ não é garantia", 360, "url(#gRed)", "#fff", 38, "#8c1016")}
  </g>
"""

DRAW = GROWBAR_JS + r"""
  if(s.prop==='h0'){ tr('c0',290,1000+Math.sin(t*2)*8,pin(0)*(1+0.06*Math.sin(t*4)*clamp((lt-c1)/0.3))); }
  if(s.prop==='k2'){
    growbar('ba',140,1260,easeOut(clamp(lt/0.6)),180);
    growbar('bb',330,1260,easeOut(clamp((lt-0.6)/0.8)),300);
    growbar('bc',520,1260,easeOut(clamp((lt-c1)/1.0)),480);
  }
""" + std_draw("k1", "c1", "e1a", "e1b", x=800) + std_draw("k3", "m3", "e3a", "e3b", x=285)

build(SCENES, PROPS, DRAW, ["h0", "k1", "k2", "k3"], HERE / "versao1-html" / "index.original.html")
