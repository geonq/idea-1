#!/usr/bin/env node
/**
 * browse.mjs - real browser (Playwright-core + the already-installed Chromium
 * in %LOCALAPPDATA%\ms-playwright\chromium-1228) for pages that need
 * JavaScript, logins, search engines, PDFs and registers.
 *
 * The npm `playwright` package is not installed, but `playwright-core` is
 * (D:\Pi\pi-ecosystem\node_modules) and the browser build is already on disk,
 * so no download is needed.
 *
 * Usage (from D:\Pi\projects\talosv2):
 *   node analysis/tools/browse.mjs <url> [--wait ms] [--scroll n] [--links]
 *                                  [--max chars] [--out file] [--shot png]
 *   node analysis/tools/browse.mjs --search "query" [--max 20000]
 *   node analysis/tools/browse.mjs --batch urls.txt [--out-dir dir]
 *   node analysis/tools/browse.mjs <url> --click "selector" [--fill "sel=text"...]
 *                                  [--press "sel=Enter"] [--wait-for "sel"]
 *
 * PDF handling: Chromium's built-in PDF viewer renders the document; we load
 * the URL, wait, and read the embedded text layer via the viewer's text
 * elements when available. If no text layer appears, we report the failure
 * instead of inventing content.
 */

import pw from 'file:///D:/Pi/pi-ecosystem/node_modules/playwright-core/index.js';
const { chromium } = pw;
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';

const CHROME =
  process.env.TALOS_CHROME ||
  `${process.env.LOCALAPPDATA}\\ms-playwright\\chromium-1228\\chrome-win64\\chrome.exe`;

const args = process.argv.slice(2);
const has = (f) => args.includes(f);
const val = (f, d = undefined) => { const i = args.indexOf(f); return i >= 0 ? args[i + 1] ?? true : d; };
const positional = args.filter((a, i) => !a.startsWith('--') && !(args[i - 1] || '').startsWith('--'));
const url = positional.find((a) => a.startsWith('http'));

const MAX = Number(val('--max', 30000));

function clean(html) {
  return html
    .replace(/<script[\s\S]*?<\/script>/gi, ' ')
    .replace(/<style[\s\S]*?<\/style>/gi, ' ')
    .replace(/<\/(p|div|li|tr|h[1-6]|section|article|br)>/gi, '\n')
    .replace(/<br\s*\/?>/gi, '\n')
    .replace(/<\/t[dh]>/gi, ' | ')
    .replace(/<[^>]+>/g, ' ')
    .replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'")
    .replace(/&auml;/g, 'ä').replace(/&ouml;/g, 'ö').replace(/&uuml;/g, 'ü')
    .replace(/&Auml;/g, 'Ä').replace(/&Ouml;/g, 'Ö').replace(/&Uuml;/g, 'Ü')
    .replace(/&szlig;/g, 'ß').replace(/&euro;/g, '€').replace(/&sect;/g, '§')
    .replace(/[ \t]+/g, ' ')
    .replace(/\n[ \t]+/g, '\n')
    .replace(/\n{3,}/g, '\n\n')
    .trim();
}

async function newPage(browser) {
  const ctx = await browser.newContext({
    locale: 'de-DE',
    timezoneId: 'Europe/Berlin',
    viewport: { width: 1440, height: 1200 },
    userAgent:
      'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36',
    acceptDownloads: true,
  });
  const page = await ctx.newPage();
  page.setDefaultTimeout(45000);
  return { ctx, page };
}

async function extract(page) {
  const text = await page.evaluate(() => document.body?.innerText ?? '');
  const links = await page.evaluate(() =>
    [...document.querySelectorAll('a[href]')].slice(0, 400).map((a) => ({
      text: (a.innerText || a.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 100),
      href: a.href,
    }))
  );
  const title = await page.title();
  const finalUrl = page.url();
  return { text, links, title, finalUrl };
}

