# Gera versao1-html/index.original.html deste vídeo a partir do molde (projetos/porquinho-base/molde.py).
# Roteiro da usuária (17/12/2026): "Um porquinho pra cada sonho".
# Tesouro Reserva: lançado em 11/05/2026 (Tesouro Nacional, B3, BB), atrelado à Selic, resgate 24x7 via Pix (inclusive fim de semana).
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "porquinho-base"))
from molde import FT, FM, build, card, pill
from simples import std_draw, cofrinho

# cofrinhos: (id, corpo, contorno, rótulo)
C = [("c1", "#f87171", "#b91c1c", "🚨"), ("c2", "#fbbf24", "#b45309", "📅"), ("c3", "#60a5fa", "#1d4ed8", "🚗"), ("c4", "#4ade80", "#15803d", "🏠")]

SCENES = r"""const SCENES = [
  {bg:'b1', head:'TUDO NUM LUGAR?', sub:'', big:'ERRADO', pose:'point', prop:'h0', pig:{x:250,y:1400,s:1.1},
   chunks:[['Seu dinheiro tá todo no <b>mesmo lugar</b>?',2.2],['<b>Errado!</b> 🐷',1.2]]},
  {bg:'b6', head:'EMERGÊNCIA', sub:'pra imprevisto: sai NA HORA', big:'', pose:'point', prop:'k1', pig:{x:780,y:1390,s:1.2},
   chunks:[['Esse aqui é pro <b>pneu furado</b> e pro <b>celular quebrado</b>.',2.8],['Tem que dar pra sacar em qualquer dia, até no <b>fim de semana</b>.',3.2]]},
  {bg:'b5', head:'ESTE ANO', sub:'pra IPVA, férias, material escolar', big:'', pose:'present', prop:'k2', pig:{x:250,y:1390,s:1.15},
   chunks:[['Esse é pro que você <b>já sabe que vem</b>.',2],['Rendendo pelo menos <b>100% do CDI</b> e com resgate fácil.',3]]},
  {bg:'b3', head:'DE 2 A 5 ANOS', sub:'pra carro, reforma, viagem grande', big:'', pose:'point', prop:'k3', pig:{x:780,y:1390,s:1.2},
   chunks:[['Aqui você já sabe <b>a data</b>.',1.6],['Dá pra <b>travar uma taxa</b> e esperar.',2]]},
  {bg:'b2', head:'FUTURO', sub:'pra casa própria e aposentadoria', big:'', pose:'present', prop:'k4', pig:{x:250,y:1390,s:1.15},
   chunks:[['Esse é o porquinho',1.2],['que não pode perder pra <b>inflação</b>.',2]]},
  {bg:'b1', head:'DINHEIRO SEM MISSÃO', sub:'', big:'SOME', pose:'open', prop:'p7', pig:{x:540,y:1400,s:1.22},
   chunks:[['Dinheiro sem missão <b>some</b>.',1.8],['Me segue pra mais dicas! 🐷',2]]},
];"""

small = "".join(cofrinho(f"g{c[0]}", c[1], c[2], c[3], 70) for c in C)
PROPS = f"""
  <g id="h0" opacity="0">
    {cofrinho("big0", "#f4a3b4", "#d9748a", "R$", 90)}
    {small}
  </g>
  <g id="k1" opacity="0">
    {cofrinho("m1", C[0][1], C[0][2], "🚨", 80)}
    {pill("e1a", "Tesouro Reserva", 340, "url(#gWhiteCard)", "#3b2a22", 38)}
    {pill("e1b", "Tesouro Selic", 300, "url(#gWhiteCard)", "#3b2a22", 38)}
  </g>
  <g id="k2" opacity="0">
    {cofrinho("m2", C[1][1], C[1][2], "📅", 80)}
    {pill("e2a", "caixinha", 220, "url(#gWhiteCard)", "#3b2a22", 40)}
    {pill("e2b", "CDB com liquidez diária", 440, "url(#gWhiteCard)", "#3b2a22", 34)}
  </g>
  <g id="k3" opacity="0">
    {cofrinho("m3", C[2][1], C[2][2], "🚗", 80)}
    {pill("e3a", "CDB", 160, "url(#gWhiteCard)", "#3b2a22", 40)}
    {pill("e3b", "Tesouro Prefixado", 360, "url(#gWhiteCard)", "#3b2a22", 38)}
  </g>
  <g id="k4" opacity="0">
    {cofrinho("m4", C[3][1], C[3][2], "🏠", 80)}
    {pill("e4a", "Tesouro IPCA+", 300, "url(#gGreen)", "#fff", 40, "#16a34a")}
    {pill("e4b", "📈 ganha da inflação", 380, "url(#gWhiteCard)", "#3b2a22", 36)}
  </g>
"""

DRAW = r"""
  if(s.prop==='h0'){
    // o cofre único treme e, na 2ª fala, se divide em 4 cofrinhos
    const sp=c1-0.15, k=easeOut(clamp((lt-sp)/0.6));
    const shake = lt<sp ? Math.sin(t*40)*Math.min(1,lt/Math.max(sp,0.1))*6 : 0;
    tr('big0',760+shake,1000,0.95*pin(0.1)*(1-k)+0.0001,shake*0.6);
    const pos=[[640,800],[910,800],[640,1090],[910,1090]];
    ['gc1','gc2','gc3','gc4'].forEach((id,i)=>{ const kk=easeOut(clamp((lt-sp-i*0.08)/0.6));
      tr(id,760+(pos[i][0]-760)*kk,1000+(pos[i][1]-1000)*kk,0.7*kk+0.0001,(1-kk)*30*(i%2?1:-1)); });
  }
""" + "".join(std_draw(f"k{i}", f"m{i}", f"e{i}a", f"e{i}b", x=(285 if i % 2 else 800)) for i in range(1, 5))

build(SCENES, PROPS, DRAW, ["h0", "k1", "k2", "k3", "k4"], HERE / "versao1-html" / "index.original.html")
