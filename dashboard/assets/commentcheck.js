// commentcheck.js: the human-voice gate for LinkedIn comments. Shared by the server (comment-engine.mjs) and the page.
// check(text, {post, length, emoji, facts}) -> {score, flags:[{level:'red'|'amber', why}]}. Red = never post as is.
export const KILL = [
  // applause openers and filler
  'great post','great share','great insights','great insight','great read','great points','great breakdown','great question','great stuff','great work',
  'love this','loved this','love it','so true','spot on','well said','nailed it','couldn\'t agree more','could not agree more','totally agree','100% agree','absolutely agree',
  'thanks for sharing','thank you for sharing','thanks for posting','appreciate you sharing','appreciate this','this is gold','pure gold','gold mine',
  'this resonates','resonates with me','resonated','this hits','hits different','hits home','powerful message','powerful post','powerful insight',
  'must-read','must read','a must for','game-changer','game changer','gamechanger','next level','next-level','mind-blowing','mind blowing','incredible insights',
  'insightful','so insightful','very insightful','valuable insights','valuable post','valuable share','food for thought','thought-provoking','thought provoking',
  'keep up the great work','keep it up','keep them coming','keep sharing','looking forward to more','can\'t wait to see more',
  // AI tells
  'delve','leverage','utilize','utilise','robust','seamless','seamlessly','elevate','unlock','unleash','empower','harness the power','in today\'s fast-paced','ever-evolving',
  'landscape','realm','tapestry','testament to','navigate the','navigating the','paradigm','synergy','holistic','furthermore','moreover','additionally,',
  'it\'s not just','not just about','it\'s not about','here\'s the thing','the real question is','what most people miss','let that sink in','read that again',
  'this is a great reminder','great reminder','such an important','such a crucial','crucial reminder','important reminder','key takeaway','key takeaways',
  'as an ai','as a developer,','as someone who','in my humble opinion','i couldn\'t help but','i must say','i have to say',
  'what are your thoughts','what do you think','thoughts?','agree?','who else','drop a comment','follow me','check out my','link in my profile','dm me','in my newsletter',
  // from RESEARCH.md kill list + Mollick's Nov 14 2026 AI-reply ranking
  'masterclass','the part that stood out','stood out to me most','is the part i would keep','the part i\'d keep','the part everyone misses','sticks with me','the real takeaway','and that\'s the key',
  'the more i think about this','couldn\'t be more timely','not enough people are talking about','eye-opening','eye opening','transformative','revolutionary','invaluable','at the end of the day',
  'embrace the journey','meaningful connections','foster','impactful','unlock new','let\'s connect','curious to hear your','would love to hear','love to hear your','tag someone','save this post','comment below',
  'well articulated','beautifully said','beautifully put','perfectly said','perfectly put','this is spot','such a great',
  'absolutely!','exactly!','this!','so much this','👏','🙌','🔥🔥','💯'
];
const OPEN_BAD = /^(great|love|loved|amazing|awesome|fantastic|wonderful|brilliant|incredible|so true|spot on|well said|absolutely|exactly|this is (so|such|a great|very)|thanks|thank you|congrats on this)\b/i;
const EMOJI = /[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}]/u;
export const LENGTHS = { 'one-liner': [3, 16], short: [12, 38], medium: [30, 75], long: [65, 130], deep: [95, 190] };
const words = s => (s.match(/[A-Za-z0-9$%][A-Za-z0-9$%'.,-]*/g) || []).length;
const norm = s => s.toLowerCase().replace(/[’]/g, "'");
export function check(text, o = {}) {
  const t = String(text || '').trim(), n = norm(t), flags = [];
  const red = why => flags.push({ level: 'red', why }), amber = why => flags.push({ level: 'amber', why });
  if (!t) return { score: 0, words: 0, flags: [{ level: 'red', why: 'empty' }] };
  if (/[\u2014\u2013]/.test(t)) red('em/en dash (reads as AI)');
  for (const k of KILL) if (n.includes(k)) { red('"' + k + '" is on the kill list'); if (flags.length > 6) break; }
  if (OPEN_BAD.test(t)) red('applause opener: start with the specific thing instead');
  if (/#\w/.test(t)) red('hashtag in a comment');
  if (/https?:\/\/|www\.|\.com\b|lnkd\.in/i.test(t)) red('link in a comment (looks like spam, LinkedIn may hide it)');
  if (!o.emoji && EMOJI.test(t)) amber('emoji (off unless you turned emoji on)');
  if ((t.match(/!/g) || []).length > 1) amber('more than one "!"');
  if (/^@?\s*[A-Z][a-z]+,/.test(t) && o.author && t.startsWith(o.author.split(' ')[0])) amber('starts with their name: fine once, a tell if every comment does it');
  if (/\b(we|our)\b/i.test(t) && !/\b(we all|all of us)\b/i.test(t)) amber('"we/our": you are one person, say I/my');
  if (/(\b\w+\b),\s(\b\w+\b),?\s(and|&)\s(\b\w+\b)/i.test(t) && /(ing|ive|ful|ous|able|ible|less)\b.*(ing|ive|ful|ous|able|ible|less)\b.*(ing|ive|ful|ous|able|ible|less)\b/i.test(t)) amber('a rule-of-three list (AI rhythm)');
  if (/:\s*$/.test(t) || /^\s*[-•*]\s/m.test(t)) amber('lists or colons at the end: comments are talk, not slides');
  const w = words(t), L = LENGTHS[o.length];
  if (L && (w < L[0] - 2 || w > L[1] + 6)) amber(`${w} words: off the ${o.length} size (${L[0]} to ${L[1]})`);
  if (w > (o.length === 'deep' ? 200 : 140)) red('too long: nobody reads a comment essay');
  if (o.post) { // restating the post
    const pw = new Set(norm(o.post).match(/[a-z]{5,}/g) || []), cw = n.match(/[a-z]{5,}/g) || [];
    const ov = cw.length ? cw.filter(x => pw.has(x)).length / cw.length : 0;
    if (cw.length > 8 && ov > 0.55) amber('mostly repeats the post: add something new');
    if (cw.length && ov === 0 && w > 12) amber('nothing from the post: name one specific detail so they know you read it');
  }
  const numRe = /\d[\d,.]*/g, known = new Set(((o.post || '') + ' ' + (o.facts || '')).match(numRe) || []).add('1').add('2').add('3');
  for (const raw0 of (t.match(numRe) || [])) { const raw = raw0.replace(/[.,]$/, ''); if (!known.has(raw) && !known.has(raw0)) amber(`"${raw}" is not in the post or your profile: only keep it if it is true`); }
  const reds = flags.filter(f => f.level === 'red').length, ambers = flags.length - reds;
  return { score: Math.max(0, 100 - reds * 35 - ambers * 8), words: w, flags };
}
