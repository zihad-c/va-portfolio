// Renders the social/ad/brochure designs in designs/*.html to PNG.
// Usage: node designs/render.js   (needs Playwright; outputs next to each slug in assets/work/)
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const ROOT = path.join(__dirname, '..');
const jobs = JSON.parse(fs.readFileSync(path.join(__dirname, 'jobs.json'), 'utf8'));

(async () => {
  const browser = await chromium.launch();
  for (const j of jobs) {
    const page = await browser.newPage({ viewport: { width: j.w, height: j.h }, deviceScaleFactor: j.scale || 1 });
    await page.goto('file://' + path.join(__dirname, j.src) + (j.hash ? '#' + j.hash : ''));
    await page.evaluate(() => document.fonts.ready);
    const out = path.join(ROOT, j.out);
    fs.mkdirSync(path.dirname(out), { recursive: true });
    await page.screenshot({ path: out, clip: { x: 0, y: 0, width: j.w, height: j.h } });
    console.log('wrote', j.out);
    await page.close();
  }
  await browser.close();
})();
