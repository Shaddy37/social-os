// Page to Prompt: HTML to Markdown engine.
// Runs inside the page (injected by chrome.scripting) and in tests.
// No dependencies, no network, no eval. Read-only: it never changes the page.
(() => {
  const P2P = (globalThis.P2P = globalThis.P2P || {});

  const SKIP_TAGS = new Set([
    'SCRIPT', 'STYLE', 'NOSCRIPT', 'TEMPLATE', 'SVG', 'CANVAS', 'IFRAME',
    'OBJECT', 'EMBED', 'FORM', 'BUTTON', 'INPUT', 'SELECT', 'TEXTAREA',
    'DIALOG', 'VIDEO', 'AUDIO', 'MAP', 'LINK', 'META', 'HEAD'
  ]);

  const BLOCK_TAGS = new Set([
    'ADDRESS', 'ARTICLE', 'ASIDE', 'BODY', 'DETAILS', 'DIV', 'DL', 'FIELDSET',
    'FIGURE', 'FOOTER', 'HEADER', 'HGROUP', 'MAIN', 'NAV', 'SECTION', 'SUMMARY', 'HTML'
  ]);

  const INDENT = String.fromCharCode(0xE000); // private-use placeholder so the final whitespace pass keeps list indents
  const CODE_MARK = String.fromCharCode(0xE001);
  const INDENT_RE = new RegExp(INDENT, 'g');
  const CODE_RE = new RegExp(CODE_MARK + '(\\d+)' + CODE_MARK, 'g');
  const NESTED_LIST_GAP = new RegExp('\\n{2,}(?=(?:' + INDENT + ')*(?:- |\\d+\\. ))', 'g');

  function absUrl(url, base) {
    if (!url) return '';
    try { return new URL(url, base).href; } catch (e) { return url; }
  }

  function escapeText(text) {
    return text
      .replace(/\\/g, '\\\\')
      .replace(/([*`])/g, '\\$1')
      .replace(/(^|[^A-Za-z0-9])_|_(?=[^A-Za-z0-9]|$)/g, (m) => m.replace('_', '\\_'));
  }

  function wrap(text, mark) {
    if (!text || !text.trim() || text.includes('\n')) return text;
    const m = text.match(/^(\s*)([\s\S]*?)(\s*)$/);
    return `${m[1]}${mark}${m[2]}${mark}${m[3]}`;
  }

  function langOf(pre) {
    const nodes = [pre, pre.querySelector && pre.querySelector('code')].filter(Boolean);
    for (const n of nodes) {
      const cls = (n.getAttribute && n.getAttribute('class')) || '';
      const m = cls.match(/(?:^|\s)(?:language|lang)-([A-Za-z0-9_+#.-]+)/);
      if (m) return m[1].toLowerCase();
      const data = n.getAttribute && (n.getAttribute('data-lang') || n.getAttribute('data-language'));
      if (data) return data.toLowerCase();
    }
    return '';
  }

  function cellText(cell, ctx) {
    const inner = Array.from(cell.childNodes).map((c) => render(c, ctx)).join('');
    return inner.replace(/\n+/g, ' ').replace(/\|/g, '\\|').replace(/\s+/g, ' ').trim();
  }

  function renderTable(table, ctx) {
    const rows = Array.from(table.querySelectorAll('tr')).filter((tr) => tr.closest('table') === table);
    if (!rows.length) return '';
    const grid = rows.map((tr) =>
      Array.from(tr.children).filter((c) => c.nodeName === 'TH' || c.nodeName === 'TD').map((c) => cellText(c, ctx))
    ).filter((r) => r.length);
    if (!grid.length) return '';
    const width = Math.max(...grid.map((r) => r.length));
    // A one-column "table" used for layout reads better as plain paragraphs.
    if (width === 1) return '\n\n' + grid.map((r) => r[0]).filter(Boolean).join('\n\n') + '\n\n';
    const pad = (r) => r.concat(Array(width - r.length).fill(''));
    const header = pad(grid[0]);
    const body = grid.slice(1).map(pad);
    const line = (r) => '| ' + r.map((c) => c || ' ').join(' | ') + ' |';
    const sep = '| ' + header.map(() => '---').join(' | ') + ' |';
    return '\n\n' + [line(header), sep, ...body.map(line)].join('\n') + '\n\n';
  }

  function renderList(list, ctx, ordered) {
    let n = parseInt(list.getAttribute('start') || '1', 10);
    if (Number.isNaN(n)) n = 1;
    const out = [];
    for (const li of Array.from(list.children)) {
      if (li.nodeName !== 'LI') continue;
      if (ctx.skip && ctx.skip(li)) continue;
      const marker = ordered ? `${n++}. ` : '- ';
      let prefix = '';
      const box = li.querySelector(':scope > input[type="checkbox"], :scope > label > input[type="checkbox"], :scope > p > input[type="checkbox"]');
      if (box) prefix = box.checked || box.hasAttribute('checked') ? '[x] ' : '[ ] ';
      let inner = Array.from(li.childNodes).map((c) => render(c, ctx)).join('');
      inner = tidy(inner).trim().replace(NESTED_LIST_GAP, '\n');
      if (!inner && !prefix) continue;
      const indent = INDENT.repeat(marker.length);
      const lines = inner.split('\n');
      const rest = lines.slice(1).map((l) => (l ? indent + l : ''));
      out.push(marker + prefix + lines[0] + (rest.length ? '\n' + rest.join('\n') : ''));
    }
    return out.length ? '\n\n' + out.join('\n') + '\n\n' : '';
  }

  function tidy(s) {
    return s.replace(/[ \t]+\n/g, '\n').replace(/\n[ \t]+/g, '\n').replace(/\n{3,}/g, '\n\n');
  }

  function render(node, ctx) {
    const type = node.nodeType;
    if (type === 3) {
      const text = node.nodeValue || '';
      if (ctx.pre) return text;
      return escapeText(text.replace(/\s+/g, ' '));
    }
    if (type === 9) return render(node.body || node.documentElement, ctx);
    if (type === 11) return Array.from(node.childNodes).map((c) => render(c, ctx)).join('');
    if (type !== 1) return '';

    const tag = node.nodeName.toUpperCase();
    if (SKIP_TAGS.has(tag)) return '';
    if (ctx.skip && ctx.skip(node)) return '';

    const kids = () => Array.from(node.childNodes).map((c) => render(c, ctx)).join('');

    switch (tag) {
      case 'H1': case 'H2': case 'H3': case 'H4': case 'H5': case 'H6': {
        const level = Number(tag[1]);
        const t = kids().replace(/\s+/g, ' ').trim();
        return t ? `\n\n${'#'.repeat(level)} ${t}\n\n` : '';
      }
      case 'P': {
        const t = kids().trim();
        return t ? `\n\n${t}\n\n` : '';
      }
      case 'BR': return '\n';
      case 'HR': return '\n\n---\n\n';
      case 'STRONG': case 'B': return wrap(kids(), '**');
      case 'EM': case 'I': case 'CITE': return wrap(kids(), '_');
      case 'DEL': case 'S': case 'STRIKE': return wrap(kids(), '~~');
      case 'MARK': return wrap(kids(), '==');
      case 'SUP': { const t = kids().trim(); return t ? `^${t}` : ''; }
      case 'CODE': case 'KBD': case 'SAMP': {
        if (ctx.pre) return node.textContent;
        const t = (node.textContent || '').replace(/\s+/g, ' ');
        if (!t.trim()) return '';
        const fence = t.includes('`') ? '``' : '`';
        const pad = t.startsWith('`') || t.endsWith('`') ? ' ' : '';
        return `${fence}${pad}${t}${pad}${fence}`;
      }
      case 'PRE': {
        const code = (node.textContent || '').replace(/^\n/, '').replace(/\s+$/, '');
        if (!code) return '';
        const fence = code.includes('```') ? '~~~~' : '```';
        ctx.code.push(`${fence}${langOf(node)}\n${code}\n${fence}`);
        return `\n\n${CODE_MARK}${ctx.code.length - 1}${CODE_MARK}\n\n`;
      }
      case 'A': {
        const t = kids().replace(/\s+/g, ' ').trim();
        const href = (node.getAttribute('href') || '').trim();
        if (!t) return '';
        if (!href || /^(javascript:|#)/i.test(href)) return t;
        const url = absUrl(href, ctx.base);
        if (t === url || t === href) return `<${url}>`;
        return `[${t.replace(/([\[\]])/g, '\\$1')}](${url.replace(/\s/g, '%20').replace(/\)/g, '%29')})`;
      }
      case 'IMG': {
        const src = node.getAttribute('src') || node.getAttribute('data-src') || '';
        if (!src || src.startsWith('data:')) return '';
        const alt = (node.getAttribute('alt') || '').replace(/[\[\]\n]/g, ' ').replace(/\s+/g, ' ').trim();
        if (!ctx.images) return alt ? `[Image: ${alt}]` : '';
        return `![${alt}](${absUrl(src, ctx.base)})`;
      }
      case 'UL': case 'MENU': return renderList(node, ctx, false);
      case 'OL': return renderList(node, ctx, true);
      case 'LI': { const t = tidy(kids()).trim(); return t ? `\n\n- ${t}\n\n` : ''; }
      case 'BLOCKQUOTE': {
        const inner = tidy(kids()).trim();
        if (!inner) return '';
        return '\n\n' + inner.split('\n').map((l) => (l.trim() ? `> ${l}` : '>')).join('\n') + '\n\n';
      }
      case 'TABLE': return renderTable(node, ctx);
      case 'FIGCAPTION': { const t = kids().replace(/\s+/g, ' ').trim(); return t ? `\n\n_${t}_\n\n` : ''; }
      case 'DT': { const t = kids().replace(/\s+/g, ' ').trim(); return t ? `\n\n**${t}**\n` : ''; }
      case 'DD': { const t = tidy(kids()).trim(); return t ? `${t}\n\n` : ''; }
      case 'SUMMARY': { const t = kids().replace(/\s+/g, ' ').trim(); return t ? `\n\n**${t}**\n\n` : ''; }
      default:
        if (BLOCK_TAGS.has(tag)) return `\n\n${kids()}\n\n`;
        return kids();
    }
  }

  /**
   * Convert a DOM node (element, document or fragment) to Markdown.
   * options.base   base URL for relative links and images
   * options.skip   function(element) => true to drop that element and its children
   * options.images keep images as ![alt](src) (default true)
   */
  P2P.toMarkdown = function toMarkdown(root, options = {}) {
    const ctx = {
      base: options.base || (globalThis.document && document.baseURI) || '',
      skip: options.skip || null,
      images: options.images !== false,
      code: [],
      pre: false
    };
    let md = render(root, ctx);
    md = tidy(md)
      .split('\n')
      .map((l) => l.replace(/^[ \t]+|[ \t]+$/g, ''))
      .join('\n')
      .replace(INDENT_RE, ' ')
      .replace(/\n{3,}/g, '\n\n')
      .trim();
    md = md.replace(CODE_RE, (_, i) => ctx.code[Number(i)]);
    return md;
  };
})();
