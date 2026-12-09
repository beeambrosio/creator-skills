# Gera versao1-html/index.original.html deste vídeo a partir do molde (projetos/porquinho-base/molde.py).
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "porquinho-base"))
from molde import FT, FM, build, card, pill, shield
from simples import std_draw, bigtxt

SCENES = r"""const SCENES = [
  {bg:'b1', head:'RESERVA DE EMERGÊNCIA', sub:'', big:'', pose:'point', prop:null, pig:{x:540,y:1380,s:1.5},
   chunks:[['Quanto você precisa guardar <b>antes de investir</b>?',2.6],['Antes de tudo, vem a <b>reserva de emergência</b>.',2.6],['Bora calcular a sua. 🐷',1.8]]},
  {bg:'b2', head:'O QUE É', sub:'dinheiro pra imprevistos', big:'', pose:'present', prop:'e2', pig:{x:300,y:1390,s:1.25},
   chunks:[['É um dinheiro só pra <b>imprevistos</b>:',2.2],['carro quebrou, problema de saúde, perdeu o emprego.',3],['Ela evita que você <b>se endivide</b>.',2.2]]},
  {bg:'b3', head:'QUANTO GUARDAR', sub:'a conta', big:'', pose:'point', prop:'e3', pig:{x:780,y:1390,s:1.2},
   chunks:[['A conta não é um valor fixo:',1.8],['pega quanto você <b>gasta por mês</b>',2],['e multiplica por <b>6</b>.',1.6]]},
  {bg:'b5', head:'EXEMPLO', sub:'', big:'', pose:'present', prop:'e4', pig:{x:300,y:1390,s:1.25},
   chunks:[['Gasta <b>R$ 2.500</b> por mês?',2],['Sua reserva é de <b>R$ 15 mil</b>.',2],['Autônomo? Melhor mirar em <b>12 meses</b> de gastos.',2.8]]},
  {bg:'b2', head:'ONDE GUARDAR', sub:'seguro e com liquidez', big:'', pose:'point', prop:'e5', pig:{x:780,y:1390,s:1.2},
   chunks:[['Ela precisa de <b>segurança</b> e <b>liquidez diária</b>,',2.6],['pra você sacar no dia em que precisar.',2.2],['Por exemplo: <b>Tesouro Selic</b> ou <b>CDB com liquidez diária</b>.',3.2]]},
  {bg:'b1', head:'DEPOIS DISSO', sub:'aí sim, bora', big:'INVESTIR', pose:'open', prop:'p7', pig:{x:540,y:1400,s:1.22},
   chunks:[['Não tem tudo agora? Tudo bem:',2],['comece com o que der, <b>todo mês</b>.',2.2],['Me segue pra aprender a investir! 🐷',2.2]]},
];"""

def calc(id_, l1, l2, l3="", fs=76):
    inner = (f'<text x="0" y="-110" text-anchor="middle" dominant-baseline="central" {FM} font-size="34" fill="#7a6a5e">{l1}</text>'
             f'<text x="0" y="0" text-anchor="middle" dominant-baseline="central" {FT} font-size="{fs}" fill="#3b2a22">{l2}</text>'
             f'<text x="0" y="110" text-anchor="middle" dominant-baseline="central" {FT} font-size="56" fill="#16a34a">{l3}</text>')
    return card(id_, inner, 460, 380)

PROPS = f"""
  <g id="e2" opacity="0">
    {shield("escE2", "🆘", "sua", "RESERVA")}
    {pill("impE2", "🚗 🏥 💼 imprevistos", 420, "url(#gWhiteCard)", "#3b2a22", 36)}
    {pill("divE2", "🚫 sem dívidas", 320, "url(#gGreen)", "#fff", 40, "#16a34a")}
  </g>
  <g id="e3" opacity="0">
    {calc("calcE3", "gasto do mês", "× 6", "= reserva")}
    {pill("gastoE3", "🧾 seus gastos", 320, "url(#gWhiteCard)", "#3b2a22", 40)}
    {pill("seisE3", "6 meses", 240, "url(#gGreen)", "#fff", 44, "#16a34a")}
  </g>
  <g id="e4" opacity="0">
    {calc("calcE4", "gasto por mês", "R$ 2.500", "× 6", 62)}
    {pill("totE4", "= R$ 15 mil", 300, "url(#gGreen)", "#fff", 44, "#16a34a")}
    {pill("autE4", "autônomo: × 12", 340, "url(#gWhiteCard)", "#3b2a22", 40)}
  </g>
  <g id="e5" opacity="0">
    {calc("calcE5", "exemplos", "Tesouro Selic", "CDB diário", 50)}
    {pill("seguroE5", "🛡️ seguro + ⚡ liquidez", 440, "url(#gWhiteCard)", "#3b2a22", 34)}
    {pill("saqueE5", "💸 saca quando precisar", 440, "url(#gGreen)", "#fff", 36, "#16a34a")}
  </g>
"""

DRAW = r"""
  if(s.prop==='e4'){
    tr('calcE4',800,1000+Math.sin(t*2)*8,pin(0.2));
    tr('totE4',800,720,pin(c1)); tr('autE4',800,1320,pin(c2));
  }
  if(s.prop==='e5'){
    tr('calcE5',285,1000+Math.sin(t*2)*8,0.95*pin(0.2));
    tr('seguroE5',285,720,pin(0.4)); tr('saqueE5',285,1320,pin(c1));
  }
""" + std_draw("e2", "escE2", "impE2", "divE2", x=800) + std_draw("e3", "calcE3", "gastoE3", "seisE3", x=285)

build(SCENES, PROPS, DRAW, ["e2", "e3", "e4", "e5"], HERE / "versao1-html" / "index.original.html")
