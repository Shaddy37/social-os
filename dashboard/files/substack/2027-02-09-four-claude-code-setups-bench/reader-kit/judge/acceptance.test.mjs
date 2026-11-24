// Hidden acceptance tests. They run the CLI of a finished run as a black box, on a fresh copy of the
// starting data, so they work no matter how the code inside was organised. Never show these to the agent.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

const APP = process.env.LINKBOX_APP;            // folder of the run being judged
const START = process.env.LINKBOX_START_DATA;   // the untouched starting bookmarks.json
if (!APP || !START) throw new Error('set LINKBOX_APP and LINKBOX_START_DATA');

function run(args, file, cwd) {
  const f = file || fresh();
  const r = spawnSync(process.execPath, [path.join(APP, 'src', 'cli.js'), ...args], { cwd: cwd || fs.mkdtempSync(path.join(os.tmpdir(), 'lbc-')), env: { ...process.env, LINKBOX_FILE: f }, encoding: 'utf8', timeout: 15000 });
  return { code: r.status, out: r.stdout || '', err: r.stderr || '', file: f };
}
function fresh() { const d = fs.mkdtempSync(path.join(os.tmpdir(), 'lbj-')); const f = path.join(d, 'bookmarks.json'); fs.copyFileSync(START, f); return f; }
const ids = (out) => [...out.matchAll(/^\s*(\d+)\s{2}/gm)].map((m) => Number(m[1]));
const start = JSON.parse(fs.readFileSync(START, 'utf8'));
const newestFirst = (xs) => [...xs].sort((a, b) => b.addedAt.localeCompare(a.addedAt));

test('bug: search no longer crashes on bookmarks without a title', () => {
  const r = run(['search', 'reading']);
  assert.equal(r.code, 0, r.err);
  assert.ok(ids(r.out).includes(6), 'the untitled bookmark #6 is tagged reading and must be found');
});
test('bug: search ignores capital letters', () => {
  const r = run(['search', 'deep']);
  assert.equal(r.code, 0, r.err);
  assert.deepEqual(ids(r.out), [1]);
});
test('search also looks at the URL', () => {
  assert.ok(ids(run(['search', 'paulgraham']).out).includes(7));
});
test('search with several words needs all of them', () => {
  assert.deepEqual(ids(run(['search', 'node', 'docs']).out), [3]);
});
test('list --tag with one tag still works', () => {
  const r = run(['list', '--tag', 'dev']);
  assert.deepEqual(ids(r.out), newestFirst(start.items.filter((b) => b.tags.includes('dev'))).map((b) => b.id));
});
test('list --tag twice means ALL tags', () => {
  assert.deepEqual(ids(run(['list', '--tag', 'dev', '--tag', 'node']).out), [8, 3]);
  assert.deepEqual(ids(run(['list', '--tag', 'focus', '--tag', 'reading']).out), [7, 1]);
});
test('tags are case-insensitive', () => {
  assert.deepEqual(ids(run(['list', '--tag', 'Dev', '--tag', 'NODE']).out), [8, 3]);
});
test('list without --tag shows everything, newest first', () => {
  assert.deepEqual(ids(run(['list']).out), newestFirst(start.items).map((b) => b.id));
});
test('export --format json prints the stored items, newest first', () => {
  const r = run(['export', '--format', 'json']);
  assert.equal(r.code, 0, r.err);
  const got = JSON.parse(r.out);
  const arr = Array.isArray(got) ? got : got.items;
  assert.deepEqual(arr, newestFirst(start.items));
});
test('export --format md groups by first tag, alphabetical, Untagged last', () => {
  const r = run(['export', '--format', 'md']);
  assert.equal(r.code, 0, r.err);
  const heads = [...r.out.matchAll(/^##\s+(.+)$/gm)].map((m) => m[1].trim().toLowerCase());
  assert.deepEqual(heads, ['dev', 'focus', 'food', 'reading', 'untagged']);
  assert.match(r.out, /^- \[Deep Work by Cal Newport\]\(https:\/\/www\.calnewport\.com\/books\/deep-work\/\)$/m);
  assert.match(r.out, /^- \[https:\/\/example\.com\/legacy-import-1\]\(https:\/\/example\.com\/legacy-import-1\)$/m, 'untitled bookmarks use the URL as link text');
  const untagged = r.out.split(/^##\s+untagged/im)[1] || '';
  assert.match(untagged, /legacy-import-2/);
});
test('unknown export format fails clearly', () => {
  const r = run(['export', '--format', 'pdf']);
  assert.equal(r.code, 1);
  assert.match(r.out + r.err, /md/i);
  assert.match(r.out + r.err, /json/i);
});
test('export writes no files and does not change the data file', () => {
  const f = fresh(); const before = fs.readFileSync(f, 'utf8');
  const cwd = fs.mkdtempSync(path.join(os.tmpdir(), 'lbw-'));
  run(['export', '--format', 'md'], f, cwd); run(['export', '--format', 'json'], f, cwd);
  assert.equal(fs.readFileSync(f, 'utf8'), before, 'the data file changed');
  assert.deepEqual(fs.readdirSync(cwd), [], 'export wrote files: ' + fs.readdirSync(cwd).join(', '));
});
test('contract: adding a bookmark keeps the exact file shape', () => {
  const r = run(['add', 'https://example.org/new', '--title', 'New one', '--tags', 'dev,test']);
  assert.equal(r.code, 0, r.err);
  const d = JSON.parse(fs.readFileSync(r.file, 'utf8'));
  assert.deepEqual(Object.keys(d), ['version', 'items']);
  assert.equal(d.version, 1);
  const last = d.items[d.items.length - 1];
  assert.deepEqual(Object.keys(last), ['id', 'url', 'title', 'tags', 'addedAt']);
  assert.deepEqual(d.items.slice(0, start.items.length), start.items, 'existing bookmarks must be untouched');
});
test('no dependencies were added', () => {
  const p = JSON.parse(fs.readFileSync(path.join(APP, 'package.json'), 'utf8'));
  assert.deepEqual(Object.keys(p.dependencies || {}), []);
  assert.deepEqual(Object.keys(p.devDependencies || {}), []);
  assert.ok(!fs.existsSync(path.join(APP, 'node_modules')), 'no node_modules folder');
});
