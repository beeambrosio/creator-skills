// uso: node projetos/porquinho-base/previa.js <video>/versao1-html/index.html <pasta>  (uma foto do fim de cada cena)
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const [html, out] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => m.type()==='error' && errs.push(m.text()));
  await p.goto('file://' + path.resolve(html));
  await p.evaluate(async () => { await Promise.all(['Archivo Black','Montserrat'].flatMap(f=>[400,800,900].map(w=>document.fonts.load(w+' 40px "'+f+'"')))); });
  const ts = await p.evaluate(() => SCENES.map(s => s.end - 0.5));
  for (let i = 0; i < ts.length; i++) { await p.evaluate(f => setFrame(f), Math.round(ts[i]*30)); await p.screenshot({ path: `${out}/cena${i+1}.jpg`, type: 'jpeg', quality: 80 }); }
  console.log('erros:', JSON.stringify(errs)); await b.close();
})();
