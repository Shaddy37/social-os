// Slop scan: one rule set for the dashboard Scroll page and for agents (node scripts/slop-scan.mjs <file>).
// It flags AI tells and LinkedIn mistakes found in the 2026 studies. It is a checklist, not an AI detector.
(function () {
  var TOOLS = /\b(claude( code)?|codex|opencode|cursor|github|vercel|supabase|cloudflare|gemini|gpt[- ]?\d*|openai|anthropic|mcp|hermes|copilot|playwright|ffmpeg|remotion|tanstack|react|tailwind|python|node(\.js)?|piper|linkedin|substack|figma|notion|clickup)\b/i;
  var WORDS = [
    ['delve', 'look at, test'], ['leverage', 'use'], ['utilize', 'use'], ['unlock', 'show, make possible'], ['harness', 'use'],
    ['facilitate', 'help'], ['streamline', 'cut steps from'], ['robust', 'give the test result'], ['seamless', 'say what worked'],
    ['seamlessly', 'say what worked'], ['holistic', 'name what is included'], ['transformative', 'say what changed'],
    ['game-changer', 'give the result'], ['game changer', 'give the result'], ['game-changing', 'give the result'],
    ['ecosystem', 'name the tools'], ['landscape', 'name the market or problem'], ['journey', 'say the steps'],
    ['tapestry', 'delete it'], ['paradigm shift', 'say the change'], ['navigate', 'handle, work through'], ['elevate', 'improve'],
    ['foster', 'build'], ['crucial', 'say why it matters'], ['crucially', 'delete it'], ['pivotal', 'delete it'],
    ['fundamentally', 'delete it'], ['ultimately', 'delete it'], ['notably', 'delete it'], ['deep dive', 'test, explain'],
    ['move the needle', 'give the metric'], ['supercharge', 'give the number'], ['revolutionize', 'say what changed'],
    ['revolutionary', 'say what changed'], ['empower', 'let, help'], ['cutting-edge', 'name the thing'],
    ["in today's fast-paced", 'start with the event'], ['ever-evolving', 'name the change'], ['at the end of the day', 'delete it'],
    ['when it comes to', 'start with the noun'], ['in the age of ai', 'name the tool'], ['hope this helps', 'delete it'],
    ["let's dive in", 'delete it'], ['dive into', 'look at'], ['without further ado', 'delete it'], ['testament to', 'say the proof'],
    ['plays a vital role', 'say what it does']
  ];
  var STRUCT = [
    [/\b(it'?s|this is|that'?s|ai is|it was)\s+not\s+(just\s+)?[^.\n?!]{1,70}[.,;:]\s*(it'?s|this is|that'?s|it was)\b/i, '"It\'s not X, it\'s Y" contrast', 'State the real claim directly'],
    [/\bnot just\b[^.\n]{1,60}\bbut\b/i, '"Not just X, but Y"', 'Say the one thing that matters'],
    [/\bhere'?s (why|how|the thing|what)\b/i, '"Here\'s why / Here\'s the thing" setup', 'Give the reason itself'],
    [/\bthe real (question|story|problem|lesson) is\b/i, '"The real question is"', 'Ask it or say it'],
    [/\bwhat most people (miss|don'?t|get wrong)/i, '"What most people miss"', 'Name what you saw'],
    [/\b(nobody|no one) (is )?talk(s|ing) about\b/i, '"Nobody talks about"', 'Say the fact'],
    [/(^|\n)\s*the (secret|result|catch|twist|answer|truth)\?/i, 'Colon-reveal question ("The secret?")', 'Write a full sentence'],
    [/\blet that sink in\b/i, '"Let that sink in"', 'Delete it'],
    [/\bthis is where it gets interesting\b/i, '"This is where it gets interesting"', 'Delete it, show the thing'],
    [/\bdoing the heavy lifting\b/i, '"Doing the heavy lifting"', 'Say what it did'],
    [/\bwhat do you think\b/i, '"What do you think?"', 'One specific question, or none'],
    [/(^|\n)\s*(agree|thoughts|right)\s*\?\s*($|\n)/i, '"Agree? / Thoughts?" bait', 'Delete it'],
    [/\bunpopular opinion\b/i, '"Unpopular opinion"', 'Just make the claim'],
    [/\bbreaking\b\s*:/i, '"BREAKING:"', 'Only for real breaking news'],
    [/\b(in|for) 20\d\d and beyond\b/i, '"in 2026 and beyond"', 'Delete it'],
    [/\b(buckle up|strap in|read that again)\b/i, 'Hype filler', 'Delete it']
  ];
  // Nov 23 rules audit (250 posts): "Most people ..." and "Stop ..." opened 9 of the 63 winners (up to 21x), so they are no longer burned.
  var OPENER = /^\s*(9\d% of|here'?s\b|breaking|unpopular opinion|you need to|have you ever|what if|are you|do you|in today|i'?m (so )?excited|i wanted to share|let'?s talk|imagine\b|ever wondered)/i;
  var ASKS = [/\bsave this\b/i, /\brepost\b/i, /\bfollow (me|for)\b/i, /\bshare (this|it) with\b/i, /\b[Cc]omment\s+["']?[A-Z]{3,}\b/, /(^|\n)[^\w\n]{0,4}\s*follow\b/i];

  function lines(t) { return t.replace(/\r/g, '').split('\n'); }
  function words(s) { return (s.match(/[A-Za-z0-9'’$%.-]+/g) || []).length; }
  function count(t, re) { var g = new RegExp(re.source, re.flags.indexOf('g') < 0 ? re.flags + 'g' : re.flags); return (t.match(g) || []).length; }

  function scan(text) {
    text = String(text || '').replace(/\u2800/g, '').replace(/\r/g, '');
    var out = [], L = lines(text), NE = L.map(function (l) { return l.trim(); }).filter(Boolean);
    var add = function (level, label, fix, hits) { out.push({ level: level, label: label, fix: fix || '', hits: hits || '' }); };
    var chars = text.trim().length, l1 = NE[0] || '', l2 = NE[1] || '', lower = text.toLowerCase();
    var stats = { chars: chars, line1Chars: l1.length, line1Words: words(l1), fold: (l1 + ' ' + l2).trim().length, lines: NE.length };
    if (!chars) return { score: 0, items: [], stats: stats };

    // hook
    if (OPENER.test(l1)) add('red', 'Burned opener in line 1', 'Lead with what you did, saw or broke', l1.slice(0, 60));
    if (/\?\s*$/.test(l1)) add('red', 'Line 1 is a question', 'Claim first, question later (questions open 6 to 17% worse)', l1.slice(0, 60));
    if (/^\s*(you|your)\b/i.test(l1)) add('amber', 'Line 1 talks at the reader', 'First person reads 19% better: "I...", "My..."', l1.slice(0, 60));
    if (l1.length > 140) add('red', 'Line 1 over 140 characters', 'Cut it to one idea, 6 to 16 words', l1.length + ' chars');
    else if (l1.length > 100) add('amber', 'Line 1 is long', 'Your winners run 56 to 98 characters', l1.length + ' chars');
    else add('ok', 'Line 1 length', '', l1.length + ' chars, ' + words(l1) + ' words');
    if (stats.fold > 150) add('amber', 'Lines 1 + 2 run past the mobile fold', 'Keep both under ~140 characters', stats.fold + ' chars');
    if (/[A-Z]{4,}/.test(l1.replace(/\b(AI|API|MCP|CLI|GPT|SQL|SEO|UI|UX|PR|CSS|HTML|JSON|YAML|SDK|LLM|LLMS|AWS|GCP|IDE|URL|PDF|GIF|MP4|CEO|CTO)\b/g, ''))) add('amber', 'ALL CAPS word in line 1', 'All caps in line 1 indexed 0.84', '');

    // body length
    if (chars > 3000) add('red', 'Over the 3,000 LinkedIn limit', 'Cut', chars + ' chars');
    else if (chars > 2400) add('amber', 'Very long', 'Fine for a real story, cut anything that repeats', chars + ' chars');
    else if (chars >= 1300) add('ok', 'Length', '', chars + ' chars');
    else if (chars >= 700) add('amber', 'Short for a build story', '1,300 to 2,000 earns more dwell when the material is there', chars + ' chars');
    else add('amber', 'Very short', 'Under ~300 is weak unless the visual carries it', chars + ' chars');

    // dashes, links, hashtags
    var dash = count(text, /[\u2014\u2013]/);
    if (dash) add('red', 'Em or en dash', 'Use a comma, colon or full stop', dash + ' found');
    var links = count(text, /(https?:\/\/|www\.|lnkd\.in\/)/i);
    // Dec 4 (Shadab, from his own analytics): the full link list inline is allowed (9,323 and 5,639 impressions). Exactly one link = warning (0.49x).
    if (links === 1) add('amber', 'Exactly one link in the body', 'Give the full list inline, or move it to C1', '1 link');
    else if (links > 1) add('ok', 'Links inline', '', links + ' links');
    var tags = count(text, /(^|\s)#[A-Za-z][\w]*/);
    if (tags > 3) add('red', 'Too many hashtags', '0 to 3, specific (#ClaudeCode)', tags + ' hashtags');

    // banned words and structures
    var wh = [];
    WORDS.forEach(function (w) { var re = new RegExp('(^|[^a-z])' + w[0].replace(/[-/\\^$*+?.()|[\]{}]/g, '\\$&') + '([^a-z]|$)', 'i'); if (re.test(lower)) wh.push(w[0] + ' > ' + w[1]); });
    if (wh.length) add(wh.length > 2 ? 'red' : 'amber', 'AI words', 'Swap for the plain word or a fact', wh.join(' · '));
    STRUCT.forEach(function (s) { var m = text.match(s[0]); if (m) add('red', s[1], s[2], m[0].trim().slice(0, 70)); });

    // formatting tells
    var arrows = NE.filter(function (l) { return /^(\u21b3|\u2192|->|\u27a1|\u25b8|\u25b6|\u2023)/.test(l); }).length;
    if (arrows > 8) add('red', 'Arrow bullets everywhere', 'Arrow bullets went 0.6% to 12.3% of posts: one short list max', arrows + ' arrow lines');
    else if (arrows > 5) add('amber', 'Many arrow bullets', 'Keep one short list, the rest as sentences', arrows + ' arrow lines');
    var heads = count(text, /\u2726/);
    if (heads > 2) add('amber', 'Section headers (\u2726) stack', 'Max one list block per post', heads + ' headers');
    var emo = NE.filter(function (l) { return /^(\p{Extended_Pictographic}|\u2705|\u274c|\u2714)/u.test(l); }).length;
    if (emo >= 3) add('amber', 'Emoji bullets', 'Use plain lines or one numbered list', emo + ' lines');
    var shortL = NE.filter(function (l) { return l.length <= 45; }).length;
    if (NE.length >= 10 && shortL / NE.length > 0.7) add('amber', 'Staccato rhythm', 'Join lines that are one thought; mix short and long', Math.round(100 * shortL / NE.length) + '% of lines under 45 chars');
    var sents = text.replace(/\n+/g, ' . ').split(/[.!?]+\s/).map(words).filter(function (n) { return n > 0; });
    if (sents.length >= 6) {
      var mean = sents.reduce(function (a, b) { return a + b; }, 0) / sents.length;
      var sd = Math.sqrt(sents.reduce(function (a, b) { return a + (b - mean) * (b - mean); }, 0) / sents.length);
      stats.sentenceSd = Math.round(sd * 10) / 10;
      if (sd < 3) add('amber', 'Flat sentence rhythm', 'Vary length because the thought needs it', 'spread ' + stats.sentenceSd + ' words');
    }
    var tri = count(text, /\b[\w'-]+,\s+[\w'-]+,?\s+and\s+[\w'-]+\b/i);
    if (tri >= 3) add('amber', 'Rule-of-three lists', 'Use the number the idea needs', tri + ' triplets');
    var qs = count(text, /\?/);
    if (qs > 3) add('amber', 'Lots of questions', 'Rhetorical questions read as AI', qs + ' question marks');

    // proof and voice
    if (!/\d/.test(text)) add('red', 'No real number', 'Add a time, count, cost or result you actually saw', '');
    else add('ok', 'Has a number', '', '');
    if (!TOOLS.test(text)) add('amber', 'No named tool', 'Name the tool in the first 3 lines', '');
    var I = count(text, /\b(i|i'm|i've|i'd|my|me)\b/i), you = count(text, /\b(you|your|you're)\b/i);
    if (!I) add('amber', 'No first person', 'Say what you did if you can (44% of your winners use I/my early)', '');
    else if (you > 2 * I + 2) add('amber', 'Lecturing tone', 'More "I did" than "you should"', I + ' I/my vs ' + you + ' you/your');
    var we = count(text, /\bwe\b/i);
    if (we > 2) add('amber', '"We" on a personal post', 'Say "I"', we + ' times');
    var asks = ASKS.filter(function (r) { return r.test(text); }).length;
    if (asks > 1) add('red', 'More than one ask', 'One ask per post: save OR repost OR one real question', asks + ' asks');

    var red = out.filter(function (x) { return x.level === 'red'; }).length, amber = out.filter(function (x) { return x.level === 'amber'; }).length;
    return { score: Math.max(0, 100 - red * 15 - amber * 5), red: red, amber: amber, items: out, stats: stats };
  }
  if (typeof module !== 'undefined' && module && module.exports) module.exports = scan;
  if (typeof window !== 'undefined') window.slopScan = scan;
})();
