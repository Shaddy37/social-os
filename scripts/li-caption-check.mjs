// LinkedIn caption gate (Dec 4 2026). Blocks the algorithm killers Shadab saved (linkedin/ALGORITHM-2026-12.md)
// and the Charlie hook rules (linkedin/SYSTEM-CHARLIE.md). Usage: node scripts/li-caption-check.mjs <linkedin.txt>
import fs from 'node:fs';
const f = process.argv[2]; if (!f) { console.log('usage: node scripts/li-caption-check.mjs <caption.txt>'); process.exit(2); }
const raw = fs.readFileSync(f, 'utf8').replace(/\u2800/g, '');
const lines = raw.split(/\r?\n/); const text = lines.filter(l => l.trim()).map(l => l.trim());
const red = [], amber = [];
const [l1 = '', l2 = ''] = text;
if (l1.length > 55) red.push(`hook line 1 is ${l1.length} chars (max 55)`);
if (l2.length > 55) red.push(`hook line 2 is ${l2.length} chars (max 55)`);
if (/^most people\b/i.test(l1)) amber.push('hook opens with "Most people": allowed (your 53k and 10.7k posts), keep the rest specific');
else if (/^(stop|here|how|the|this|99%)\b/i.test(l1)) red.push('hook opens with a dead opener (Stop/Here/How/The/This/99%)');
if (/\?/.test(l1)) red.push('hook line 1 is a question');
if (!/\d|\b(today|yesterday|this week|just)\b/i.test(l1) && !/[A-Z][a-z]+[A-Z]|\b[A-Z]{2,}\b|Claude|Codex|OpenCode|GoPickStack|AGENTS\.md/.test(l1)) amber.push('hook line 1 has no number, time marker or named thing');
if (!/:$/.test(l2)) amber.push('hook line 2 should end on a colon');
const tags = raw.match(/(^|\s)#[A-Za-z]\w*/g) || []; if (tags.length) red.push(`${tags.length} hashtag(s): hashtags score 0.36x, use 0`);
const links = raw.match(/https?:\/\/\S+|\bwww\.\S+|\b[\w-]+\.(com|io|ai|dev|app|online|org)\/\S*/gi) || []; // brand names like Cal.com are not links
if (links.length === 1) amber.push('exactly one link (0.49x): give the full link list inline, or none');
if (/[\u2014\u2013]/.test(raw)) red.push('em/en dash');
const slop = ['leverage','utilize','game-changer','game changer','delve',"let's dive in",'what do you think','unlock','revolutionize','in today\'s fast-paced'];
for (const w of slop) if (raw.toLowerCase().includes(w)) red.push(`slop word: ${w}`);
if (/it'?s not [^.]+, it'?s /i.test(raw)) red.push('"It\'s not X, it\'s Y" pattern');
if (/\b(webinar|register now|sign up now|launching today|we're live|book a call|dm me)\b/i.test(raw)) red.push('promo/launch/webinar ask (0.55x to 0.77x)');
if (/\blinkedin (algorithm|tips|hooks?|growth)\b/i.test(raw)) amber.push('post about LinkedIn itself (0.82x)');
const asks = (raw.match(/\b(repost|save this|follow me|follow for|share this)\b/gi) || []).length + (raw.match(/\b[Cc]omment ["'“]?[A-Z]{3,}\b/g) || []).length; if (asks > 1) red.push(`${asks} closing asks: use one`);
if (/comment ["'“]?[A-Z]{3,}/.test(raw)) amber.push('comment-WORD gate: max 1 post in 3');
const n = raw.trim().length; if (n < 900 || n > 2200) amber.push(`length ${n} chars (sweet spot 1,000 to 2,000)`);
const long = text.filter(l => l.length > 60 && !/^\d+\./.test(l)); if (long.length) amber.push(`${long.length} line(s) over 60 chars`);
console.log(`li-caption-check ${f}: ${n} chars | red ${red.length} | amber ${amber.length}`);
red.forEach(r => console.log('RED   ' + r)); amber.forEach(a => console.log('AMBER ' + a));
process.exit(red.length ? 1 : 0);
