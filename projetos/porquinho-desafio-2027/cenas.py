# Gera versao1-html/index.original.html deste vídeo a partir do molde (projetos/porquinho-base/molde.py).
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "porquinho-base"))
from molde import FT, FM, build, card, coin, pill
from simples import std_draw

SCENES = r"""const SCENES = [
  {bg:'b1', head:'DESAFIO 2027', sub:'', big:'', pose:'point', prop:null, pig:{x:540,y:1380,s:1.5},
   chunks:[['Dá pra juntar <b>R$ 7 mil</b> em 2027',2.4],['mesmo ganhando pouco?',1.6],['Dá sim! Olha a conta. 🐷',2]]},
  {bg:'b2', head:'A CONTA', sub:'por semana', big:'', pose:'present', prop:'d2', pig:{x:300,y:1390,s:1.25},
   chunks:[['Guarde <b>R$ 135 por semana</b>.',2.2],['O ano tem <b>52 semanas</b>.',1.8],['No fim, são <b>R$ 7.020</b>! 💰',2.4]]},
  {bg:'b3', head:'POR DIA', sub:'menos de', big:'', pose:'point', prop:'d3', pig:{x:780,y:1390,s:1.2},
   chunks:[['Isso dá menos de <b>R$ 20 por dia</b>.',2.4],['Um lanche aqui, um delivery ali...',2.2],['e o dinheiro <b>aparece</b>.',1.8]]},
  {bg:'b5', head:'NO AUTOMÁTICO', sub:'Pix agendado', big:'', pose:'present', prop:'d4', pig:{x:300,y:1390,s:1.25},
   chunks:[['O segredo é deixar <b>no automático</b>:',2.4],['agenda um <b>Pix</b> pra você mesmo no dia',2.4],['que o salário cai. 📲',1.6]]},
  {bg:'b2', head:'DEIXA RENDER', sub:'não deixa parado', big:'', pose:'point', prop:'d5', pig:{x:780,y:1390,s:1.2},
   chunks:[['E não deixa o dinheiro parado na conta!',2.4],['Coloca num <b>Tesouro Selic</b> ou num <b>CDB com liquidez diária</b>.',3.4],['Os juros te ajudam a chegar lá <b>mais rápido</b>.',2.6]]},
  {bg:'b1', head:'TOPA O DESAFIO?', sub:'meta de 2027', big:'R$ 7 MIL', pose:'thumb', prop:'p7', pig:{x:540,y:1400,s:1.22},
   chunks:[['Começa já na <b>primeira semana</b> de janeiro.',2.6],['Comenta <b>EU TOPO</b> se você tá dentro!',2.4],['E me segue pra mais desafios! 🐷',2.2]]},
];"""

def bigtxt(id_, txt, fs, col="#3b2a22"):
    return (f'<g id="{id_}"><text x="0" y="0" text-anchor="middle" dominant-baseline="central" {FT} font-size="{fs}" fill="{col}" '
            f'stroke="#fff" stroke-width="10" paint-order="stroke">{txt}</text></g>')

JAR = ('<g id="jarD2" filter="url(#soft)"><rect x="-120" y="-150" width="240" height="300" rx="50" fill="#e9f6ff" stroke="#9cc3de" stroke-width="8" opacity=".95"/>'
       '<rect x="-90" y="-185" width="180" height="45" rx="14" fill="url(#gGold)" stroke="#b47f0b" stroke-width="4"/>'
       '<clipPath id="jarClip"><rect x="-112" y="-142" width="224" height="284" rx="44"/></clipPath>'
       '<g clip-path="url(#jarClip)"><rect id="fillD2" x="-112" y="142" width="224" height="284" fill="url(#gGold)"/></g>'
       f'<text x="0" y="20" text-anchor="middle" dominant-baseline="central" {FT} font-size="60" fill="#5a3d05">2027</text></g>')

SNACK = ('<g id="snackD3" filter="url(#soft)">'
         '<text x="-110" y="0" text-anchor="middle" dominant-baseline="central" font-size="150">🍔</text>'
         '<text x="110" y="0" text-anchor="middle" dominant-baseline="central" font-size="150">🛵</text>'
         '<path d="M-220 -100 L220 100" stroke="#e2333a" stroke-width="22" stroke-linecap="round"/></g>')

