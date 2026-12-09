# Gera versao1-html/index.original.html deste vídeo a partir do molde (projetos/porquinho-base/molde.py).
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "porquinho-base"))
from molde import FT, FM, bank, build, card, coin, pill, shield

SCENES = r"""const SCENES = [
  {bg:'b1', head:'TESOURO DIRETO', sub:'', big:'', pose:'point', prop:null, pig:{x:540,y:1380,s:1.5},
   chunks:[['Sabia que você pode <b>emprestar dinheiro pro governo</b>?',2.8],['E ainda ganhar <b>juros</b> com isso?',1.8],['É o Tesouro Direto! Bora entender. 🐷',2.2]]},
  {bg:'b2', head:'VOCÊ EMPRESTA PRO GOVERNO', sub:'', big:'', pose:'present', prop:'r2', pig:{x:300,y:1390,s:1.25},
   chunks:[['No <b>Tesouro Direto</b>, você compra <b>títulos públicos</b>.',2.8],['O governo usa o dinheiro e te devolve com <b>juros</b>.',3],['É considerado o investimento <b>mais seguro do país</b>.',2.8]]},
  {bg:'b3', head:'TESOURO SELIC', sub:'acompanha a Selic', big:'', pose:'point', prop:'r3', pig:{x:780,y:1390,s:1.2},
   chunks:[['O <b>Tesouro Selic</b> rende a taxa Selic.',2.4],['Ele quase não oscila,',1.4],['por isso é ótimo pra <b>reserva de emergência</b>.',2.6]]},
  {bg:'b5', head:'TESOURO PREFIXADO', sub:'taxa travada', big:'', pose:'present', prop:'r4', pig:{x:300,y:1390,s:1.25},
   chunks:[['No <b>Prefixado</b>, você já sabe a taxa na hora da compra.',3],['Se levar até o vencimento,',1.6],['recebe exatamente o combinado. 🔒',2.2]]},
  {bg:'b2', head:'TESOURO IPCA+', sub:'inflação + juros', big:'', pose:'present', prop:'r5', pig:{x:300,y:1390,s:1.25},
   chunks:[['Já o <b>IPCA+</b> paga a <b>inflação</b>',2.2],['<b>mais</b> uma taxa fixa.',1.4],['Protege seu poder de compra: bom pra <b>longo prazo</b> e aposentadoria.',3.6]]},
  {bg:'b6', head:'CUIDADO!', sub:'vender antes do prazo', big:'', pose:'point', prop:'r6', pig:{x:780,y:1390,s:1.2},
   chunks:[['Mas atenção:',1.2],['se vender Prefixado ou IPCA+ <b>antes do vencimento</b>,',3],['o preço pode estar <b>mais baixo</b> e você pode perder dinheiro. ⚠️',3.4]]},
  {bg:'b1', head:'COMO COMEÇAR', sub:'a partir de uns', big:'R$ 30', pose:'thumb', prop:'p7', pig:{x:540,y:1400,s:1.22},
   chunks:[['Dá pra começar com <b>pouco dinheiro</b>, a partir de uns <b>R$ 30</b>,',3.2],['pelo app do seu banco ou corretora.',2.2],['Me segue que eu explico cada investimento! 🐷',3]]},
];"""

def chart(id_, line_id, d, label, color):
    inner = (f'<path d="M-190 160 L210 160 M-190 160 L-190 -170" stroke="#d9c3a0" stroke-width="6" stroke-linecap="round"/>'
             f'<path id="{line_id}" d="{d}" fill="none" stroke="{color}" stroke-width="12" stroke-linejoin="round" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1"/>'
             f'<circle cx="-150" cy="-178" r="14" fill="{color}"/><text x="-126" y="-176" dominant-baseline="central" {FM} font-size="34" fill="#3b2a22">{label}</text>')
    return card(id_, inner)

LOCK = ('<g id="lockR4" filter="url(#soft)"><path d="M-80 -60 L-80 -130 Q-80 -210 0 -210 Q80 -210 80 -130 L80 -60" fill="none" stroke="#8a8f99" stroke-width="30" stroke-linecap="round"/>'
        '<rect x="-140" y="-80" width="280" height="230" rx="36" fill="url(#gGold)" stroke="#b47f0b" stroke-width="6"/>'
        f'<text x="0" y="38" text-anchor="middle" dominant-baseline="central" {FT} font-size="120" fill="#8a5d06">%</text></g>')
WARN = ('<g id="warnR6" filter="url(#soft)"><path d="M0 -110 L120 100 L-120 100 Z" fill="#f4c430" stroke="#b47f0b" stroke-width="10" stroke-linejoin="round"/>'
        f'<text x="0" y="30" text-anchor="middle" dominant-baseline="central" {FT} font-size="110" fill="#3b2a22">!</text></g>')

