# Gera versao1-html/index.original.html deste vídeo a partir do molde (projetos/porquinho-base/molde.py).
# Roteiro do pacote (roteiros-reels.md, 19/12 18h): "3 números antes de comprar o presente".
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "porquinho-base"))
from molde import FT, FM, build, card, pill
from simples import std_draw, calc, bigtxt

SCENES = r"""const SCENES = [
  {bg:'b1', head:'3 NÚMEROS', sub:'antes de comprar o presente', big:'', pose:'point', prop:'h0', pig:{x:780,y:1400,s:1.15},
   chunks:[['O presente <b>acaba</b>.',1.3],['A parcela <b>fica</b>.',1.5]]},
  {bg:'b6', head:'1. TOTAL', sub:'pra todos os presentes', big:'', pose:'present', prop:'k1', pig:{x:250,y:1390,s:1.15},
   chunks:[['Antes de comprar, defina o primeiro número:',2.2],['o <b>total</b> que você pode gastar com todos os presentes.',2.8]]},
  {bg:'b5', head:'2. LIMITE', sub:'por pessoa', big:'', pose:'point', prop:'k2', pig:{x:780,y:1390,s:1.2},
   chunks:[['Segundo número: o <b>limite por pessoa</b>.',2],['Sem limite, cada compra parece pequena,',2],['mas a <b>soma</b> cobra depois.',1.6]]},
  {bg:'b3', head:'3. ZERO', sub:'parcelas novas', big:'', pose:'present', prop:'k3', pig:{x:250,y:1390,s:1.15},
   chunks:[['Terceiro número: <b>zero</b>.',1.6],['Zero parcelas novas para pagar o Natal',2],['em janeiro, fevereiro e março.',1.8]]},
  {bg:'b1', head:'NATAL BOM', sub:'sem fatura ruim', big:'LIMITE?', pose:'open', prop:'p7', pig:{x:540,y:1400,s:1.22},
   chunks:[['Natal bom não precisa virar <b>fatura ruim</b>.',2.4],['Você já definiu seu limite ou vai decidir na loja?',2.6],['Me segue! 🐷',1]]},
];"""

PROPS = f"""
  <g id="h0" opacity="0">
    {bigtxt("g0", "🎁", 260)}
    {calc("f0", "fatura", "3x R$ 200", "jan · fev · mar", 60, 440, 330).replace('fill="#16a34a">jan', 'fill="#e11d48">jan')}
  </g>
  <g id="k1" opacity="0">
    {calc("c1", "número 1", "TOTAL", "R$ ___", 80, 400, 340)}
    {pill("e1a", "🎁 todos os presentes", 420, "url(#gWhiteCard)", "#3b2a22", 34)}
    {pill("e1b", "decide antes da loja", 400, "url(#gGreen)", "#fff", 34, "#16a34a")}
  </g>
  <g id="k2" opacity="0">
    {calc("c2", "número 2", "LIMITE", "por pessoa", 80, 400, 340)}
    {pill("e2a", "🎁 + 🎁 + 🎁 + 🎁", 400, "url(#gWhiteCard)", "#3b2a22", 36)}
    {pill("e2b", "= fatura grande", 340, "url(#gRed)", "#fff", 36, "#8c1016")}
  </g>
  <g id="k3" opacity="0">
    {bigtxt("z3", "0", 300, "#16a34a")}
    {pill("e3a", "parcelas novas", 320, "url(#gWhiteCard)", "#3b2a22", 38)}
    {pill("e3b", "🚫 jan · fev · mar", 380, "url(#gRed)", "#fff", 36, "#8c1016")}
  </g>
"""

DRAW = r"""
  if(s.prop==='h0'){ const k=easeOut(clamp((lt-c1+0.2)/0.5));
    tr('g0',290,1000+Math.sin(t*3)*8,pin(0)*(1-k)+0.0001,(1-k)*Math.sin(t*6)*6);
    tr('f0',290,1000,k+0.0001,(1-k)*-20); }
""" + std_draw("k1", "c1", "e1a", "e1b", x=800) + std_draw("k2", "c2", "e2a", "e2b", x=285) + std_draw("k3", "z3", "e3a", "e3b", x=800)

build(SCENES, PROPS, DRAW, ["h0", "k1", "k2", "k3"], HERE / "versao1-html" / "index.original.html")
