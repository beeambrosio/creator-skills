# Gera versao1-html/index.original.html deste vídeo a partir do molde (projetos/porquinho-base/molde.py).
# Contas: 10^12 / 10^6 por dia = 2.738 anos; 10^12 s = 31.688 anos; 10^10 notas × 0,1 mm = 1.000 km (Estação Espacial ~400 km).
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "porquinho-base"))
from molde import FT, FM, build, card, pill
from simples import std_draw, bigtxt

SCENES = r"""const SCENES = [
  {bg:'b1', head:'1 TRILHÃO', sub:'', big:'', pose:'point', prop:null, pig:{x:540,y:1380,s:1.5},
   chunks:[['Imagina acordar com <b>R$ 1 trilhão</b> na conta.',2.6],['Parece só mais um número...',1.8],['mas é um número <b>gigante</b>. 🐷',2]]},
  {bg:'b2', head:'QUANTOS ZEROS?', sub:'', big:'', pose:'present', prop:'t2', pig:{x:300,y:1390,s:1.25},
   chunks:[['São <b>12 zeros</b>.',1.6],['É mil bilhões,',1.6],['ou <b>um milhão de milhões</b>!',2]]},
  {bg:'b3', head:'GASTANDO', sub:'R$ 1 milhão por dia', big:'', pose:'point', prop:'t3', pig:{x:780,y:1390,s:1.2},
   chunks:[['Se você gastasse <b>R$ 1 milhão por dia</b>,',2.4],['todo santo dia,',1.4],['ia levar mais de <b>2.700 anos</b> pra acabar!',2.6]]},
  {bg:'b5', head:'CONTANDO', sub:'R$ 1 por segundo', big:'', pose:'present', prop:'t4', pig:{x:300,y:1390,s:1.25},
   chunks:[['E se contasse <b>R$ 1 por segundo</b>, sem parar,',2.6],['nem pra dormir,',1.4],['levaria uns <b>31 mil anos</b>.',2]]},
  {bg:'b2', head:'A PILHA', sub:'em notas de R$ 100', big:'', pose:'point', prop:'t5', pig:{x:780,y:1390,s:1.2},
   chunks:[['Em notas de <b>R$ 100</b>, são <b>10 bilhões de notas</b>.',3],['Empilhadas, dariam uns <b>1.000 km</b> de altura,',2.6],['mais alto que a <b>Estação Espacial</b>! 🚀',2.4]]},
  {bg:'b1', head:'E VOCÊ?', sub:'tudo começa com', big:'R$ 1', pose:'open', prop:'p7', pig:{x:540,y:1400,s:1.22},
   chunks:[['Ninguém precisa de um trilhão.',1.8],['Mas todo patrimônio começa com o <b>primeiro real</b> guardado.',3.2],['Me segue pra mais curiosidades! 🐷',2.2]]},
];"""

ZEROS = card("zerosT2",
             f'<text x="0" y="-110" text-anchor="middle" dominant-baseline="central" {FT} font-size="70" fill="#16a34a">1.000.</text>'
             f'<text x="0" y="0" text-anchor="middle" dominant-baseline="central" {FT} font-size="70" fill="#3b2a22">000.000.</text>'
             f'<text x="0" y="110" text-anchor="middle" dominant-baseline="central" {FT} font-size="70" fill="#3b2a22">000.000</text>', 480, 400)

CAL = card("calT3",
           '<path d="M-200 -110 L-200 -170 Q-200 -200 -170 -200 L170 -200 Q200 -200 200 -170 L200 -110 Z" fill="url(#gRed)"/>'
           f'<text x="0" y="-155" text-anchor="middle" dominant-baseline="central" {FT} font-size="44" fill="#fff">TODO DIA</text>'
           f'<text x="0" y="-10" text-anchor="middle" dominant-baseline="central" {FT} font-size="64" fill="#3b2a22">− R$ 1 mi</text>'
           f'<text x="0" y="100" text-anchor="middle" dominant-baseline="central" font-size="80">💸</text>', 400, 400)

CLOCK = ('<g id="clockT4" filter="url(#soft)"><circle r="170" fill="url(#gWhiteCard)" stroke="#3b2a22" stroke-width="12"/>'
         + "".join(f'<rect x="-5" y="-160" width="10" height="26" fill="#3b2a22" transform="rotate({a})"/>' for a in range(0, 360, 30))
         + '<g id="handT4"><rect x="-6" y="-140" width="12" height="150" rx="6" fill="#e2333a"/></g><circle r="16" fill="#3b2a22"/>'
         f'<text x="0" y="70" text-anchor="middle" dominant-baseline="central" {FT} font-size="40" fill="#16a34a">+ R$ 1</text></g>')

NOTES = ('<g id="notesT5">' + "".join(
    f'<rect x="-110" y="{-i*26}" width="220" height="22" rx="5" fill="#2f9e5b" stroke="#1d6b3c" stroke-width="3"/>' for i in range(16))
    + f'<text x="0" y="-470" text-anchor="middle" dominant-baseline="central" font-size="120">🚀</text></g>')

PROPS = f"""
  <g id="t2" opacity="0">
    {ZEROS}
    {pill("milT2", "mil bilhões", 300, "url(#gWhiteCard)", "#3b2a22", 42)}
    {pill("miT2", "1 milhão de milhões", 420, "url(#gGreen)", "#fff", 38, "#16a34a")}
  </g>
  <g id="t3" opacity="0">
    {CAL}
    {pill("diaT3", "📅 todo santo dia", 360, "url(#gWhiteCard)", "#3b2a22", 38)}
    {pill("anosT3", "⏳ + de 2.700 anos", 380, "url(#gRed)", "#fff", 38, "#8c1016")}
  </g>
  <g id="t4" opacity="0">
    {CLOCK}
    {pill("dormeT4", "😴 sem dormir", 300, "url(#gWhiteCard)", "#3b2a22", 40)}
    {pill("anosT4", "≈ 31 mil anos", 320, "url(#gRed)", "#fff", 40, "#8c1016")}
  </g>
  <g id="t5" opacity="0">
    {NOTES}
    {pill("notasT5", "10 bilhões de notas", 420, "url(#gWhiteCard)", "#3b2a22", 36)}
    {pill("kmT5", "≈ 1.000 km de altura", 420, "url(#gGreen)", "#fff", 36, "#16a34a")}
  </g>
"""

DRAW = r"""
  if(s.prop==='t4'){
    tr('clockT4',800,1010,pin(0.2));
    $('handT4').setAttribute('transform',`rotate(${Math.floor(lt*1)*6+ (lt%1<0.15?((lt%1)/0.15)*6:6) })`);
    tr('dormeT4',800,720,pin(c1)); tr('anosT4',800,1320,pin(c2));
  }
  if(s.prop==='t5'){
    const k=easeOut(clamp((lt-0.2)/(c1+1.0)));
    $('notesT5').setAttribute('transform',`translate(285,${1260}) scale(${0.9},${0.25+0.75*k})`);
    tr('notasT5',285,640,pin(0.3)); tr('kmT5',285,1360,pin(c1));
  }
""" + std_draw("t2", "zerosT2", "milT2", "miT2", x=800, main_scale=0.95) + std_draw("t3", "calT3", "diaT3", "anosT3", x=285)

build(SCENES, PROPS, DRAW, ["t2", "t3", "t4", "t5"], HERE / "versao1-html" / "index.original.html")
