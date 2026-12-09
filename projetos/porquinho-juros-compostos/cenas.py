# Gera versao1-html/index.original.html deste vídeo a partir do molde (projetos/porquinho-base/molde.py).
# Simulação: R$ 300/mês a 1% ao mês, sem imposto e sem inflação (10 anos: R$ 69.012; 20: R$ 296.777; 30: R$ 1.048.489).
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "porquinho-base"))
from molde import FT, FM, build, card, pill
from simples import std_draw, bar, bigtxt, GROWBAR_JS

SCENES = r"""const SCENES = [
  {bg:'b1', head:'JUROS COMPOSTOS', sub:'', big:'', pose:'point', prop:null, pig:{x:540,y:1380,s:1.5},
   chunks:[['<b>R$ 300 por mês</b> te deixam rico?',2.4],['A resposta tem um <b>segredo</b>:',1.8],['os <b>juros compostos</b>. 🐷',2]]},
  {bg:'b2', head:'JUROS SOBRE JUROS', sub:'', big:'', pose:'present', prop:'j2', pig:{x:300,y:1390,s:1.25},
   chunks:[['Juros compostos são <b>juros sobre juros</b>.',2.6],['Seu dinheiro rende, e o <b>rendimento</b> também passa a render.',3.4],['É uma <b>bola de neve</b>! ❄️',2]]},
  {bg:'b3', head:'EM 10 ANOS', sub:'simulação', big:'', pose:'point', prop:'j3', pig:{x:780,y:1390,s:1.2},
   chunks:[['Guardando <b>R$ 300 por mês</b> a 1% ao mês,',2.8],['em <b>10 anos</b> você coloca R$ 36 mil',2.4],['e tem uns <b>R$ 69 mil</b>.',2]]},
  {bg:'b5', head:'EM 30 ANOS', sub:'mesma conta', big:'', pose:'present', prop:'j4', pig:{x:300,y:1390,s:1.25},
   chunks:[['Em <b>30 anos</b>, você coloca R$ 108 mil...',2.6],['e chega a mais de <b>R$ 1 milhão</b>! 🤯',2.4],['Quase 90% disso são <b>juros</b>.',2.2]]},
  {bg:'b2', head:'O SEGREDO', sub:'é o tempo', big:'', pose:'point', prop:'j5', pig:{x:780,y:1390,s:1.2},
   chunks:[['O ingrediente mais importante é o <b>tempo</b>.',2.6],['Quem começa 10 anos depois',1.8],['termina com <b>menos de um terço</b>.',2.2]]},
  {bg:'b1', head:'COMECE CEDO', sub:'o melhor dia é', big:'HOJE', pose:'open', prop:'p7', pig:{x:540,y:1400,s:1.22},
   chunks:[['Essa conta é uma <b>simulação</b>, sem imposto e sem inflação.',3.2],['Mas a lição vale: <b>comece cedo</b>.',2.2],['Me segue pra mais contas assim! 🐷',2.2]]},
];"""

SNOW = ('<g id="snowJ2" filter="url(#soft)"><circle r="120" fill="#ffffff" stroke="#b9d6ea" stroke-width="8"/>'
        f'<text x="0" y="6" text-anchor="middle" dominant-baseline="central" {FT} font-size="90" fill="#16a34a">$</text></g>')

def chart(id_, inner):
    return card(id_, '<path d="M-190 160 L210 160 M-190 160 L-190 -170" stroke="#d9c3a0" stroke-width="6" stroke-linecap="round"/>' + inner)

LINES = ('<path id="lnJ5a" d="M-180 150 C -60 145 60 110 120 30 S 180 -100 200 -160" fill="none" stroke="#16a34a" stroke-width="12" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1"/>'
         '<path id="lnJ5b" d="M-40 150 C 40 148 120 135 160 110 S 190 80 200 70" fill="none" stroke="#e2333a" stroke-width="12" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1"/>'
         f'<circle cx="-160" cy="-178" r="14" fill="#16a34a"/><text x="-138" y="-176" dominant-baseline="central" {FM} font-size="30" fill="#3b2a22">começou cedo</text>'
         f'<circle cx="-160" cy="-130" r="14" fill="#e2333a"/><text x="-138" y="-128" dominant-baseline="central" {FM} font-size="30" fill="#3b2a22">10 anos depois</text>')

PROPS = f"""
  <g id="j2" opacity="0">
    {SNOW}
    {pill("rendeJ2", "💰 o rendimento rende", 420, "url(#gWhiteCard)", "#3b2a22", 36)}
    {pill("bolaJ2", "❄️ bola de neve", 340, "url(#gGreen)", "#fff", 40, "#16a34a")}
  </g>
  <g id="j3" opacity="0">
    {pill("taxaJ3", "simulação: 1% ao mês", 420, "url(#gWhiteCard)", "#3b2a22", 34)}
    {bar("b3a", "você colocou", "R$ 36 mil", 220, "url(#gGold)", "#b47f0b")}
    {bar("b3b", "você tem", "R$ 69 mil", 420, "url(#gGreen)", "#16a34a")}
  </g>
  <g id="j4" opacity="0">
    {bar("b4a", "você colocou", "R$ 108 mil", 70, "url(#gGold)", "#b47f0b")}
    {bar("b4b", "você tem", "R$ 1 milhão", 560, "url(#gGreen)", "#16a34a")}
    {pill("jurosJ4", "≈ 90% são juros", 360, "url(#gGreen)", "#fff", 40, "#16a34a")}
  </g>
  <g id="j5" opacity="0">
    {chart("chartJ5", LINES)}
    {pill("tempoJ5", "⏳ tempo", 240, "url(#gWhiteCard)", "#3b2a22", 44)}
    {pill("tercoJ5", "menos de 1/3", 320, "url(#gRed)", "#fff", 40, "#8c1016")}
  </g>
"""

DRAW = GROWBAR_JS + r"""
  if(s.prop==='j2'){
    const g=0.45+0.75*easeOut(clamp(lt/(c2+1.5)));
    tr('snowJ2',800,1040,g*pin(0.2),Math.sin(t*3)*8);
    tr('rendeJ2',800,700,pin(c1)); tr('bolaJ2',800,1340,pin(c2));
  }
  if(s.prop==='j3'){
    tr('taxaJ3',300,640,pin(0.1));
    growbar('b3a',190,1300,easeOut(clamp((lt-c1)/0.9)),220);
    growbar('b3b',410,1300,easeOut(clamp((lt-c2)/1.0)),420);
  }
  if(s.prop==='j4'){
    growbar('b4a',690,1300,easeOut(clamp((lt-0.3)/0.8)),70);
    growbar('b4b',910,1300,easeOut(clamp((lt-c1)/1.4)),560);
    tr('jurosJ4',800,560,pin(c2));
  }
  if(s.prop==='j5'){
    tr('chartJ5',285,1010,0.9*pin(0.2));
    $('lnJ5a').setAttribute('stroke-dashoffset',1-easeOut(clamp((lt-0.4)/2.0)));
    $('lnJ5b').setAttribute('stroke-dashoffset',1-easeOut(clamp((lt-c1)/1.6)));
    tr('tempoJ5',285,700,pin(0.3)); tr('tercoJ5',285,1320,pin(c2));
  }
"""

build(SCENES, PROPS, DRAW, ["j2", "j3", "j4", "j5"], HERE / "versao1-html" / "index.original.html")
