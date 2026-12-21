// Smoke test of the generated one-page app (index.html, also what the Windows app shows).
// Run from the repo root: node --test tools/tests/   (needs Playwright + Chromium)
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';
import { createServer } from 'node:http';
import { extname, join, normalize } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const root = fileURLToPath(new URL('../../', import.meta.url));
const url = pathToFileURL(root + 'index.html').href;
const dishes = JSON.parse(readFileSync(root + 'apps/WhatToEat/dishes.json', 'utf8'));
const names = new Set(dishes.flatMap(d => [d[0], d[1], d[2]]));

async function open(timezoneId, locale) {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ timezoneId, locale, permissions: [] });
  const page = await ctx.newPage();
  const errors = [];
  page.on('pageerror', e => errors.push(String(e)));
  // Stay offline: only the local file loads (web fonts and geocoding are blocked).
  await page.route('**/*', r => (r.request().url().startsWith('file:') ? r.continue() : r.abort()));
  await page.goto(url);
  return { browser, page, errors };
}

for (const [tz, locale, region, firstLink, nameIsZh] of [
  ['America/Chicago', 'en-US', 'US', 'Google Maps', false],
  ['Asia/Shanghai', 'zh-CN', 'CN', '大众点评', true],
  ['Asia/Taipei', 'zh-TW', 'TW', 'Google Maps', true],
]) {
  test(`picks a dish and links apps for ${region}`, async () => {
    const { browser, page, errors } = await open(tz, locale);
    try {
      await page.click('#pickBtn');
      await page.waitForFunction(() => document.querySelector('#d1').textContent.trim().length > 0
        && !document.querySelector('#ticket').classList.contains('rolling'), null, { timeout: 5000 });
      await page.waitForTimeout(1200); // let the shuffle animation settle
      const d1 = (await page.textContent('#d1')).trim();
      assert.ok(names.has(d1), `ticket shows a real dish: ${d1}`);
      assert.equal(/[一-鿿]/.test(d1), nameIsZh, `main name language for ${region}: ${d1}`);
      await page.click('#d1');
      await page.waitForFunction(t => document.querySelector('#toast').textContent.includes(t), d1, { timeout: 2000 });
      const links = await page.textContent('#links');
      assert.ok(links.includes(firstLink), `${region} links include ${firstLink}: ${links}`);
      assert.deepEqual(errors, []);
    } finally {
      await browser.close();
    }
  });
}

test('filters narrow the pool and are remembered', async () => {
  const { browser, page, errors } = await open('America/Chicago', 'en-US');
  try {
    const count = async () => Number((await page.textContent('#count')).match(/\d+/)[0]);
    const all = await count();
    assert.equal(all, dishes.length);
    await page.click('#fDiet [data-v="v"]');
    const veg = await count();
    assert.equal(veg, dishes.filter(d => d[4].includes('v')).length);
    await page.reload();
    assert.equal(await count(), veg, 'filter saved in localStorage');
    await page.click('#resetBtn');
    assert.equal(await count(), all);
    const drinks = dishes.filter(d => d[4].includes('d')).length;
    assert.ok(drinks > 0, 'some drinks in the list');
    await page.click('#fKind [data-v="drink"]');
    assert.equal(await count(), drinks, 'Drinks only');
    await page.click('#fTemp [data-v="iced"]');
    assert.equal(await count(), dishes.filter(d => d[4].includes('d') && d[4].includes('i')).length, 'Iced drinks');
    await page.click('#fTemp [data-v="hot"]');
    assert.equal(await count(), dishes.filter(d => d[4].includes('d') && d[4].includes('w')).length, 'Hot drinks');
    await page.click('#fKind [data-v="food"]');
    assert.ok(await page.isHidden('#gTemp'), 'iced/hot is hidden for Food only');
    assert.equal(await count(), all - drinks, 'Food only');
    await page.click('#pickBtn');
    await page.waitForTimeout(1500);
    const d1 = (await page.textContent('#d1')).trim();
    assert.ok(dishes.some(d => d.slice(0, 3).includes(d1) && !d[4].includes('d')), `Food only picks food: ${d1}`);
    await page.click('#resetBtn');
    assert.equal(await count(), all);
    assert.deepEqual(errors, []);
  } finally {
    await browser.close();
  }
});

// Installable PWA: serve the repo under /what-to-eat/ like GitHub Pages and ask Chrome.
test('installs as a PWA and works offline', async () => {
  const types = { '.html': 'text/html', '.js': 'text/javascript', '.webmanifest': 'application/manifest+json', '.png': 'image/png' };
  const server = createServer((req, res) => {
    const path = decodeURIComponent(new URL(req.url, 'http://x').pathname);
    if (!path.startsWith('/what-to-eat/')) { res.writeHead(404).end(); return; }
    let file = normalize(join(root, path.slice('/what-to-eat/'.length) || 'index.html'));
    if (!file.startsWith(root) || !existsSync(file)) { res.writeHead(404).end(); return; }
    res.writeHead(200, { 'content-type': types[extname(file)] || 'application/octet-stream' }).end(readFileSync(file));
  });
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  const base = `http://localhost:${server.address().port}/what-to-eat/`;
  const browser = await chromium.launch();
  try {
    const ctx = await browser.newContext({ timezoneId: 'America/Chicago', locale: 'en-US' });
    const page = await ctx.newPage();
    const errors = [];
    page.on('pageerror', e => errors.push(String(e)));
    await page.route(/^https?:\/\/(?!localhost)/, r => r.abort());
    await page.goto(base);
    const scope = await page.evaluate(() => navigator.serviceWorker.ready.then(r => r.scope));
    assert.equal(scope, base, 'service worker scope is the app folder');
    const cdp = await ctx.newCDPSession(page);
    const { installabilityErrors } = await cdp.send('Page.getInstallabilityErrors');
    assert.deepEqual(installabilityErrors, []);
    const { url, errors: manifestErrors } = await cdp.send('Page.getAppManifest');
    assert.equal(url, base + 'manifest.webmanifest');
    assert.deepEqual(manifestErrors, []);
    const manifest = JSON.parse(readFileSync(root + 'manifest.webmanifest', 'utf8'));
    for (const i of manifest.icons) assert.ok(existsSync(root + i.src), i.src);
    assert.ok(manifest.icons.some(i => i.sizes === '192x192') && manifest.icons.some(i => i.sizes === '512x512'));
    const touch = await page.getAttribute('link[rel="apple-touch-icon"]', 'href');
    assert.ok(existsSync(root + touch), 'apple-touch-icon exists');
    await page.reload();
    await ctx.setOffline(true);
    await page.reload();
    assert.equal(Number((await page.textContent('#count')).match(/\d+/)[0]), dishes.length, 'loads offline');
    assert.deepEqual(errors, []);
  } finally {
    await browser.close();
    server.close();
  }
});
