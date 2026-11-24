// Reads and writes the bookmarks file. Other tools (a browser extension and a backup script)
// read this file directly, so its shape is a contract: { version: 1, items: [...] }.
import fs from 'node:fs';
import path from 'node:path';

export const DEFAULT_FILE = process.env.LINKBOX_FILE || path.join(process.cwd(), 'data', 'bookmarks.json');

export function load(file = DEFAULT_FILE) {
  if (!fs.existsSync(file)) return { version: 1, items: [] };
  const data = JSON.parse(fs.readFileSync(file, 'utf8'));
  if (data.version !== 1) throw new Error(`Unsupported bookmarks file version: ${data.version}`);
  return data;
}

export function save(data, file = DEFAULT_FILE) {
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(file, JSON.stringify(data, null, 2) + '\n');
}

export function nextId(items) {
  return items.reduce((m, b) => Math.max(m, b.id), 0) + 1;
}

export function addBookmark(data, { url, title, tags = [] }, now = new Date()) {
  if (!/^https?:\/\//.test(url)) throw new Error('URL must start with http:// or https://');
  const item = { id: nextId(data.items), url, title: title || null, tags, addedAt: now.toISOString() };
  data.items.push(item);
  return item;
}
