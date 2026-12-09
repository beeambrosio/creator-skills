# Gera versao1-html/index.original.html deste vídeo a partir do molde (projetos/porquinho-base/molde.py).
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "porquinho-base"))
from molde import FT, FM, build, card, coin, pill, shield
from simples import std_draw

SCENES = r"""const SCENES = [
  {bg:'b1', head:'13º SALÁRIO', sub:'', big:'', pose:'point', prop:null, pig:{x:540,y:1380,s:1.5},
   chunks:[['Seu <b>13º</b> caiu na conta?',2],['Antes de torrar tudo,',1.6],['olha esses <b>3 jeitos</b> de usar bem! 🐷',2.4]]},
  {bg:'b2', head:'JEITO 1', sub:'quitar dívida cara', big:'', pose:'present', prop:'s2', pig:{x:300,y:1390,s:1.25},
   chunks:[['Primeiro: tem <b>dívida cara</b>?',2],['Cartão de crédito e cheque especial cobram os <b>maiores juros</b> do mercado.',3.6],['Quitar essa dívida é o melhor <b>investimento</b> que existe.',3]]},
  {bg:'b3', head:'JEITO 2', sub:'reserva de emergência', big:'', pose:'point', prop:'s3', pig:{x:780,y:1390,s:1.2},
   chunks:[['Segundo: tá sem dívidas?',1.8],['Começa ou reforça sua <b>reserva de emergência</b>.',2.8],['Ela te salva dos imprevistos <b>sem pegar empréstimo</b>.',3]]},
  {bg:'b5', head:'JEITO 3', sub:'contas de janeiro', big:'', pose:'present', prop:'s4', pig:{x:300,y:1390,s:1.25},
   chunks:[['Terceiro: lembra que <b>janeiro</b> vem aí.',2.2],['<b>IPVA</b>, <b>IPTU</b>, material escolar...',2.6],['Separa uma parte pra não começar o ano <b>no vermelho</b>.',3]]},
  {bg:'b6', head:'ATENÇÃO!', sub:'segunda parcela', big:'', pose:'point', prop:'s5', pig:{x:780,y:1390,s:1.2},
   chunks:[['Ah, e fica esperto:',1.4],['a <b>segunda parcela</b> vem menor,',2],['porque é nela que descontam o <b>INSS</b> e o <b>Imposto de Renda</b>.',3.4]]},
  {bg:'b1', head:'E OS PRESENTES?', sub:'pode, mas com', big:'LIMITE', pose:'thumb', prop:'p7', pig:{x:540,y:1400,s:1.22},
   chunks:[['E os presentes? Pode sim,',2],['mas define um <b>limite</b> antes de sair comprando.',2.8],['Me segue pra mais dicas de dinheiro! 🐷',2.6]]},
];"""

CREDIT = ('<g id="cardS2" filter="url(#soft)"><rect x="-200" y="-125" width="400" height="250" rx="28" fill="url(#gRed)" stroke="#8c1016" stroke-width="5"/>'
          '<rect x="-200" y="-70" width="400" height="46" fill="#3b2a22" opacity=".85"/>'
          '<rect x="-160" y="10" width="70" height="52" rx="10" fill="url(#gGold)"/>'
          f'<text x="150" y="80" text-anchor="end" dominant-baseline="central" {FT} font-size="34" fill="#fff">**** 1313</text>'
          f'<text x="0" y="-175" text-anchor="middle" dominant-baseline="central" font-size="90">🔥</text></g>')

CAL = ('<g id="calS4" filter="url(#soft)"><rect x="-190" y="-190" width="380" height="380" rx="30" fill="url(#gWhiteCard)" stroke="#d9c3a0" stroke-width="4"/>'
       '<path d="M-190 -100 L-190 -160 Q-190 -190 -160 -190 L160 -190 Q190 -190 190 -160 L190 -100 Z" fill="url(#gRed)"/>'
       f'<text x="0" y="-145" text-anchor="middle" dominant-baseline="central" {FT} font-size="52" fill="#fff">JANEIRO</text>'
       + "".join(f'<rect x="{-150+c*62}" y="{-70+r*62}" width="46" height="46" rx="8" fill="#f1e4cf"/>' for r in range(4) for c in range(5))
       + '</g>')

PARC = ('<g id="parcS5" filter="url(#soft)">'
        '<rect x="-210" y="-120" width="180" height="240" rx="22" fill="url(#gGreen)" stroke="#16a34a" stroke-width="5"/>'
        f'<text x="-120" y="-60" text-anchor="middle" dominant-baseline="central" {FT} font-size="40" fill="#fff">1ª</text>'
        f'<text x="-120" y="30" text-anchor="middle" dominant-baseline="central" {FM} font-size="30" fill="#fff">parcela</text>'
        '<rect x="30" y="-40" width="180" height="160" rx="22" fill="url(#gGold)" stroke="#b47f0b" stroke-width="5"/>'
        f'<text x="120" y="10" text-anchor="middle" dominant-baseline="central" {FT} font-size="40" fill="#5a3d05">2ª</text>'
        f'<text x="120" y="70" text-anchor="middle" dominant-baseline="central" {FM} font-size="30" fill="#5a3d05">parcela</text></g>')

PROPS = f"""
  <g id="s2" opacity="0">
    {CREDIT}
    {pill("jurosS2", "📈 juros altíssimos", 420, "url(#gRed)", "#fff", 38, "#8c1016")}
    {pill("quitarS2", "✅ quitar primeiro", 400, "url(#gGreen)", "#fff", 38, "#16a34a")}
  </g>
  <g id="s3" opacity="0">
    {shield("escudoS3", "🆘", "sua", "RESERVA")}
    {pill("mesesS3", "🛟 sua rede de proteção", 470, "url(#gWhiteCard)", "#3b2a22", 34)}
    {pill("empS3", "🚫 sem empréstimo", 390, "url(#gGreen)", "#fff", 38, "#16a34a")}
  </g>
  <g id="s4" opacity="0">
    {CAL}
    {pill("contasS4", "IPVA · IPTU · escola", 420, "url(#gWhiteCard)", "#3b2a22", 32)}
    {pill("separaS4", "💰 separa uma parte", 410, "url(#gGreen)", "#fff", 38, "#16a34a")}
  </g>
  <g id="s5" opacity="0">
    {PARC}
    {pill("menorS5", "⬇️ vem menor", 320, "url(#gWhiteCard)", "#3b2a22", 40)}
    {pill("descS5", "− INSS  − IR", 300, "url(#gRed)", "#fff", 32, "#8c1016")}
  </g>
"""

DRAW = (std_draw("s2", "cardS2", "jurosS2", "quitarS2", x=800)
        + std_draw("s3", "escudoS3", "mesesS3", "empS3", x=300)
        + std_draw("s4", "calS4", "contasS4", "separaS4", x=800, main_scale=0.95)
        + std_draw("s5", "parcS5", "menorS5", "descS5", x=300))

build(SCENES, PROPS, DRAW, ["s2", "s3", "s4", "s5"], HERE / "versao1-html" / "index.original.html")