PHONE = ('<g id="phoneD4" filter="url(#soft)"><rect x="-130" y="-230" width="260" height="460" rx="40" fill="#3b2a22"/>'
         '<rect x="-110" y="-200" width="220" height="400" rx="24" fill="url(#gWhiteCard)"/>'
         f'<text x="0" y="-130" text-anchor="middle" dominant-baseline="central" {FT} font-size="46" fill="#16a34a">PIX</text>'
         f'<text x="0" y="-60" text-anchor="middle" dominant-baseline="central" {FM} font-size="28" fill="#3b2a22">agendado ✅</text>'
         f'<text x="0" y="20" text-anchor="middle" dominant-baseline="central" {FT} font-size="40" fill="#3b2a22">R$ 135</text>'
         f'<text x="0" y="80" text-anchor="middle" dominant-baseline="central" {FM} font-size="26" fill="#7a6a5e">toda semana</text></g>')

def chart(id_, line_id, d, label, color):
    inner = (f'<path d="M-190 160 L210 160 M-190 160 L-190 -170" stroke="#d9c3a0" stroke-width="6" stroke-linecap="round"/>'
             f'<path id="{line_id}" d="{d}" fill="none" stroke="{color}" stroke-width="12" stroke-linejoin="round" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1"/>'
             f'<circle cx="-150" cy="-178" r="14" fill="{color}"/><text x="-126" y="-176" dominant-baseline="central" {FM} font-size="34" fill="#3b2a22">{label}</text>')
    return card(id_, inner)

PROPS = f"""
  <g id="d2" opacity="0">
    {JAR}
    {pill("semD2", "R$ 135 × 52 semanas", 440, "url(#gWhiteCard)", "#3b2a22", 38)}
    {pill("totD2", "= R$ 7.020 💰", 360, "url(#gGreen)", "#fff", 44, "#16a34a")}
  </g>
  <g id="d3" opacity="0">
    {bigtxt("diaD3", "R$ 19,30", 96, "#16a34a")}
    {SNACK}
    {pill("apareceD3", "✨ o dinheiro aparece", 420, "url(#gGreen)", "#fff", 38, "#16a34a")}
  </g>
  <g id="d4" opacity="0">
    {PHONE}
    {pill("vcD4", "pra você mesmo 🐷", 380, "url(#gWhiteCard)", "#3b2a22", 38)}
    {pill("salD4", "📅 dia do salário", 360, "url(#gGreen)", "#fff", 38, "#16a34a")}
  </g>
  <g id="d5" opacity="0">
    {chart("chartD5", "lnD5", "M-180 120 C -80 110 0 80 60 30 S 160 -90 200 -140", "seu dinheiro", "#16a34a")}
    {pill("ondeD5", "Tesouro Selic · CDB diário", 480, "url(#gWhiteCard)", "#3b2a22", 34)}
    {pill("rapD5", "🚀 mais rápido", 320, "url(#gGreen)", "#fff", 40, "#16a34a")}
  </g>
"""

DRAW = r"""
  if(s.prop==='d2'){
    tr('jarD2',800,1010,pin(0.2));
    const f=easeOut(clamp((lt-0.4)/(c2+1.0)));
    $('fillD2').setAttribute('y',142-284*f);
    tr('semD2',800,700,pin(c1)); tr('totD2',800,1320,pin(c2));
  }
  if(s.prop==='d3'){
    tr("diaD3",285,760,pin(0.2));
    tr('snackD3',300,1030+Math.sin(t*2)*8,0.9*pin(c1));
    tr('apareceD3',300,1320,pin(c2));
  }
  if(s.prop==='d5'){
    tr("chartD5",285,1000+Math.sin(t*2)*8,0.9*pin(0.2));
    $('lnD5').setAttribute('stroke-dashoffset',1-easeOut(clamp((lt-0.5)/2.2)));
    tr('ondeD5',300,720,pin(c1)); tr('rapD5',300,1320,pin(c2));
  }
""" + std_draw("d4", "phoneD4", "vcD4", "salD4", x=800, main_scale=0.85)

build(SCENES, PROPS, DRAW, ["d2", "d3", "d4", "d5"], HERE / "versao1-html" / "index.original.html")
