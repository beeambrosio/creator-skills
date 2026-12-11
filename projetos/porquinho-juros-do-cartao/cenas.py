# Gera versao1-html/index.original.html deste vídeo a partir do molde (projetos/porquinho-base/molde.py).
# Fonte: Banco Central, SGS série 25477 (rotativo total, % ao mês): 15,19% em out/2026 -> (1,1519^12 - 1) = 446% ao ano.
# R$ 1.000 a 15,19% ao mês: R$ 2.028 em 5 meses; Lei 14.690/2023: juros e encargos do rotativo limitados a 100% da dívida.
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "porquinho-base"))
from molde import FT, FM, build, card, pill
from simples import std_draw, calc, bar, GROWBAR_JS

SCENES = r"""const SCENES = [
  {bg:'b1', head:'JUROS DO CARTÃO', sub:'', big:'', pose:'point', prop:null, pig:{x:540,y:1380,s:1.5},
   chunks:[['Por que a dívida do cartão <b>cresce tão rápido</b>?',2.6],['Por causa do <b>rotativo</b>,',1.6],['um dos juros mais caros do Brasil. 🐷',2.2]]},
  {bg:'b2', head:'O ROTATIVO', sub:'', big:'', pose:'present', prop:'k2', pig:{x:300,y:1390,s:1.25},
   chunks:[['Se você paga só uma parte da fatura,',2.2],['o resto vira <b>rotativo</b>',1.6],['e começa a cobrar <b>juros</b>.',1.8]]},
  {bg:'b6', head:'A TAXA', sub:'Banco Central, out/2026', big:'', pose:'low', prop:'k3', pig:{x:780,y:1390,s:1.2},
   chunks:[['Em outubro de 2026, a taxa média foi de <b>15% ao mês</b>.',3.2],['Isso dá mais de <b>440% ao ano</b>!',2.2],['É juros sobre juros contra você. 😱',2.2]]},
  {bg:'b5', head:'NA PRÁTICA', sub:'', big:'', pose:'present', prop:'k4', pig:{x:300,y:1390,s:1.25},
   chunks:[['Uma dívida de <b>R$ 1.000</b>',1.8],['vira uns <b>R$ 2.000</b> em 5 meses.',2.2],['A lei limita os juros ao valor da dívida, mas você já deve o <b>dobro</b>.',3.6]]},
  {bg:'b3', head:'COMO SAIR', sub:'', big:'', pose:'point', prop:'k5', pig:{x:780,y:1390,s:1.2},
   chunks:[['Paga a fatura <b>inteira</b> sempre que der.',2.2],['Se não der, troca por um empréstimo <b>mais barato</b>',2.6],['e negocia com o banco.',1.6]]},
  {bg:'b1', head:'REGRA DE OURO', sub:'pague a fatura', big:'INTEIRA', pose:'open', prop:'p7', pig:{x:540,y:1400,s:1.22},
   chunks:[['Cartão é ótimo pra organizar,',1.8],['mas o rotativo é uma <b>armadilha</b>.',2],['Me segue pra mais dicas! 🐷',2]]},
];"""

CREDIT = ('<g id="cardK2" filter="url(#soft)"><rect x="-200" y="-125" width="400" height="250" rx="28" fill="url(#gRed)" stroke="#8c1016" stroke-width="5"/>'
          '<rect x="-200" y="-70" width="400" height="46" fill="#3b2a22" opacity=".85"/>'
          '<rect x="-160" y="10" width="70" height="52" rx="10" fill="url(#gGold)"/>'
          f'<text x="150" y="80" text-anchor="end" dominant-baseline="central" {FT} font-size="34" fill="#fff">**** 4040</text></g>')

PROPS = f"""
  <g id="k2" opacity="0">
    {CREDIT}
    {pill("parteK2", "💳 pagou só uma parte", 400, "url(#gWhiteCard)", "#3b2a22", 36)}
    {pill("rotK2", "🔥 o resto vira rotativo", 440, "url(#gRed)", "#fff", 34, "#8c1016")}
  </g>
  <g id="k3" opacity="0">
    {calc("calcK3", "taxa média do rotativo", "15% ao mês", "≈ 446% ao ano", 58)}
    {pill("bcK3", "📊 Banco Central", 340, "url(#gWhiteCard)", "#3b2a22", 38)}
    {pill("jurosK3", "😱 juros sobre juros", 400, "url(#gRed)", "#fff", 36, "#8c1016")}
  </g>
  <g id="k4" opacity="0">
    {bar("b4a", "hoje", "R$ 1.000", 200, "url(#gGold)", "#b47f0b")}
    {bar("b4b", "5 meses depois", "R$ 2.000", 400, "url(#gRed)", "#8c1016")}
    {pill("leiK4", "⚖️ teto: 100% da dívida", 420, "url(#gWhiteCard)", "#3b2a22", 32)}
  </g>
  <g id="k5" opacity="0">
    {calc("calcK5", "como sair", "fatura inteira", "sempre que der", 50)}
    {pill("trocaK5", "💸 dívida mais barata", 400, "url(#gGreen)", "#fff", 36, "#16a34a")}
    {pill("negK5", "🤝 negocia com o banco", 420, "url(#gWhiteCard)", "#3b2a22", 36)}
  </g>
"""

DRAW = GROWBAR_JS + (std_draw("k2", "cardK2", "parteK2", "rotK2", x=800)
        + std_draw("k3", "calcK3", "bcK3", "jurosK3", x=285)
        + std_draw("k5", "calcK5", "trocaK5", "negK5", x=285)) + r"""
  if(s.prop==='k4'){
    growbar('b4a',730,1300,easeOut(clamp((lt-0.3)/0.8)),200);
    growbar('b4b',930,1300,easeOut(clamp((lt-c1)/1.4)),400);
    tr('leiK4',780,600,pin(c2));
  }
"""

build(SCENES, PROPS, DRAW, ["k2", "k3", "k4", "k5"], HERE / "versao1-html" / "index.original.html")
