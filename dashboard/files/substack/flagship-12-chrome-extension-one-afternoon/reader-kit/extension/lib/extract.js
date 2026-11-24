// Page to Prompt: finds the main content of a page (or the user's selection)
// and returns clean Markdown plus metadata. Read-only. No network. No eval.
(() => {
  const P2P = (globalThis.P2P = globalThis.P2P || {});

  // Elements that are almost never the content you want to paste into an AI.
  const NOISE_SELECTOR = [
    'nav', 'aside', 'footer', 'form', 'dialog',
    '[role="navigation"]', '[role="complementary"]', '[role="contentinfo"]',
    '[role="banner"]', '[role="search"]', '[role="dialog"]', '[role="alertdialog"]',
    '[aria-hidden="true"]', '[hidden]'
  ].join(',');

  // Class or id tokens that mark clutter. Matched as whole tokens, so
  // "share-bar" matches but "shareholders" does not.
  const NOISE_TOKENS = /(^|[\s_-])(share|sharing|social|newsletter|subscribe|signup|related|recommended|comments?|disqus|advert|advertisement|ads?|ad-slot|sponsor(ed)?|promo|cookie|consent|gdpr|banner|popup|modal|breadcrumbs?|toc|table-of-contents|sidebar|pagination|author-bio|sr-only|visually-hidden|screen-reader-text)([\s_-]|$)/i;

  const CONTENT_HINTS = [
    '[itemprop="articleBody"]', '.entry-content', '.post-content', '.article-content',
    '.article-body', '.post-body', '.story-body', '.markdown-body', '.prose',
    'article', 'main', '[role="main"]', '#content', '#main'
  ];

  function textLen(el) {
    return ((el && el.textContent) || '').replace(/\s+/g, ' ').trim().length;
  }

  function linkDensity(el) {
    const total = textLen(el) || 1;
    let links = 0;
    el.querySelectorAll('a').forEach((a) => { links += textLen(a); });
    return links / total;
  }

  function tokensOf(el) {
    const cls = typeof el.className === 'string' ? el.className : (el.getAttribute && el.getAttribute('class')) || '';
    return `${cls} ${el.id || ''}`;
  }

  function isNoise(el) {
    if (el.matches && el.matches(NOISE_SELECTOR)) {
      // Keep <details> content and figures even if a site marks them oddly.
      if (el.nodeName === 'DETAILS') return false;
      return true;
    }
    return NOISE_TOKENS.test(tokensOf(el));
  }

  function isHiddenLive(el) {
    if (el.closest && el.closest('details')) return false; // closed FAQ answers are real content
    if (typeof el.checkVisibility === 'function') {
      return !el.checkVisibility({ checkVisibilityCSS: true, checkOpacity: false });
    }
    if (globalThis.getComputedStyle) {
      const cs = getComputedStyle(el);
      return cs.display === 'none' || cs.visibility === 'hidden';
    }
    return false;
  }

  function scoreCandidates(doc) {
    const scores = new Map();
    doc.body.querySelectorAll('p, pre, li, td, blockquote').forEach((p) => {
      const len = textLen(p);
      if (len < 40) return;
      const add = 1 + Math.min(len / 100, 3) + (p.textContent.split(',').length - 1) * 0.1;
      const parent = p.parentElement;
      const grand = parent && parent.parentElement;
      if (parent) scores.set(parent, (scores.get(parent) || 0) + add);
      if (grand) scores.set(grand, (scores.get(grand) || 0) + add / 2);
    });
    let best = null;
    let bestScore = 0;
    scores.forEach((score, el) => {
      if (isNoise(el)) return;
      const adjusted = score * (1 - Math.min(linkDensity(el), 0.9));
      if (adjusted > bestScore) { best = el; bestScore = adjusted; }
    });
    return best;
  }

  function findMain(doc) {
    for (const sel of CONTENT_HINTS) {
      const found = Array.from(doc.querySelectorAll(sel)).filter((el) => !isNoise(el));
      if (!found.length) continue;
      const biggest = found.sort((a, b) => textLen(b) - textLen(a))[0];
      if (textLen(biggest) >= 250) return biggest;
    }
    return scoreCandidates(doc) || doc.body;
  }

  function meta(doc, names) {
    for (const n of names) {
      const el = doc.querySelector(`meta[property="${n}"], meta[name="${n}"], meta[itemprop="${n}"]`);
      const v = el && el.getAttribute('content');
      if (v && v.trim()) return v.trim();
    }
    return '';
  }

  function readMeta(doc) {
    const h1 = doc.querySelector('h1');
    const title = meta(doc, ['og:title', 'twitter:title']) || (h1 && h1.textContent.replace(/\s+/g, ' ').trim()) || doc.title || 'Untitled page';
    let published = meta(doc, ['article:published_time', 'datePublished', 'pubdate', 'date']);
    if (!published) {
      const t = doc.querySelector('time[datetime]');
      if (t) published = t.getAttribute('datetime');
    }
    return {
      title: title.replace(/\s+/g, ' ').trim(),
      byline: meta(doc, ['author', 'article:author', 'parsely-author']),
      site: meta(doc, ['og:site_name', 'application-name']) || (globalThis.location ? location.hostname : ''),
      published: published ? published.slice(0, 10) : ''
    };
  }

  function words(md) {
    const m = md.replace(/```[\s\S]*?```/g, ' ').match(/[\p{L}\p{N}][\p{L}\p{N}'’-]*/gu);
    return m ? m.length : 0;
  }

  function header(info, url) {
    const lines = [`# ${info.title}`, '', `Source: ${url}`];
    const extra = [];
    if (info.byline) extra.push(`Author: ${info.byline}`);
    if (info.published) extra.push(`Published: ${info.published}`);
    if (extra.length) lines.push(extra.join(' | '));
    lines.push(`Clipped: ${new Date().toISOString().slice(0, 10)}`, '', '---', '', '');
    return lines.join('\n');
  }

  /**
   * options.ignoreSelection  clip the whole page even if text is selected
   * options.includeMeta      add the title / source / date header (default true)
   * options.images           keep images as Markdown (default true)
   */
  P2P.extract = function extract(options = {}) {
    const doc = document;
    const url = location.href;
    const info = readMeta(doc);
    const sel = globalThis.getSelection ? getSelection() : null;
    const hasSelection = !options.ignoreSelection && sel && sel.rangeCount > 0 && !sel.isCollapsed && sel.toString().trim().length > 0;

    let body;
    let mode;
    if (hasSelection) {
      const frag = doc.createDocumentFragment();
      for (let i = 0; i < sel.rangeCount; i++) frag.appendChild(sel.getRangeAt(i).cloneContents());
      body = P2P.toMarkdown(frag, { base: doc.baseURI, images: options.images !== false });
      mode = 'selection';
    } else {
      const root = findMain(doc);
      // Inside the content, a small <aside> is usually a callout ("Note: ..."), so keep it
      // unless it is mostly links or is marked as clutter.
      const keepCallout = (el) => el.nodeName === 'ASIDE' && !NOISE_TOKENS.test(tokensOf(el)) && linkDensity(el) < 0.5;
      const skip = (el) => el !== root && (isHiddenLive(el) || (isNoise(el) && !keepCallout(el)));
      body = P2P.toMarkdown(root, { base: doc.baseURI, skip, images: options.images !== false });
      mode = 'page';
      // The page title usually repeats as the first heading. Keep one copy.
      const first = body.match(/^#{1,2} (.+)\n*/);
      if (first && first[1].trim().toLowerCase() === info.title.toLowerCase()) body = body.slice(first[0].length);
    }

    const markdown = (options.includeMeta === false ? '' : header(info, url)) + body.trim() + '\n';
    return {
      ok: body.trim().length > 0,
      mode,
      url,
      title: info.title,
      markdown,
      words: words(body),
      chars: markdown.length,
      tokensEstimate: Math.ceil(markdown.length / 4)
    };
  };
})();
