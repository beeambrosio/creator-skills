# Gera versao1-html/index.original.html deste vídeo a partir do molde (projetos/porquinho-base/molde.py).
# Fatos (conferidos em 10/12/2026, gov.br e BC): site oficial valoresareceber.bcb.gov.br; consulta com CPF + data de nascimento;
# resgate com conta gov.br prata/ouro e verificação em 2 etapas; o BC não manda links nem mensagens; serviço gratuito;
# 63% dos beneficiários têm até R$ 10.
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "porquinho-base"))
from molde import FT, FM, bank, build, card, pill
from simples import std_draw, calc, warn

SCENES = r"""const SCENES = [
  {bg:'b1', head:'DINHEIRO ESQUECIDO', sub:'', big:'', pose:'point', prop:null, pig:{x:540,y:1380,s:1.5},
   chunks:[['Você pode ter <b>dinheiro esquecido</b> no banco!',2.4],['E dá pra consultar <b>de graça</b>,',1.8],['em poucos minutos. 🐷',1.6]]},
  {bg:'b2', head:'DE ONDE VEM?', sub:'', big:'', pose:'present', prop:'g2', pig:{x:300,y:1390,s:1.25},
   chunks:[['É dinheiro de <b>conta antiga</b>,',1.8],['tarifa cobrada a mais, consórcio encerrado...',2.6],['que ficou parado em algum banco.',2]]},
  {bg:'b3', head:'ONDE CONSULTAR', sub:'só no site oficial', big:'', pose:'point', prop:'g3', pig:{x:780,y:1390,s:1.2},
   chunks:[['Entra só no site oficial do <b>Banco Central</b>:',2.4],['<b>valoresareceber.bcb.gov.br</b>',3],['e digita seu <b>CPF</b> e sua data de nascimento.',2.6]]},
  {bg:'b5', head:'PRA RESGATAR', sub:'', big:'', pose:'present', prop:'g4', pig:{x:300,y:1390,s:1.25},
   chunks:[['Tem valor? Pra pedir o dinheiro,',1.8],['você entra com a conta <b>gov.br</b> nível prata ou ouro',3],['e pode receber por <b>Pix</b>. ⚡',1.8]]},
  {bg:'b6', head:'CUIDADO!', sub:'golpe na área', big:'', pose:'point', prop:'g5', pig:{x:780,y:1390,s:1.2},
   chunks:[['O Banco Central <b>não manda link</b> nem mensagem.',2.4],['E o serviço é <b>de graça</b>:',1.6],['quem cobra taxa pra resgatar é <b>golpista</b>! 🚨',2.6]]},
  {bg:'b1', head:'CONFERE HOJE', sub:'e me conta:', big:'ACHOU?', pose:'open', prop:'p7', pig:{x:540,y:1400,s:1.22},
   chunks:[['A maioria encontra pouquinho, mas vale olhar.',2.4],['Comenta se você achou algum dinheiro!',2.2],['E me segue pra mais dicas! 🐷',2]]},
];"""

SITE = card("siteG3",
            '<rect x="-230" y="-170" width="460" height="70" rx="20" fill="#f1e4cf"/>'
            f'<text x="0" y="-135" text-anchor="middle" dominant-baseline="central" {FM} font-size="26" fill="#3b2a22">🔒 valoresareceber.bcb.gov.br</text>'
            f'<text x="0" y="-20" text-anchor="middle" dominant-baseline="central" {FM} font-size="30" fill="#7a6a5e">CPF</text>'
            '<rect x="-180" y="10" width="360" height="56" rx="14" fill="#fff" stroke="#d9c3a0" stroke-width="3"/>'
            f'<text x="0" y="120" text-anchor="middle" dominant-baseline="central" {FT} font-size="40" fill="#16a34a">CONSULTAR</text>', 500, 400)

PROPS = f"""
  <g id="g2" opacity="0">
    {bank("bankG2")}
    {pill("contaG2", "🗂️ conta antiga", 320, "url(#gWhiteCard)", "#3b2a22", 40)}
    {pill("tarifaG2", "💸 tarifa a mais", 320, "url(#gGold)", "#5a3d05", 40, "#b47f0b")}
  </g>
  <g id="g3" opacity="0">
    {SITE}
    {pill("oficialG3", "✅ site oficial", 300, "url(#gGreen)", "#fff", 40, "#16a34a")}
    {pill("cpfG3", "CPF + nascimento", 360, "url(#gWhiteCard)", "#3b2a22", 38)}
  </g>
  <g id="g4" opacity="0">
    {calc("govG4", "entre com a conta", "gov.br", "prata ou ouro", 80)}
    {pill("loginG4", "🔐 login seguro", 320, "url(#gWhiteCard)", "#3b2a22", 40)}
    {pill("pixG4", "⚡ recebe por Pix", 340, "url(#gGreen)", "#fff", 40, "#16a34a")}
  </g>
  <g id="g5" opacity="0">
    {warn("warnG5")}
    {pill("linkG5", "🚫 BC não manda link", 400, "url(#gRed)", "#fff", 38, "#8c1016")}
    {pill("gratisG5", "💰 é de graça", 300, "url(#gGreen)", "#fff", 40, "#16a34a")}
  </g>
"""

DRAW = (std_draw("g2", "bankG2", "contaG2", "tarifaG2", x=800, main_scale=0.6)
        + std_draw("g3", "siteG3", "oficialG3", "cpfG3", x=285, main_scale=0.95)
        + std_draw("g4", "govG4", "loginG4", "pixG4", x=800)
        + std_draw("g5", "warnG5", "linkG5", "gratisG5", x=285))

build(SCENES, PROPS, DRAW, ["g2", "g3", "g4", "g5"], HERE / "versao1-html" / "index.original.html")