async function open(browser, target) {
  const { ctx, page } = await newPage(browser);
  const res = await page.goto(target, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await page.waitForTimeout(Number(val('--wait', 2500)));
  for (const sel of [].concat(val('--wait-for', [])).filter(Boolean)) {
    try { await page.waitForSelector(sel, { timeout: 20000 }); } catch { console.log(`[wait-for miss] ${sel}`); }
  }
  for (const fill of [].concat(val('--fill', [])).filter(Boolean)) {
    const [sel, ...rest] = fill.split('=');
    const value = rest.join('=');
    await page.fill(sel, value);
    console.log(`[filled] ${sel}`);
  }
  for (const click of [].concat(val('--click', [])).filter(Boolean)) {
    await page.click(click);
    console.log(`[clicked] ${click}`);
    await page.waitForTimeout(1500);
  }
  for (const press of [].concat(val('--press', [])).filter(Boolean)) {
    const [sel, key] = press.split('=');
    await page.press(sel, key || 'Enter');
    console.log(`[pressed] ${key || 'Enter'} on ${sel}`);
    await page.waitForTimeout(2500);
  }
  const scrolls = Number(val('--scroll', 0));
  for (let i = 0; i < scrolls; i++) {
    await page.evaluate(() => window.scrollBy(0, window.innerHeight));
    await page.waitForTimeout(700);
  }
  const data = await extract(page);
  data.status = res ? res.status() : null;

  // PDF viewer: Chromium renders PDFs with an embedded viewer whose text layer
  // may be exposed in shadow DOM. Fall back to reporting that no text layer exists.
  if (/\.pdf($|\?)/i.test(target) && data.text.trim().length < 200) {
    const pdfText = await page.evaluate(() => {
      const layer = document.querySelector('#viewer .textLayer, .textLayer');
      return layer ? layer.innerText : '';
    });
    if (pdfText && pdfText.trim().length > 100) data.text = pdfText;
    else data.text = '[PDF: no text layer exposed; needs a PDF text extractor]\n' + data.text;
  }
  await ctx.close();
  return data;
}

async function search(browser, query) {
  const { ctx, page } = await newPage(browser);
  await page.goto('https://lite.duckduckgo.com/lite/', { waitUntil: 'domcontentloaded' });
  await page.fill('input[name=q]', query);
  await page.press('input[name=q]', 'Enter');
  await page.waitForLoadState('domcontentloaded');
  await page.waitForTimeout(1500);
  const results = await page.evaluate(() =>
    [...document.querySelectorAll('a.result-link')].slice(0, 25).map((a) => ({
      title: (a.innerText || '').replace(/\s+/g, ' ').trim(),
      href: a.href,
    }))
  );
  const snippets = await page.evaluate(() =>
    [...document.querySelectorAll('.result-snippet')].slice(0, 25).map((s) => s.innerText.replace(/\s+/g, ' ').trim())
  );
  await ctx.close();
  return results.map((r, i) => ({ ...r, snippet: snippets[i] || '' }));
}

function report(d) {
  console.log(`# URL     ${d.finalUrl}`);
  console.log(`# status  ${d.status}`);
  console.log(`# title   ${d.title}`);
  console.log('');
  let text = d.text.replace(/\n{3,}/g, '\n\n').trim();
  if (text.length > MAX) text = text.slice(0, MAX) + `\n...[truncated at ${MAX}]`;
  console.log(text);
  if (has('--links')) {
    console.log('\n--- LINKS ---');
    for (const l of d.links) console.log(`${l.text} -> ${l.href}`);
  }
}

const browser = await chromium.launch({ executablePath: CHROME, headless: !has('--headed'), args: ['--no-sandbox'] }).catch((e) => {
  console.error(`LAUNCH FAIL ${e.message}`);
  process.exit(1);
});

try {
  if (has('--search')) {
    const r = await search(browser, String(val('--search')));
    if (!r.length) console.log('NO RESULTS (selector miss - report, do not guess)');
    for (const x of r) console.log(`- ${x.title}\n  ${x.href}\n  ${x.snippet}`);
  } else if (has('--batch')) {
    const list = readFileSync(String(val('--batch')), 'utf8').split('\n').map((s) => s.trim()).filter(Boolean);
    const outDir = String(val('--out-dir', 'research/sources/browse'));
    mkdirSync(outDir, { recursive: true });
    for (const u of list) {
      try {
        const d = await open(browser, u);
        const name = u.replace(/[^a-z0-9]+/gi, '_').slice(0, 90) + '.txt';
        writeFileSync(
          join(outDir, name),
          `# ${u}\n# final: ${d.finalUrl}\n# status: ${d.status}\n# fetched: ${new Date().toISOString()}\n\n${d.text}\n\n--- LINKS ---\n${d.links.map((l) => `${l.text} -> ${l.href}`).join('\n')}\n`,
          'utf8'
        );
        console.log(`OK   ${d.status} ${d.text.length}b ${u}`);
      } catch (e) {
        console.log(`FAIL ${u} :: ${e.message.slice(0, 160)}`);
      }
    }
  } else if (url) {
    const d = await open(browser, url);
    if (has('--shot')) await d.page?.screenshot?.({ path: String(val('--shot')) });
    if (has('--out')) {
      writeFileSync(String(val('--out')), d.text, 'utf8');
      console.log(`saved ${(d.text || '').length} chars -> ${val('--out')}`);
    } else report(d);
  } else {
    console.error('usage: node browse.mjs <url> | --search "q" | --batch file');
    process.exit(2);
  }
} finally {
  await browser.close();
}
