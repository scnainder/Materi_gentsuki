// node render_pdf.js  -> out/ebook-lengkap-{ja,en,id}.pdf
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  for (const L of ['ja', 'en', 'id']) {
    await p.goto('file://' + path.join(__dirname, 'out', `ebook-lengkap-${L}.html`));
    await p.pdf({ path: path.join(__dirname, 'out', `ebook-lengkap-${L}.pdf`), format: 'A5', printBackground: true, margin: { top: '14mm', bottom: '14mm', left: '12mm', right: '12mm' } });
    console.log(L);
  }
  await b.close();
})();
