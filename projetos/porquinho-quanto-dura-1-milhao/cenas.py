# Gera versao1-html/index.original.html deste vídeo a partir do molde (projetos/porquinho-base/molde.py).
# Simulação em valores de hoje (retorno REAL, acima da inflação, de 5% ao ano = 0,407% ao mês), sem imposto:
# parado, saque R$ 10 mil/mês: 8,3 anos; rendendo: R$ 10 mil -> 10,7 anos; R$ 5 mil -> 34,6 anos; até ~R$ 4.074/mês o rendimento cobre o saque.
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "porquinho-base"))
from molde import FT, FM, build, card, pill
from simples import std_draw, calc, bar, warn, GROWBAR_JS

SCENES = r"""const SCENES = [
  {bg:'b1', head:'R$ 1 MILHÃO', sub:'quanto tempo dura?', big:'', pose:'point', prop:null, pig:{x:540,y:1380,s:1.5},
   chunks:[['Quanto tempo dura <b>R$ 1 milhão</b>?',2.2],['Depende de quanto você <b>saca por mês</b>.',2.2],['Bora ver. 🐷',1.2]]},
  {bg:'b2', head:'PARADO', sub:'sem render nada', big:'', pose:'present', prop:'m2', pig:{x:250,y:1390,s:1.15},
   chunks:[['Se o dinheiro ficar <b>parado</b>',1.8],['e você sacar <b>R$ 10 mil</b> por mês,',2],['ele acaba em pouco mais de <b>8 anos</b>.',2.2]]},
  {bg:'b3', head:'RENDENDO', sub:'5% ao ano acima da inflação', big:'', pose:'point', prop:'m3', pig:{x:780,y:1390,s:1.2},
   chunks:[['Agora, investido rendendo <b>5% ao ano</b> acima da inflação,',3],['sacando os mesmos R$ 10 mil,',1.8],['dura uns <b>10 anos e meio</b>.',1.8]]},
  {bg:'b5', head:'SACANDO MENOS', sub:'simulação', big:'', pose:'present', prop:'m4', pig:{x:260,y:1390,s:1.12},
   chunks:[['Sacando <b>R$ 5 mil</b> por mês, dura uns <b>34 anos</b>.',2.8],['E sacando até uns <b>R$ 4 mil</b> por mês,',2.2],['o rendimento cobre o saque e o milhão <b>não acaba</b>.',2.8]]},
  {bg:'b6', head:'ATENÇÃO', sub:'', big:'', pose:'low', prop:'m5', pig:{x:780,y:1390,s:1.2},
   chunks:[['Tudo isso é uma <b>simulação</b>, já descontando a inflação.',3],['O rendimento muda, e o <b>imposto</b> também entra na conta.',3],['Por isso, revise o plano todo ano.',1.8]]},
  {bg:'b1', head:'O SEGREDO', sub:'é o tamanho do', big:'SAQUE', pose:'open', prop:'p7', pig:{x:540,y:1400,s:1.22},
   chunks:[['Quanto menos você saca, <b>mais o dinheiro dura</b>.',2.4],['Comenta: quanto você sacaria por mês?',2.2],['E me segue pra mais contas! 🐷',2]]},
];"""

PROPS = f"""
  <g id="m2" opacity="0">
    {calc("calcM2", "R$ 1 milhão ÷ R$ 10 mil", "100 meses", "≈ 8 anos", 66, 440)}
    {pill("saqueM2", "💸 R$ 10 mil por mês", 380, "url(#gWhiteCard)", "#3b2a22", 36)}
    {pill("acabaM2", "⏳ acaba rápido", 320, "url(#gRed)", "#fff", 38, "#8c1016")}
  </g>
  <g id="m3" opacity="0">
    {calc("calcM3", "sacando R$ 10 mil", "≈ 10,5 anos", "rendendo", 62)}
    {pill("realM3", "📈 5% + inflação", 340, "url(#gWhiteCard)", "#3b2a22", 38)}
    {pill("maisM3", "✅ dura mais", 300, "url(#gGreen)", "#fff", 40, "#16a34a")}
  </g>
  <g id="m4" opacity="0">
    {bar("b4a", "R$ 10 mil", "10,5 anos", 105, "url(#gRed)", "#8c1016", 130, 28)}
    {bar("b4b", "R$ 5 mil", "34 anos", 340, "url(#gGold)", "#b47f0b", 130, 28)}
    {pill("infM4", "R$ 4 mil: não acaba ♾️", 420, "url(#gGreen)", "#fff", 34, "#16a34a")}
  </g>
  <g id="m5" opacity="0">
    {warn("warnM5")}
    {pill("simM5", "📊 valores de hoje", 340, "url(#gWhiteCard)", "#3b2a22", 38)}
    {pill("impM5", "🧾 tem imposto", 300, "url(#gGold)", "#5a3d05", 38, "#b47f0b")}
  </g>
"""

DRAW = GROWBAR_JS + (std_draw("m2", "calcM2", "saqueM2", "acabaM2", x=800)
        + std_draw("m3", "calcM3", "realM3", "maisM3", x=285)
        + std_draw("m5", "warnM5", "simM5", "impM5", x=285)) + r"""
  if(s.prop==='m4'){
    growbar('b4a',700,1300,easeOut(clamp((lt-0.2)/0.6)),105);
    growbar('b4b',900,1300,easeOut(clamp((lt-0.6)/1.2)),340);
    tr('infM4',790,640,pin(c1));
  }
"""

build(SCENES, PROPS, DRAW, ["m2", "m3", "m4", "m5"], HERE / "versao1-html" / "index.original.html")