PROPS = f"""
  <g id="r2" opacity="0">
    {bank("govR2", flag=True)}
    {coin("coinR2a")}{coin("coinR2b")}
    {pill("jurosR2", "+ juros", 230, "url(#gGreen)", "#fff", 42, "#16a34a")}
    {pill("seguroR2", "🛡️ mais seguro", 360, "url(#gWhiteCard)", "#3b2a22", 40)}
  </g>
  <g id="r3" opacity="0">
    {chart("chartR3", "lnR3", "M-180 100 C -100 92 -40 70 20 40 S 140 -40 200 -70", "Tesouro Selic", "#f4c430")}
    {pill("reservaR3", "🆘 reserva de emergência", 470, "url(#gWhiteCard)", "#3b2a22", 34)}
  </g>
  <g id="r4" opacity="0">
    {LOCK}
    {pill("vencR4", "📅 até o vencimento", 420, "url(#gWhiteCard)", "#3b2a22", 36)}
    {pill("okR4", "✅ o combinado", 340, "url(#gGreen)", "#fff", 40, "#16a34a")}
  </g>
  <g id="r5" opacity="0">
    <g id="blkIpca" filter="url(#soft)"><rect x="-130" y="-200" width="260" height="200" rx="22" fill="url(#gRed)" stroke="#8c1016" stroke-width="5"/>
      <text x="0" y="-100" text-anchor="middle" dominant-baseline="central" {FT} font-size="56" fill="#fff">IPCA</text></g>
    <g id="blkJuros" filter="url(#soft)"><rect x="-130" y="-130" width="260" height="130" rx="22" fill="url(#gGold)" stroke="#b47f0b" stroke-width="5"/>
      <text x="0" y="-65" text-anchor="middle" dominant-baseline="central" {FT} font-size="50" fill="#5a3d05">+ juros</text></g>
    {pill("poderR5", "🛒 poder de compra", 400, "url(#gWhiteCard)", "#3b2a22", 38)}
  </g>
  <g id="r6" opacity="0">
    {chart("chartR6", "lnR6", "M-180 20 L-120 -60 L-60 10 L0 -90 L60 60 L120 -20 L200 110", "preço do título", "#e2333a")}
    {WARN}
    <g id="dipR6"><circle r="26" fill="none" stroke="#e2333a" stroke-width="8"/></g>
  </g>
"""

DRAW = r"""
  if(s.prop==='r2'){
    tr('govR2',800,1050,0.6*pin(0.2));
    const u=clamp(((lt-0.6)%1.8)/1.2), e=easeInOut(u);
    tr('coinR2a',lerp(560,800,e),lerp(1150,1010,e)-Math.sin(e*Math.PI)*160,(lt>0.6&&lt<c1&&u<1)?1:0,e*360);
    const u2=clamp(((lt-c1-0.3)%1.8)/1.2), e2=easeInOut(u2);
    tr('coinR2b',lerp(800,560,e2),lerp(1010,1150,e2)-Math.sin(e2*Math.PI)*160,(lt>c1+0.3&&lt<c2&&u2<1)?1.15:0,-e2*360);
    tr('jurosR2',800,760,pin(c1+0.2)); tr('seguroR2',800,1320,pin(c2));
  }
  if(s.prop==='r3'){
    tr('chartR3',300,1000+Math.sin(t*2)*8,pin(0.2));
    $('lnR3').setAttribute('stroke-dashoffset',1-easeOut(clamp((lt-0.5)/2.0)));
    tr('reservaR3',300,1320,pin(c2));
  }
  if(s.prop==='r4'){
    tr('lockR4',800,980+Math.sin(t*2)*6,0.9*pin(0.2),Math.sin(t*1.4)*3);
    tr('vencR4',800,720,pin(c1)); tr('okR4',800,1300,pin(c2));
  }
  if(s.prop==='r5'){
    const by=1330;
    $('blkIpca').setAttribute('transform',`translate(800,${by}) scale(1,${easeOutBack(clamp((lt-0.3)/0.6))})`);
    const k=easeOutBack(clamp((lt-c1)/0.6));
    $('blkJuros').setAttribute('transform',`translate(800,${by-200-(1-k)*160}) scale(${k})`);
    tr('poderR5',800,700,pin(c2));
  }
  if(s.prop==='r6'){
    tr('warnR6',300,700,0.8*pin(0.1),Math.sin(t*6)*4);
    tr('chartR6',300,1090,0.95*pin(c1-0.2));
    $('lnR6').setAttribute('stroke-dashoffset',1-easeOut(clamp((lt-c1)/2.0)));
    tr('dipR6',300+60*0.95,1090+60*0.95,pin(c2)*(1+0.08*Math.sin(t*8)));
  }
"""

build(SCENES, PROPS, DRAW, ["r2", "r3", "r4", "r5", "r6"], HERE / "versao1-html" / "index.original.html")
