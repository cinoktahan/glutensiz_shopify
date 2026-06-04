import puppeteer from 'puppeteer-core';
import { existsSync } from 'node:fs';
import { glob } from 'node:fs/promises';
import path from 'node:path';

// chrome binary'sini bul
let chromePath = null;
for await (const f of glob(process.env.HOME + '/.cache/puppeteer/chrome/**/chrome')) {
  if (existsSync(f)) { chromePath = f; break; }
}
if (!chromePath) { console.error('chrome bulunamadı'); process.exit(1); }

const dir = path.dirname(new URL(import.meta.url).pathname);
const pages = [
  { file: 'home.html', out: 'home.png' },
  { file: 'collection.html', out: 'collection.png' },
  { file: 'product.html', out: 'product.png' },
];

const browser = await puppeteer.launch({
  executablePath: chromePath,
  headless: 'shell',
  args: ['--no-sandbox', '--disable-setuid-sandbox', '--hide-scrollbars'],
});

for (const p of pages) {
  const page = await browser.newPage();
  await page.setViewport({ width: 1280, height: 900, deviceScaleFactor: 2 });
  await page.goto('file://' + path.join(dir, p.file), { waitUntil: 'networkidle0', timeout: 60000 });
  // fontların yüklenmesini bekle
  await page.evaluate(() => document.fonts.ready);
  await new Promise(r => setTimeout(r, 600));
  await page.screenshot({ path: path.join(dir, p.out), fullPage: true });
  console.log('çekildi:', p.out);
  await page.close();
}

// mobil ana sayfa
const m = await browser.newPage();
await m.setViewport({ width: 390, height: 844, deviceScaleFactor: 2, isMobile: true });
await m.goto('file://' + path.join(dir, 'home.html'), { waitUntil: 'networkidle0', timeout: 60000 });
await m.evaluate(() => document.fonts.ready);
await new Promise(r => setTimeout(r, 600));
await m.screenshot({ path: path.join(dir, 'home-mobile.png'), fullPage: true });
console.log('çekildi: home-mobile.png');

await browser.close();
console.log('Tamamlandı.');
