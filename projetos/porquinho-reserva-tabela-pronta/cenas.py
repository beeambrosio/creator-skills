# Gera versao1-html/index.original.html deste vídeo a partir do molde (projetos/porquinho-base/molde.py).
# Reserva de emergência = gasto mensal x 6 (CLT) ou x 12 (autônomo). Tabela: 2 mil -> 12 mil; 3 mil -> 18 mil; 5 mil -> 30 mil.
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "porquinho-base"))
from molde import FT, FM, build, card, pill
from simples import std_draw, calc, bar, warn, GROWBAR_JS

SCENES = r"""const SCENES = [
  {bg:'b1', head:'R$ 18 MIL?', sub:'reserva de emergência', big:'', pose:'point', prop:null, pig:{x:540,y:1380,s:1.5},
   chunks:[['Gasta <b>R$ 3 mil</b> por mês?',1.8],['Sua reserva de emergência é de <b>R$ 18 mil</b>. 🐷',2.6]]},
  {bg:'b2', head:'A CONTA', sub:'', big:'', pose:'present', prop:'r2', pig:{x:250,y:1390,s:1.15},
   chunks:[['A conta: quanto você <b>gasta</b> por mês, vezes <b>6</b>.',2.6],['Autônomo? Vezes <b>12</b>, porque a renda varia.',2.6]]},
  {bg:'b5', head:'TABELA PRONTA', sub:'gasto por mês → reserva', big:'', pose:'present', prop:'r3', pig:{x:250,y:1390,s:1.08},
   chunks:[['Gasta R$ 2 mil? Guarda <b>R$ 12 mil</b>.',2.2],['Gasta R$ 3 mil? <b>R$ 18 mil</b>.',1.8],['Gasta R$ 5 mil? <b>R$ 30 mil</b>.',1.8]]},
  {bg:'b3', head:'ONDE GUARDAR', sub:'', big:'', pose:'point', prop:'r4', pig:{x:780,y:1390,s:1.2},
   chunks:[['Num lugar <b>seguro</b>, que dá pra sacar <b>no mesmo dia</b>,',2.6],['como Tesouro Selic ou CDB com liquidez diária.',2.6]]},
  {bg:'b1', head:'COMECE', sub:'com o que der, mas comece', big:'HOJE', pose:'open', prop:'p7', pig:{x:540,y:1400,s:1.22},
   chunks:[['Não tem tudo? Começa com o que der, <b>todo mês</b>.',2.6],['Manda pra quem precisa começar a reserva! 🐷',2.4]]},
];"""

PROPS = f"""
  <g id="r2" opacity="0">
    {calc("calcR2", "gasto por mês", "× 6", "se for CLT", 96, 440)}
    {pill("gastoR2", "🧾 gasto, não salário", 380, "url(#gWhiteCard)", "#3b2a22", 34)}
    {pill("autR2", "autônomo: × 12", 320, "url(#gGold)", "#5a3d05", 38, "#b47f0b")}
  </g>
  <g id="r3" opacity="0">
    {bar("b3a", "2 mil", "12 mil", 160, "url(#gGreen)", "#16a34a", 120, 26)}
    {bar("b3b", "3 mil", "18 mil", 240, "url(#gGold)", "#b47f0b", 120, 26)}
    {bar("b3c", "5 mil", "30 mil", 400, "url(#gRed)", "#8c1016", 120, 26)}
  </g>
  <g id="r4" opacity="0">
    {calc("calcR4", "reserva precisa de", "segurança", "+ saque no dia", 62)}
    {pill("tsR4", "🏛️ Tesouro Selic", 320, "url(#gWhiteCard)", "#3b2a22", 38)}
    {pill("cdbR4", "🏦 CDB liquidez diária", 400, "url(#gGreen)", "#fff", 34, "#16a34a")}
  </g>
"""

DRAW = GROWBAR_JS + (std_draw("r2", "calcR2", "gastoR2", "autR2", x=800)
        + std_draw("r4", "calcR4", "tsR4", "cdbR4", x=285)) + r"""
  if(s.prop==='r3'){
    growbar('b3a',670,1300,easeOut(clamp((lt-0.2)/0.7)),160);
    growbar('b3b',830,1300,easeOut(clamp((lt-c1)/0.7)),240);
    growbar('b3c',990,1300,easeOut(clamp((lt-c2)/0.8)),400);
  }
"""

build(SCENES, PROPS, DRAW, ["r2", "r3", "r4"], HERE / "versao1-html" / "index.original.html")
