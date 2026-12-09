# Gera versao1-html/index.original.html deste vídeo a partir do molde (projetos/porquinho-base/molde.py).
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "porquinho-base"))
from molde import FT, FM, bank, build, card, coin, pill, shield

SCENES = r"""const SCENES = [
  {bg:'b1', head:'SOPA DE LETRINHAS', sub:'', big:'', pose:'point', prop:'q1', pig:{x:540,y:1380,s:1.4},
   chunks:[['CDB, LCI, LCA, FGC… 🥣',2.4],['Parece <b>sopa de letrinhas</b>, né?',1.8],['Bora separar uma por uma! 🐷',1.8]]},
  {bg:'b2', head:'CDB', sub:'Certificado de Depósito Bancário', big:'', pose:'present', prop:'q2', pig:{x:300,y:1390,s:1.25},
   chunks:[['No <b>CDB</b>, você empresta dinheiro <b>pro banco</b>.',2.8],['Em troca, ele te paga <b>juros</b>, geralmente uma porcentagem do CDI.',3.4],['Mas tem <b>Imposto de Renda</b> sobre o lucro.',2.4]]},
  {bg:'b3', head:'LCI', sub:'Letra de Crédito Imobiliário', big:'', pose:'present', prop:'q3', pig:{x:300,y:1390,s:1.25},
   chunks:[['Na <b>LCI</b>, o banco usa o seu dinheiro',2.2],['pra financiar <b>imóveis</b>: casas, apartamentos, obras.',3],['E o melhor: pra pessoa física, é <b>isenta de IR</b>! 🏠',3]]},
  {bg:'b5', head:'LCA', sub:'Letra de Crédito do Agronegócio', big:'', pose:'present', prop:'q4', pig:{x:300,y:1390,s:1.25},
   chunks:[['A <b>LCA</b> é parecida,',1.4],['só que o dinheiro vai pro <b>agronegócio</b>. 🌱',2.4],['Também é <b>isenta de IR</b>. Mas as duas têm <b>prazo mínimo</b> pra resgatar.',3.8]]},
  {bg:'b2', head:'FGC', sub:'Fundo Garantidor de Créditos', big:'', pose:'present', prop:'q5', pig:{x:300,y:1390,s:1.25},
   chunks:[['E o <b>FGC</b> é o seguro dessa turma toda.',2.4],['Se o banco quebrar, ele devolve até <b>R$ 250 mil</b>',3],['por CPF, em cada banco. 🛡️',2]]},
  {bg:'b6', head:'CDB <span style="font-size:.6em">vs</span> LCI', sub:'o pulo do gato', big:'', pose:'open', prop:'q6', pig:{x:540,y:1390,s:1.12},
   chunks:[['Agora, o pulo do gato:',1.6],['um CDB de <b>100% do CDI</b>, depois do imposto, vira no máximo uns <b>85%</b>.',4],['Então uma LCI de <b>90% do CDI</b>, sem imposto, <b>rende mais</b>! 💰',3.4]]},
  {bg:'b1', head:'DICA DE OURO', sub:'compare o rendimento', big:'LÍQUIDO', pose:'thumb', prop:'p7', pig:{x:540,y:1400,s:1.22},
   chunks:[['Antes de investir, compare sempre o <b>rendimento líquido</b>:',3],['o que sobra depois do imposto.',2],['Me segue que eu explico cada investimento! 🐷',3]]},
];"""

def tile(id_, txt, col):
    return (f'<g id="{id_}" filter="url(#soft)"><rect x="-95" y="-58" width="190" height="116" rx="24" fill="url(#gWhiteCard)" stroke="#d9c3a0" stroke-width="4"/>'
            f'<text x="0" y="4" text-anchor="middle" dominant-baseline="central" {FT} font-size="58" fill="{col}">{txt}</text></g>')

def badge(id_, top, bottom):
    return (f'<g id="{id_}" filter="url(#soft)"><circle r="95" fill="url(#gGreen)" stroke="#16a34a" stroke-width="6"/>'
            f'<text x="0" y="-22" text-anchor="middle" dominant-baseline="central" {FT} font-size="54" fill="#fff">{top}</text>'
            f'<text x="0" y="36" text-anchor="middle" dominant-baseline="central" {FT} font-size="46" fill="#fff">{bottom}</text></g>')

