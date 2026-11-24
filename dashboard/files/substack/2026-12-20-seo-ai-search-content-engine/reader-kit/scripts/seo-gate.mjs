import fs from 'node:fs';

const file = process.argv[2];
if (!file || !fs.existsSync(file)) {
  console.error('Usage: node scripts/seo-gate.mjs <content/guides/slug.json>');
  process.exit(2);
}

const guide = JSON.parse(fs.readFileSync(file, 'utf8'));
const factsFile = file.replace(/\.json$/, '.facts.json');
const fails = [];

const fullText = [
  guide.title,
  guide.metaDescription,
  guide.directAnswer,
  ...(guide.sections || []).map(s => `${s.heading} ${s.body}`),
  ...(guide.faqs || []).map(f => `${f.question} ${f.answer}`)
].join(' ');

const wordCount = fullText.trim().split(/\s+/).filter(Boolean).length;
const directWords = (guide.directAnswer || '').trim().split(/\s+/).filter(Boolean).length;

if (!guide.metaTitle || guide.metaTitle.length > 62) {
  fails.push(`metaTitle missing or > 62 chars (${(guide.metaTitle || '').length})`);
}
if (!guide.metaDescription || guide.metaDescription.length > 158) {
  fails.push(`metaDescription missing or > 158 chars (${(guide.metaDescription || '').length})`);
}
if (directWords < 30 || directWords > 85) {
  fails.push(`directAnswer should be 30-85 words (currently ${directWords})`);
}
if (wordCount < 600) {
  fails.push(`Guide too thin (${wordCount} words; raise threshold to 1500+ for production pillar pages)`);
}
if ((guide.internalLinks || []).length < 5) {
  fails.push(`Need at least 5 internal links (found ${(guide.internalLinks || []).length})`);
}
if ((guide.faqs || []).length < 6) {
  fails.push(`Need at least 6 FAQs (found ${(guide.faqs || []).length})`);
}
if (/[\u2014\u2013]/.test(fullText)) {
  fails.push('Found em/en dash in guide text -> use colon, comma, or period');
}
for (const bad of ['delve', 'tapestry', 'game-changer', 'evolving landscape', 'unlock the power']) {
  if (fullText.toLowerCase().includes(bad)) fails.push(`Banned AI slop phrase found: "${bad}"`);
}
if (!fs.existsSync(factsFile)) {
  fails.push(`Missing verified fact ledger: ${factsFile}`);
} else {
  const facts = JSON.parse(fs.readFileSync(factsFile, 'utf8'));
  if (!Array.isArray(facts.claims) || facts.claims.length < 3) {
    fails.push('Fact ledger needs at least 3 sourced claims with URLs and checked dates');
  }
  for (const c of facts.claims || []) {
    if (!c.source || !c.source.startsWith('http') || !c.checked) {
      fails.push(`Fact claim "${c.id || 'unknown'}" missing valid source URL or checked date`);
    }
  }
}

if (fails.length) {
  console.error(`SEO GATE FAILED (${fails.length} issues in ${file}):`);
  fails.forEach(f => console.error('  FIX: ' + f));
  process.exit(1);
}
console.log(`SEO GATE PASS: ${file} (${wordCount} words, ${guide.faqs.length} FAQs, ${guide.internalLinks.length} internal links)`);
