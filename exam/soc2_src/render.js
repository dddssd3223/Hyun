// HTML → PDF: node render.js <in.html> <out.pdf>  (시험지형은 data-ready 대기)
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const path = require('path');
(async () => {
  const [src, out] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
  await p.goto('file://' + path.resolve(src), { waitUntil: 'load' });
  if (await p.$('#pool')) await p.waitForSelector('body[data-ready="1"]', { timeout: 60000 });
  await p.waitForTimeout(500);
  const n = await p.getAttribute('body', 'data-pages');
  await p.pdf({ path: out, format: 'A4', printBackground: true, preferCSSPageSize: true });
  console.log('pdf', out, 'pages', n);
  await b.close();
})();
