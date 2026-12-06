// Smoke test of the generated one-page app (index.html, also what the Windows app shows).
// Run from the repo root: node --test tools/tests/   (needs Playwright + Chromium)
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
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
    assert.deepEqual(errors, []);
  } finally {
    await browser.close();
  }
});