HOUSE = ('<g id="house" filter="url(#soft)">'
         '<rect x="70" y="-250" width="40" height="90" fill="#9c5b45"/>'
         '<path d="M-180 -110 L0 -270 L180 -110 Z" fill="url(#gRed)" stroke="#8c1016" stroke-width="6" stroke-linejoin="round"/>'
         '<rect x="-145" y="-112" width="290" height="232" rx="10" fill="url(#gWhiteCard)" stroke="#d9c3a0" stroke-width="5"/>'
         '<rect x="-115" y="-80" width="70" height="66" rx="8" fill="#9fd3f7" stroke="#5aa9f0" stroke-width="4"/>'
         '<rect x="45" y="-80" width="70" height="66" rx="8" fill="#9fd3f7" stroke="#5aa9f0" stroke-width="4"/>'
         '<rect x="-38" y="20" width="76" height="100" rx="10" fill="#8a5a3c"/><circle cx="22" cy="72" r="6" fill="#f4c430"/></g>')
TOWER = ('<g id="tower" filter="url(#soft)"><rect x="-70" y="-330" width="140" height="330" rx="10" fill="#d8c3a8" stroke="#b89f80" stroke-width="5"/>'
         + "".join(f'<rect x="{x}" y="{y}" width="34" height="34" rx="5" fill="#9fd3f7"/>' for y in range(-300, -20, 60) for x in (-48, 14))
         + '</g>')
PLANT = ('<g id="plant"><ellipse cx="0" cy="0" rx="170" ry="34" fill="#8a5a3c"/>'
         '<g id="plantUp"><path d="M0 0 C 0 -80 -10 -160 0 -250" stroke="#16a34a" stroke-width="16" fill="none" stroke-linecap="round"/>'
         '<ellipse cx="-60" cy="-110" rx="70" ry="30" fill="url(#gGreen)" transform="rotate(-25 -60 -110)"/>'
         '<ellipse cx="60" cy="-170" rx="70" ry="30" fill="url(#gGreen)" transform="rotate(25 60 -170)"/>'
         + "".join(f'<ellipse cx="{dx}" cy="{-250-dy}" rx="14" ry="24" fill="url(#gGold)"/>' for dx, dy in [(-16, 10), (16, 10), (-16, 50), (16, 50), (0, 85)])
         + '</g></g>')

PROPS = f"""
  <g id="q1" opacity="0">
    {tile("tCDB", "CDB", "#e2333a")}{tile("tLCI", "LCI", "#1d4ed8")}{tile("tLCA", "LCA", "#16a34a")}{tile("tFGC", "FGC", "#b47f0b")}
  </g>
  <g id="q2" opacity="0">
    {bank("bankQ2")}
    {coin("coinQ2")}
    {pill("jurosQ2", "juros ✅", 260, "url(#gGreen)", "#fff", 42, "#16a34a")}
    {pill("irQ2", "IR 💸", 220, "url(#gRed)", "#fff", 42, "#8c1016")}
  </g>
  <g id="q3" opacity="0">
    {TOWER}
    {HOUSE}
    {coin("coinQ3")}
    {badge("irQ3", "IR", "0%")}
  </g>
  <g id="q4" opacity="0">
    {PLANT}
    {coin("coinQ4")}
    {badge("irQ4", "IR", "0%")}
    {pill("prazoQ4", "⏳ prazo mínimo", 400, "url(#gWhiteCard)", "#3b2a22", 40)}
  </g>
  <g id="q5" opacity="0">
    {pill("q5CDB", "CDB", 160, fs=40)}{pill("q5LCI", "LCI", 160, fs=40)}{pill("q5LCA", "LCA", 160, fs=40)}
    {shield("shieldQ5", "FGC", "até", "R$ 250 mil")}
    {pill("cpfQ5", "por CPF, por banco", 420, "url(#gWhiteCard)", "#3b2a22", 36)}
  </g>
  <g id="q6" opacity="0">
    <g id="barCdb" filter="url(#soft)"><rect id="barCdbR" x="-75" y="-1" width="150" height="1" rx="18" fill="url(#gGold)" stroke="#b47f0b" stroke-width="5"/>
      <rect id="barCdbIR" x="-75" y="-1" width="150" height="1" rx="10" fill="url(#gRed)" opacity="0"/>
      <text id="barCdbIRt" x="0" y="0" text-anchor="middle" dominant-baseline="central" {FT} font-size="34" fill="#fff" opacity="0">−IR</text>
      <text id="barCdbT" x="0" y="0" text-anchor="middle" {FM} font-size="36" fill="#7a3b2e">CDB 100%</text></g>
    <g id="barLci" filter="url(#soft)"><rect id="barLciR" x="-75" y="-1" width="150" height="1" rx="18" fill="url(#gGreen)" stroke="#16a34a" stroke-width="5"/>
      <text id="barLciT" x="0" y="0" text-anchor="middle" {FM} font-size="36" fill="#16a34a">LCI 90%</text></g>
  </g>
"""

