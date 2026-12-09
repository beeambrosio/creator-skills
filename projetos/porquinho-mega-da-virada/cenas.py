# Gera versao1-html/index.original.html deste vídeo a partir do molde (projetos/porquinho-base/molde.py).
# Fontes (conferidas em 09/12/2026): Caixa Notícias, prêmio estimado em mais de R$ 1 bilhão; sorteio 01/01/2027 às 11h.
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "porquinho-base"))
from molde import FT, FM, build, card, coin, pill
from simples import std_draw

SCENES = r"""const SCENES = [
  {bg:'b1', head:'MEGA DA VIRADA', sub:'', big:'', pose:'point', prop:null, pig:{x:540,y:1380,s:1.5},
   chunks:[['E se você ganhasse <b>sozinho</b> a Mega da Virada?',2.6],['O prêmio deve passar de <b>R$ 1 bilhão</b>!',2.4],['Bora ver o que fazer com isso. 🐷',2]]},
  {bg:'b6', head:'AS CHANCES', sub:'aposta simples', big:'', pose:'low', prop:'m2', pig:{x:780,y:1390,s:1.2},
   chunks:[['Antes, a real: com uma aposta simples,',2.4],['a chance é de <b>1 em 50 milhões</b>.',2.4],['Então aposta só o que <b>não vai fazer falta</b>. 😅',2.8]]},
  {bg:'b2', head:'PASSO 1', sub:'segredo!', big:'', pose:'present', prop:'m3', pig:{x:300,y:1390,s:1.25},
   chunks:[['Ganhou? Primeiro passo:',1.8],['<b>não conta pra ninguém</b>.',1.8],['Golpista e parente sumido aparecem <b>rapidinho</b>.',2.8]]},
  {bg:'b5', head:'PASSO 2', sub:'ajuda profissional', big:'', pose:'point', prop:'m4', pig:{x:780,y:1390,s:1.2},
   chunks:[['Depois, procura <b>profissionais</b>:',2],['um <b>advogado</b> e um <b>planejador financeiro</b>.',2.8],['Dinheiro grande sem plano <b>some rápido</b>.',2.4]]},
  {bg:'b3', head:'SÓ DE JUROS', sub:'simulação', big:'', pose:'present', prop:'m5', pig:{x:300,y:1390,s:1.25},
   chunks:[['Agora olha que doideira:',1.6],['R$ 1 bilhão no <b>Tesouro Selic</b>, com a Selic de hoje,',3],['renderia uns <b>R$ 9 milhões por mês</b>, já descontado o imposto.',3.6]]},
  {bg:'b1', head:'O SORTEIO', sub:'1º de janeiro às', big:'11H', pose:'thumb', prop:'p7', pig:{x:540,y:1400,s:1.22},
   chunks:[['O sorteio é dia <b>1º de janeiro</b>, às 11 da manhã.',2.8],['Comenta o que <b>você</b> faria com o prêmio!',2.4],['E me segue pra mais contas assim! 🐷',2.2]]},
];"""

TICKET = ('<g id="ticketM2" filter="url(#soft)"><rect x="-210" y="-150" width="420" height="300" rx="26" fill="url(#gWhiteCard)" stroke="#16a34a" stroke-width="6"/>'
          f'<text x="0" y="-100" text-anchor="middle" dominant-baseline="central" {FT} font-size="40" fill="#16a34a">MEGA</text>'
          + "".join(f'<circle cx="{-130+(i%3)*130}" cy="{-10+(i//3)*100}" r="40" fill="#16a34a"/>'
                    f'<text x="{-130+(i%3)*130}" y="{-8+(i//3)*100}" text-anchor="middle" dominant-baseline="central" {FT} font-size="34" fill="#fff">{n}</text>'
                    for i, n in enumerate(["07", "13", "21", "34", "45", "60"]))
          + '</g>')

SHH = ('<g id="shhM3" filter="url(#soft)"><circle r="170" fill="url(#gWhiteCard)" stroke="#d9c3a0" stroke-width="5"/>'
       '<text x="0" y="10" text-anchor="middle" dominant-baseline="central" font-size="190">🤫</text></g>')

PROS = ('<g id="prosM4" filter="url(#soft)">'
        '<circle cx="-110" cy="0" r="120" fill="url(#gWhiteCard)" stroke="#d9c3a0" stroke-width="5"/>'
        '<text x="-110" y="8" text-anchor="middle" dominant-baseline="central" font-size="130">⚖️</text>'
        '<circle cx="120" cy="0" r="120" fill="url(#gWhiteCard)" stroke="#d9c3a0" stroke-width="5"/>'
        '<text x="120" y="8" text-anchor="middle" dominant-baseline="central" font-size="130">📊</text></g>')

STACK = ('<g id="stackM5">' + "".join(
    f'<g transform="translate({dx},{-i*34})"><ellipse rx="110" ry="34" cy="18" fill="#b47f0b"/><ellipse rx="110" ry="34" fill="url(#gGold)" stroke="#b47f0b" stroke-width="4"/></g>'
    for dx, n in [(-130, 4), (0, 7), (130, 5)] for i in range(n)) + '</g>')

PROPS = f"""
  <g id="m2" opacity="0">
    {TICKET}
    {pill("chanceM2", "1 em 50 milhões", 380, "url(#gRed)", "#fff", 42, "#8c1016")}
    {pill("faltaM2", "🎯 só o que não faz falta", 460, "url(#gWhiteCard)", "#3b2a22", 34)}
  </g>
  <g id="m3" opacity="0">
    {SHH}
    {pill("segM3", "🤐 segredo", 280, "url(#gWhiteCard)", "#3b2a22", 42)}
    {pill("golpeM3", "🚨 cuidado com golpes", 440, "url(#gRed)", "#fff", 36, "#8c1016")}
  </g>
  <g id="m4" opacity="0">
    {PROS}
    {pill("advM4", "advogado + planejador", 460, "url(#gWhiteCard)", "#3b2a22", 36)}
    {pill("planoM4", "📋 primeiro o plano", 400, "url(#gGreen)", "#fff", 38, "#16a34a")}
  </g>
  <g id="m5" opacity="0">
    {STACK}
    {pill("bilM5", "R$ 1 bi no Tesouro Selic", 440, "url(#gWhiteCard)", "#3b2a22", 32)}
    {pill("mesM5", "≈ R$ 9 mi por mês 💰", 400, "url(#gGreen)", "#fff", 38, "#16a34a")}
  </g>
"""

DRAW = (std_draw("m2", "ticketM2", "chanceM2", "faltaM2", x=300, main_scale=0.95)
        + std_draw("m3", "shhM3", "segM3", "golpeM3", x=800)
        + std_draw("m4", "prosM4", "advM4", "planoM4", x=300, main_scale=0.95)
        + r"""
  if(s.prop==='m5'){
    const k=easeOutBack(clamp((lt-0.3)/0.9));
    $('stackM5').setAttribute('transform',`translate(800,${1160}) scale(${0.9*k},${0.9*k})`);
    tr('bilM5',780,720,pin(c1)); tr('mesM5',780,1320,pin(c2));
  }
""")

build(SCENES, PROPS, DRAW, ["m2", "m3", "m4", "m5"], HERE / "versao1-html" / "index.original.html")
