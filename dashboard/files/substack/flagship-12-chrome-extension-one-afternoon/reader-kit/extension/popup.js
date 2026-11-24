// Page to Prompt popup. Everything runs locally: the page is read on demand
// (activeTab + scripting), clips are kept in chrome.storage.local, nothing is sent anywhere.

const $ = (id) => document.getElementById(id);
const HISTORY_KEY = 'history';
const SETTINGS_KEY = 'settings';
const MAX_HISTORY = 20;
const MAX_STORED_CHARS = 200000;

const TEMPLATES = {
  plain: '{{content}}',
  summary: 'Summarize the page below in 5 bullet points, then give me the single most useful takeaway. Quote numbers exactly as written.\n\n{{content}}',
  actions: 'Read the page below and list every concrete action, step or recommendation as a checklist. Skip anything vague.\n\n{{content}}',
  explain: 'Explain the page below to someone new to the topic. Define every term the first time it appears, then give one real-world example.\n\n{{content}}',
  factcheck: 'List every factual claim in the page below (numbers, dates, names, cause-and-effect statements). For each one, say what source would confirm it. Do not judge them yet.\n\n{{content}}'
};

const state = { clip: null, tab: null, settings: { template: 'plain', custom: '', includeMeta: true, images: true } };

function toast(msg) {
  const t = $('toast');
  t.textContent = msg;
  t.classList.add('show');
  clearTimeout(toast.timer);
  toast.timer = setTimeout(() => t.classList.remove('show'), 1800);
}

function fmt(n) { return Number(n || 0).toLocaleString('en-US'); }

function render() {
  const c = state.clip;
  if (!c) return;
  const key = state.settings.template;
  const tpl = key === 'custom' ? (state.settings.custom || '{{content}}') : TEMPLATES[key] || '{{content}}';
  const text = tpl.includes('{{content}}') ? tpl : `${tpl}\n\n{{content}}`;
  $('preview').value = text
    .replaceAll('{{title}}', c.title)
    .replaceAll('{{url}}', c.url)
    .replaceAll('{{content}}', c.markdown.trim());
  $('title').textContent = c.title;
  $('stats').textContent = `${fmt(c.words)} words · about ${fmt(Math.ceil($('preview').value.length / 4))} tokens`;
  $('mode').hidden = false;
  $('mode').textContent = c.mode === 'selection' ? 'Selection' : c.mode === 'history' ? 'Saved clip' : 'Whole page';
  $('whole').hidden = c.mode !== 'selection';
  $('copy').disabled = false;
  $('download').disabled = false;
}

function showError(title, text) {
  $('error').hidden = false;
  $('error-title').textContent = title;
  $('error-text').textContent = text;
  $('title').textContent = 'Nothing clipped yet';
  $('stats').textContent = '';
}

function explain(err, url) {
  const msg = String((err && err.message) || err || '');
  if (/^(chrome|edge|about|devtools|view-source|chrome-extension):/i.test(url || '') || /chrome:\/\/ URL/i.test(msg)) {
    return ['Browser pages are off limits', 'Chrome does not let extensions read its own pages (settings, new tab, other extensions). Open a normal website and try again.'];
  }
  if (/gallery cannot be scripted|chromewebstore\.google\.com|chrome\.google\.com\/webstore/i.test(msg + url)) {
    return ['The Chrome Web Store is protected', 'No extension can read Web Store pages. This is a Chrome rule, not a bug.'];
  }
  if (/^file:/i.test(url || '') || /file:\/\//i.test(msg)) {
    return ['Local files need one extra switch', 'Open chrome://extensions, click Details on Page to Prompt and turn on "Allow access to file URLs". Then reload this file.'];
  }
  if (/Cannot access contents|permission/i.test(msg)) {
    return ['Click the icon on the page itself', 'Chrome only lets Page to Prompt read a tab right after you click its icon or press Alt+Shift+M on that tab.'];
  }
  return ['This page could not be read', msg || 'Unknown error. Reload the page and try again.'];
}

async function targetTab() {
  // ?tabId= is only used by the automated tests, which open this popup as a normal tab.
  const forced = new URLSearchParams(location.search).get('tabId');
  if (forced) return chrome.tabs.get(Number(forced));
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  return tab;
}

