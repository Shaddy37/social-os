// Folder links (All slides folder, MP4 version) download as one .zip; a second link opens the gallery view. (mission 172)
const fileLink = (k, u) => {
  if (!u.startsWith('http') && !/^\/?(files|assets)\//.test(u)) return `<span style="opacity:.6;font-size:12px;padding:0 8px" title="Source file in the repo, open it in your editor">📄 ${esc(k)}: ${esc(u)}</span>`;
  const dirLike = !u.startsWith('http') && /\/$/.test(u);
  if (!dirLike) return `<a href="${esc(u)}" target="_blank" rel="noopener">${fileIcon(k, u)} ${fileLabel(k, u)}</a>`;
  return `<a href="${esc(u + '?zip=1')}" download>⬇ ${fileLabel(k, u)} (.zip)</a><a href="${esc(u)}" target="_blank" rel="noopener" style="opacity:.75">👁 View ${k === 'mp4' ? 'videos' : 'slides'}</a>`;
};
