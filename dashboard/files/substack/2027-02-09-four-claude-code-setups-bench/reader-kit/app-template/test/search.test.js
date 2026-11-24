import { test } from 'node:test';
import assert from 'node:assert/strict';
import { search, byTag, sortNewest } from '../src/search.js';

const items = [
  { id: 1, url: 'https://a.example', title: 'Deep Work notes', tags: ['reading'], addedAt: '2026-01-02T00:00:00Z' },
  { id: 2, url: 'https://b.example', title: 'Recipe: dal', tags: ['food'], addedAt: '2026-01-03T00:00:00Z' },
];

test('search finds words in the title', () => {
  assert.deepEqual(search(items, 'Deep').map((b) => b.id), [1]);
});

test('byTag filters by one tag', () => {
  assert.deepEqual(byTag(items, 'food').map((b) => b.id), [2]);
});

test('sortNewest puts the latest first', () => {
  assert.deepEqual(sortNewest(items).map((b) => b.id), [2, 1]);
});