DRAW = r"""
  if(s.prop==='q1'){
    [['tCDB',0.2,190,760],['tLCI',0.45,890,760],['tLCA',0.7,170,1160],['tFGC',0.95,910,1160]].forEach(([id,st,x,y],i)=>
      tr(id,x,y+Math.sin(t*2+i)*14,pin(st),Math.sin(t*1.5+i)*6));
  }
  if(s.prop==='q2'){
    tr('bankQ2',800,1000,0.6*pin(0.2));
    const u=clamp(((lt-0.6)%1.8)/1.2), e=easeInOut(u);
    tr('coinQ2',lerp(560,800,e),lerp(1150,960,e)-Math.sin(e*Math.PI)*160,(lt>0.6&&lt<c1&&u<1)?1:0,e*360);
    tr('jurosQ2',800,1300,pin(c1)); tr('irQ2',800,690,pin(c2),-4);
  }
  if(s.prop==='q3'){
    tr('house',790,1180,0.85*pin(0.2)); tr('tower',975,1300,0.8*pin(c1+0.3));
    const u=clamp((lt-0.5)/1.0), e=easeInOut(u);
    tr('coinQ3',lerp(560,790,e),lerp(1150,1060,e)-Math.sin(e*Math.PI)*180,(lt>0.5&&u<1)?1:0,e*360);
    tr('irQ3',800,700,pin(c2));
  }
  if(s.prop==='q4'){
    tr('plant',800,1260,pin(0.2));
    $('plantUp').setAttribute('transform',`scale(1,${easeOutBack(clamp((lt-c1)/0.9))})`);
    const u=clamp((lt-0.3)/0.9), e=easeInOut(u);
    tr('coinQ4',lerp(560,800,e),lerp(1150,1240,e)-Math.sin(e*Math.PI)*160,(lt>0.3&&u<1)?1:0,e*360);
    tr('irQ4',800,700,pin(c2)); tr('prazoQ4',800,1340,pin(c2+1.2));
  }
  if(s.prop==='q5'){
    tr('q5CDB',630,720,pin(0.2)); tr('q5LCI',800,720,pin(0.4)); tr('q5LCA',970,720,pin(0.6));
    tr('shieldQ5',800,1020+Math.sin(t*2)*6,0.95*pin(c1)); tr('cpfQ5',800,1300,pin(c2));
  }
  if(s.prop==='q6'){
    const by=1380, cut=c1+2.0;
    const g1=400*easeOut(clamp((lt-c1)/1.0)); const shrink=easeInOut(clamp((lt-cut)/0.8));
    const hC=g1-60*shrink, hL=360*easeOut(clamp((lt-c2)/1.0));
    tr('barCdb',165,by); tr('barLci',915,by);
    $('barCdbR').setAttribute('y',-Math.max(1,hC)); $('barCdbR').setAttribute('height',Math.max(1,hC));
    const showIR=lt>cut-0.6 && shrink<1; const irH=60*(1-shrink);
    $('barCdbIR').setAttribute('y',-hC-irH); $('barCdbIR').setAttribute('height',Math.max(1,irH)); $('barCdbIR').setAttribute('opacity',showIR?1:0);
    $('barCdbIRt').setAttribute('y',-hC-irH/2); $('barCdbIRt').setAttribute('opacity',showIR&&irH>30?1:0);
    $('barCdbT').textContent = lt>cut+0.4 ? 'CDB ~85%' : 'CDB 100%';
    $('barCdbT').setAttribute('y',-Math.max(hC, g1)-24); $('barCdbT').setAttribute('opacity',g1>5?1:0);
    $('barLciR').setAttribute('y',-Math.max(1,hL)); $('barLciR').setAttribute('height',Math.max(1,hL));
    $('barLciR').setAttribute('opacity',hL>3?1:0); $('barCdbR').setAttribute('opacity',hC>3?1:0);
    $('barLciT').setAttribute('y',-hL-24); $('barLciT').setAttribute('opacity',hL>5?1:0);
  }
"""

build(SCENES, PROPS, DRAW, ["q1", "q2", "q3", "q4", "q5", "q6"], HERE / "versao1-html" / "index.original.html")
