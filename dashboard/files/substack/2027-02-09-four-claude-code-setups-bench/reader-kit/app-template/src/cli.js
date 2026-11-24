#!/usr/bin/env node
import { load, save, addBookmark } from './store.js';
import { search, byTag, sortNewest } from './search.js';

const [cmd, ...rest] = process.argv.slice(2);

function flag(name) {
  const i = rest.indexOf(name);
  return i === -1 ? undefined : rest[i + 1];
}

function show(items) {
  if (!items.length) { console.log('No bookmarks.'); return; }
  for (const b of items) console.log(`${String(b.id).padStart(3)}  ${b.title || '(no title)'}  ${b.url}${b.tags.length ? '  [' + b.tags.join(', ') + ']' : ''}`);
}

try {
  const data = load();
  if (cmd === 'add') {
    const url = rest[0];
    const tags = (flag('--tags') || '').split(',').map((t) => t.trim()).filter(Boolean);
    const item = addBookmark(data, { url, title: flag('--title'), tags });
    save(data);
    console.log(`Added #${item.id}`);
  } else if (cmd === 'list') {
    const tag = flag('--tag');
    show(sortNewest(tag ? byTag(data.items, tag) : data.items));
  } else if (cmd === 'search') {
    show(sortNewest(search(data.items, rest.join(' '))));
  } else {
    console.log('Usage: linkbox add <url> [--title "Title"] [--tags a,b]\n       linkbox list [--tag name]\n       linkbox search <words>');
    process.exitCode = cmd ? 1 : 0;
  }
} catch (err) {
  console.error('Error: ' + err.message);
  process.exitCode = 1;
}
