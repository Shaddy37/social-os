// Search and filter helpers used by the CLI.

export function search(items, query) {
  return items.filter((b) => b.title.includes(query) || b.tags.includes(query));
}

export function byTag(items, tag) {
  return items.filter((b) => b.tags.includes(tag));
}

export function sortNewest(items) {
  return [...items].sort((a, b) => b.addedAt.localeCompare(a.addedAt));
}
