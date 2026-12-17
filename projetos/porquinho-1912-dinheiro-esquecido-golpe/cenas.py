# Gera versao1-html/index.original.html deste vídeo a partir do molde (projetos/porquinho-base/molde.py).
# Roteiro do pedido 18-31/12/2026. Consulta oficial: valoresareceber.bcb.gov.br (Banco Central). O BC não cobra taxa e não manda link.
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "porquinho-base"))
from molde import FT, FM, build, card, pill, shield
from simples import std_draw, bigtxt, warn

SCENES = r"""const SCENES = [
  {bg:'b1', head:'DINHEIRO ESQUECIDO', sub:'ou golpe?', big:'', pose:'point', prop:'h0', pig:{x:250,y:1400,s:1.1},
   chunks:[['Te mandaram link de <b>dinheiro esquecido</b>? <b>Para.</b>',2.6]]},
  {bg:'b6', head:'O SITE OFICIAL', sub:'do Banco Central', big:'', pose:'point', prop:'k1', pig:{x:780,y:1390,s:1.2},
   chunks:[['O lugar oficial pra consultar',1.8],['é o site <b>Valores a Receber</b>, do Banco Central.',2.8]]},
  {bg:'b5', head:'PEDIU TAXA?', sub:'', big:'GOLPE', pose:'point', prop:'k2', pig:{x:250,y:1390,s:1.15},
   chunks:[['Ninguém cobra <b>taxa</b> pra liberar dinheiro esquecido.',2.8],['Pediu Pix antes? <b>É golpe.</b>',2]]},
  {bg:'b3', head:'NÃO CLIQUE', sub:'em link de WhatsApp ou SMS', big:'', pose:'point', prop:'k3', pig:{x:780,y:1390,s:1.2},
   chunks:[['E não clique em link que chega por <b>WhatsApp</b> ou <b>SMS</b>.',3]]},
  {bg:'b1', head:'MANDA PRA', sub:'', big:'QUEM?', pose:'open', prop:'p7', pig:{x:540,y:1400,s:1.22},
   chunks:[['Manda esse vídeo pra quem precisa',2],['e me segue! 🐷',1.4]]},
];"""

PROPS = f"""
  <g id="h0" opacity="0">
    {bigtxt("q0", "💰 ou 🎣", 120, "#3b2a22", 0)}
    {bigtxt("q1", "?", 220, "#e11d48", 0)}
  </g>
  <g id="k1" opacity="0">
    {shield("s1", "✓", "Banco Central", "OFICIAL")}
    {pill("e1a", "Valores a Receber", 380, "url(#gWhiteCard)", "#3b2a22", 38)}
    {pill("e1b", "valoresareceber.bcb.gov.br", 520, "url(#gGreen)", "#fff", 30, "#16a34a")}
  </g>
  <g id="k2" opacity="0">
    {warn("w2")}
    {pill("e2a", "💸 taxa pra liberar", 380, "url(#gWhiteCard)", "#3b2a22", 36)}
    {pill("e2b", "🚫 Pix antes = golpe", 400, "url(#gRed)", "#fff", 36, "#8c1016")}
  </g>
  <g id="k3" opacity="0">
    {pill("m3", "🔗 link suspeito", 360, "url(#gRed)", "#fff", 40, "#8c1016")}
    {pill("e3a", "💬 WhatsApp", 300, "url(#gWhiteCard)", "#3b2a22", 40)}
    {pill("e3b", "📱 SMS", 220, "url(#gWhiteCard)", "#3b2a22", 40)}
  </g>
"""

DRAW = r"""
  if(s.prop==='h0'){ tr('q0',740,900,pin(0)); tr('q1',740,1120,pin(0.15),Math.sin(t*3)*6); }
""" + std_draw("k1", "s1", "e1a", "e1b", x=285, main_scale=1.4) + std_draw("k2", "w2", "e2a", "e2b", x=800) + \
    std_draw("k3", "m3", "e3a", "e3b", x=285).replace("pin(c2)", "pin(0.5)").replace("pin(c1)", "pin(0.3)")

build(SCENES, PROPS, DRAW, ["h0", "k1", "k2", "k3"], HERE / "versao1-html" / "index.original.html")
