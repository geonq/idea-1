#!/usr/bin/env node
/**
 * fetch.mjs - primary-source reader for machines where Windows schannel TLS is
 * broken (curl / Invoke-WebRequest / python-urllib fail with
 * SEC_E_NO_CREDENTIALS). Node ships its own OpenSSL and works.
 *
 * Usage:
 *   node analysis/tools/fetch.mjs <url> [--max 40000] [--links] [--raw] [--grep PATTERN]
 *   node analysis/tools/fetch.mjs --batch urls.txt [--out backup/dir]
 *
 * Prints readable text (tags stripped, entities decoded) plus the HTTP status,
 * content type and the final URL after redirects, so every claim can cite
 * the exact source it came from.
 */

import { writeFileSync, mkdirSync, readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';

const UA =
  'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36';

const ENTITIES = {
  amp: '&', lt: '<', gt: '>', quot: '"', apos: "'", nbsp: ' ',
  auml: 'ä', ouml: 'ö', uuml: 'ü', Auml: 'Ä', Ouml: 'Ö', Uuml: 'Ü', szlig: 'ß',
  euro: '€', ndash: '–', mdash: '—', hellip: '…', sect: '§',
  laquo: '«', raquo: '»', bdquo: '„', ldquo: '“', rdquo: '”', sbquo: '‚',
  lsquo: '‘', rsquo: '’', copy: '©', reg: '®', trade: '™', times: '×', deg: '°',
};

function decode(s) {
  return s
    .replace(/&#x([0-9a-fA-F]+);/g, (_, h) => safeChr(parseInt(h, 16)))
    .replace(/&#(\d+);/g, (_, d) => safeChr(parseInt(d, 10)))
    .replace(/&([a-zA-Z]+);/g, (m, n) => ENTITIES[n] ?? m);
}
function safeChr(cp) {
  try { return String.fromCodePoint(cp); } catch { return ''; }
}

function toText(html) {
  const links = [...html.matchAll(/<a\b[^>]*href="([^"]+)"[^>]*>([\s\S]*?)<\/a>/gi)].map(
    (m) => `${strip(m[2]).slice(0, 90)} -> ${m[1]}`
  );
  let t = html
    .replace(/<script[\s\S]*?<\/script>/gi, ' ')
    .replace(/<style[\s\S]*?<\/style>/gi, ' ')
    .replace(/<noscript[\s\S]*?<\/noscript>/gi, ' ')
    .replace(/<!--[\s\S]*?-->/g, ' ')
    .replace(/<\/(p|div|li|tr|h[1-6]|section|article|br)>/gi, '\n')
    .replace(/<br\s*\/?>/gi, '\n')
    .replace(/<\/t[dh]>/gi, '\t')
    .replace(/<[^>]+>/g, ' ');
  t = decode(t)
    .replace(/[ \t\u00a0]+/g, ' ')
    .replace(/\n\s*\n\s*\n+/g, '\n\n')
    .split('\n')
    .map((l) => l.trim())
    .filter((l) => l.length > 0)
    .join('\n');
  return { text: t, links };
}
function strip(s) { return decode(s.replace(/<[^>]+>/g, '')).replace(/\s+/g, ' ').trim(); }

async function fetchOne(url, opts = {}) {
  const max = opts.max ?? 40000;
  const res = await fetch(url, {
    redirect: 'follow',
    headers: { 'user-agent': UA, accept: 'text/html,application/xhtml+xml,text/plain,*/*' },
  });
  const ct = res.headers.get('content-type') || '';
  const buf = Buffer.from(await res.arrayBuffer());
  let body;
  if (/pdf/i.test(ct) || /\.pdf$/i.test(url)) {
    body = `[PDF ${(buf.length / 1024).toFixed(0)} KB - extract with: python -c "import pypdf..." or open manually]\n`
      + buf.toString('latin1').replace(/[^\x20-\x7e\n]/g, ' ').replace(/\s+/g, ' ').slice(0, max);
  } else if (/json/i.test(ct)) {
    body = buf.toString('utf8');
  } else {
    const { text, links } = toText(buf.toString('utf8'));
    body = text + (opts.links ? `\n\n--- LINKS ---\n${links.join('\n')}` : '');
  }
  if (opts.grep) {
    const re = new RegExp(opts.grep, 'gi');
    const lines = body.split('\n').filter((l) => re.test(l));
    body = lines.length ? lines.join('\n') : `[no line matched /${opts.grep}/]`;
  }
  if (body.length > max) body = body.slice(0, max) + `\n...[truncated at ${max} chars]`;
  return { url, finalUrl: res.url, status: res.status, contentType: ct, bytes: buf.length, body, raw: buf };
}

const args = process.argv.slice(2);
const flag = (n, d = undefined) => { const i = args.indexOf(n); return i >= 0 ? (args[i + 1] ?? true) : d; };
const has = (n) => args.includes(n);

if (has('--batch')) {
  const list = readFileSync(flag('--batch'), 'utf8').split('\n').map((s) => s.trim()).filter(Boolean);
  const out = flag('--out');
  if (out) mkdirSync(out, { recursive: true });
  for (const u of list) {
    try {
      const r = await fetchOne(u, { max: Number(flag('--max', 200000)) });
      const name = u.replace(/[^a-z0-9]+/gi, '_').slice(0, 90) + '.txt';
      const head = `# ${u}\n# final: ${r.finalUrl}\n# status: ${r.status}  type: ${r.contentType}  bytes: ${r.bytes}\n\n`;
      if (out) { mkdirSync(dirname(join(out, name)), { recursive: true }); writeFileSync(join(out, name), head + r.body, 'utf8'); }
      console.log(`OK   ${r.status} ${r.bytes}b ${u}`);
    } catch (e) {
      console.log(`FAIL ${u} :: ${e.message}`);
    }
  }
} else {
  const url = args.find((a) => a.startsWith('http'));
  if (!url) { console.error('usage: node fetch.mjs <url> [--max N] [--links] [--grep PATTERN]'); process.exit(2); }
  try {
    const r = await fetchOne(url, {
      max: Number(flag('--max', 40000)),
      links: has('--links'),
      grep: flag('--grep'),
    });
    console.log(`# URL     ${r.url}`);
    console.log(`# final   ${r.finalUrl}`);
    console.log(`# status  ${r.status}  type: ${r.contentType}  bytes: ${r.bytes}`);
    console.log('');
    console.log(r.body);
  } catch (e) {
    console.error(`FAIL ${url} :: ${e.message}`);
    process.exit(1);
  }
}