async function clip({ ignoreSelection = false } = {}) {
  $('error').hidden = true;
  let tab;
  try {
    tab = await targetTab();
    state.tab = tab;
    if (!tab || tab.id === undefined) throw new Error('No active tab found.');
    await chrome.scripting.executeScript({ target: { tabId: tab.id }, files: ['lib/markdown.js', 'lib/extract.js'] });
    const [res] = await chrome.scripting.executeScript({
      target: { tabId: tab.id },
      func: (opts) => globalThis.P2P.extract(opts),
      args: [{ ignoreSelection, includeMeta: state.settings.includeMeta, images: state.settings.images }]
    });
    const data = res && res.result;
    if (!data || !data.ok) {
      showError('No readable text found', 'This page may draw its text on a canvas (like Google Docs), load it inside a frame, or still be loading. Try selecting the text you want first, then click the icon again.');
      return;
    }
    state.clip = data;
    render();
    await saveHistory(data);
  } catch (err) {
    console.warn('Page to Prompt:', err && err.message);
    const [t, x] = explain(err, tab && tab.url);
    showError(t, x);
  }
}

async function loadSettings() {
  const got = await chrome.storage.local.get(SETTINGS_KEY);
  Object.assign(state.settings, got[SETTINGS_KEY] || {});
  $('template').value = state.settings.template;
  $('custom').value = state.settings.custom;
  $('custom').hidden = state.settings.template !== 'custom';
  $('opt-meta').checked = state.settings.includeMeta;
  $('opt-images').checked = state.settings.images;
}

function saveSettings() { return chrome.storage.local.set({ [SETTINGS_KEY]: state.settings }); }

async function getHistory() {
  const got = await chrome.storage.local.get(HISTORY_KEY);
  return Array.isArray(got[HISTORY_KEY]) ? got[HISTORY_KEY] : [];
}

async function saveHistory(c) {
  const list = (await getHistory()).filter((h) => !(h.url === c.url && h.mode === c.mode));
  list.unshift({
    id: Date.now(),
    title: c.title,
    url: c.url,
    mode: c.mode,
    words: c.words,
    markdown: c.markdown.slice(0, MAX_STORED_CHARS),
    savedAt: new Date().toISOString()
  });
  await chrome.storage.local.set({ [HISTORY_KEY]: list.slice(0, MAX_HISTORY) });
  renderHistory();
}

async function renderHistory() {
  const list = await getHistory();
  const ol = $('history');
  ol.textContent = '';
  if (!list.length) {
    const li = document.createElement('li');
    li.className = 'empty';
    li.textContent = 'Your last 20 clips show up here.';
    ol.appendChild(li);
    return;
  }
  for (const h of list) {
    const li = document.createElement('li');
    li.dataset.id = String(h.id);
    const t = document.createElement('span');
    t.className = 'h-title';
    t.textContent = h.title;
    const m = document.createElement('span');
    m.className = 'h-meta';
    m.textContent = `${fmt(h.words)} w · ${new Date(h.savedAt).toLocaleDateString('en-US', { month: 'short', day: 'numeric' })}`;
    li.append(t, m);
    li.addEventListener('click', () => {
      state.clip = { ...h, mode: 'history', tokensEstimate: Math.ceil(h.markdown.length / 4) };
      $('error').hidden = true;
      render();
      toast('Loaded saved clip');
    });
    ol.appendChild(li);
  }
}

async function copyText(text) {
  try {
    await navigator.clipboard.writeText(text);
  } catch (e) {
    // Fallback for the rare case the popup lost focus ("Document is not focused").
    const ta = $('preview');
    ta.focus();
    ta.select();
    if (!document.execCommand('copy')) throw e;
  }
}

function slug(s) {
  return (s || 'clip').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 60) || 'clip';
}

function download() {
  const text = $('preview').value;
  const blob = new Blob([text], { type: 'text/markdown;charset=utf-8' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = `${slug(state.clip && state.clip.title)}-${new Date().toISOString().slice(0, 10)}.md`;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 5000);
  toast('Saved .md file');
}

function wire() {
  $('copy').addEventListener('click', async () => {
    try {
      await copyText($('preview').value);
      toast(`Copied ${fmt(state.clip ? state.clip.words : 0)} words`);
    } catch (e) {
      toast('Copy failed. Select the text and press Ctrl+C.');
    }
  });
  $('download').addEventListener('click', download);
  $('whole').addEventListener('click', () => clip({ ignoreSelection: true }));
  $('template').addEventListener('change', async (e) => {
    state.settings.template = e.target.value;
    $('custom').hidden = e.target.value !== 'custom';
    await saveSettings();
    render();
  });
  $('custom').addEventListener('input', async (e) => {
    state.settings.custom = e.target.value;
    await saveSettings();
    render();
  });
  $('opt-meta').addEventListener('change', async (e) => { state.settings.includeMeta = e.target.checked; await saveSettings(); clip(); });
  $('opt-images').addEventListener('change', async (e) => { state.settings.images = e.target.checked; await saveSettings(); clip(); });
  $('clear').addEventListener('click', async () => {
    await chrome.storage.local.remove(HISTORY_KEY);
    renderHistory();
    toast('History cleared');
  });
}

(async function init() {
  wire();
  await loadSettings();
  renderHistory();
  await clip();
})();
