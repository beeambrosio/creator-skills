# Gera versao1-html/index.original.html deste vídeo a partir do molde (projetos/porquinho-base/molde.py).
# Roteiro do pedido 18-31/12/2026. Fato (07/12/2026): o governo anunciou cobrança de IOF sobre NOVAS aplicações em
# LCI, LCA, CRI, CRA e debêntures incentivadas, por decreto; quem já tem mantém as condições contratadas. Decreto ainda não publicado.
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "porquinho-base"))
from molde import FT, FM, build, card, pill, shield
from simples import std_draw, bigtxt

SCENES = r"""const SCENES = [
  {bg:'b1', head:'VÃO PAGAR IMPOSTO?', sub:'', big:'', pose:'point', prop:'h0', pig:{x:250,y:1400,s:1.1},
   chunks:[['Tem <b>LCI</b> ou <b>LCA</b>? Calma.',2]]},
  {bg:'b6', head:'SÓ APLICAÇÕES NOVAS', sub:'anúncio do governo', big:'', pose:'point', prop:'k1', pig:{x:780,y:1390,s:1.2},
   chunks:[['O governo anunciou cobrança',1.8],['nas aplicações <b>novas</b> nesses títulos.',2.4]]},
  {bg:'b5', head:'QUEM JÁ TEM', sub:'nada muda', big:'', pose:'present', prop:'k2', pig:{x:250,y:1390,s:1.15},
   chunks:[['Quem já tem continua com a <b>regra de hoje</b> até o vencimento.',3.4],['O detalhe final ainda depende da <b>regra oficial</b>.',3]]},
  {bg:'b3', head:'ANTES DE APLICAR', sub:'compare tudo já sem o imposto', big:'', pose:'point', prop:'k3', pig:{x:780,y:1390,s:1.2},
   chunks:[['Antes de aplicar, compare com <b>CDB</b> e <b>Tesouro</b>,',2.6],['já descontando o imposto.',1.8]]},
  {bg:'b1', head:'NÃO ESQUEÇA', sub:'', big:'SALVA', pose:'open', prop:'p7', pig:{x:540,y:1400,s:1.22},
   chunks:[['Salva pra conferir depois',1.6],['e me segue! 🐷',1.4]]},
];"""

escudo = ('<g id="s2" filter="url(#soft)">'
  '<path d="M0 -150 L130 -105 L130 0 Q130 105 0 160 Q-130 105 -130 0 L-130 -105 Z" fill="url(#gGreen)" stroke="#16a34a" stroke-width="6" stroke-linejoin="round"/>'
  f'<text x="0" y="-80" text-anchor="middle" dominant-baseline="central" {FT} font-size="60" fill="#fff">✓</text>'
  f'<text x="0" y="-18" text-anchor="middle" dominant-baseline="central" {FM} font-size="27" fill="#fff">quem já tem:</text>'
  f'<text x="0" y="30" text-anchor="middle" dominant-baseline="central" {FT} font-size="38" fill="#fff">regra</text>'
  f'<text x="0" y="76" text-anchor="middle" dominant-baseline="central" {FT} font-size="38" fill="#fff">de hoje</text></g>')

PROPS = f"""
  <g id="h0" opacity="0">
    {bigtxt("q0", "LCI e LCA", 92, "#3b2a22", -120)}
    {bigtxt("q1", "?", 260, "#e11d48", 90)}
  </g>
  <g id="k1" opacity="0">
    {pill("n1", "🆕 aplicação nova", 360, "url(#gRed)", "#fff", 40, "#8c1016")}
    {pill("e1a", "📢 cobrança anunciada", 420, "url(#gWhiteCard)", "#3b2a22", 34)}
    {pill("e1b", "LCI · LCA · CRI · CRA", 420, "url(#gWhiteCard)", "#3b2a22", 34)}
  </g>
  <g id="k2" opacity="0">
    {escudo}
    {pill("e2a", "até o vencimento", 360, "url(#gWhiteCard)", "#3b2a22", 34)}
    {pill("e2b", "⏳ regra oficial pendente", 440, "url(#gWhiteCard)", "#3b2a22", 32)}
  </g>
  <g id="k3" opacity="0">
    {pill("m3", "LCI / LCA", 300, "url(#gWhiteCard)", "#3b2a22", 44)}
    {pill("e3a", "CDB", 220, "url(#gWhiteCard)", "#3b2a22", 44)}
    {pill("e3b", "Tesouro", 260, "url(#gGreen)", "#fff", 44, "#16a34a")}
  </g>
"""

DRAW = r"""
  if(s.prop==='h0'){ tr('q0',740,880,pin(0)); tr('q1',740,1080,pin(0.15),Math.sin(t*3)*6); }
""" + std_draw("k1", "n1", "e1a", "e1b", x=285) + std_draw("k2", "s2", "e2a", "e2b", x=800, main_scale=1.5) + std_draw("k3", "m3", "e3a", "e3b", x=285)

build(SCENES, PROPS, DRAW, ["h0", "k1", "k2", "k3"], HERE / "versao1-html" / "index.original.html")
