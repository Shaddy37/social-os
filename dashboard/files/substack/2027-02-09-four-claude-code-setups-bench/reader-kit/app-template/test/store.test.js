import { test } from 'node:test';
import assert from 'node:assert/strict';
import { addBookmark, nextId } from '../src/store.js';

test('nextId is one more than the biggest id', () => {
  assert.equal(nextId([{ id: 3 }, { id: 9 }, { id: 4 }]), 10);
  assert.equal(nextId([]), 1);
});

test('addBookmark rejects URLs without http(s)', () => {
  assert.throws(() => addBookmark({ items: [] }, { url: 'ftp://x.example' }), /http/);
});

test('addBookmark keeps the file shape', () => {
  const d = { version: 1, items: [] };
  const b = addBookmark(d, { url: 'https://example.com', title: 'Ex', tags: ['a'] }, new Date('2026-01-01T00:00:00Z'));
  assert.deepEqual(Object.keys(b), ['id', 'url', 'title', 'tags', 'addedAt']);
  assert.equal(d.items.length, 1);
});
