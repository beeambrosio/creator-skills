// usage: node render.js <outDir> <startFrame> <endFrame|-1> [step]
const { chromium } = require('playwright');
const path = require('path'); const fs = require('fs');
(async () => {
  const [outDir, a, b, stepArg] = process.argv.slice(2);
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await chromium.launch({ args: ['--disable-gpu', '--font-render-hinting=none'] });
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  await page.goto('file://' + path.resolve(__dirname, 'index.html'));
  await page.evaluate(async () => { await Promise.all(['Archivo Black','Montserrat'].flatMap(f=>[400,800,900].map(w=>document.fonts.load(w+' 40px "'+f+'"')))); await document.fonts.ready; });
  const total = await page.evaluate(() => window.TOTAL_FRAMES);
  const start = +a, end = (+b < 0 ? total : +b), step = +(stepArg || 1);
  for (let f = start; f < end; f += step) {
    await page.evaluate(f => window.setFrame(f), f);
    await page.screenshot({ path: path.join(outDir, String(f).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 92 });
  }
  console.log('done', start, end, 'total', total);
  await browser.close();
})();
