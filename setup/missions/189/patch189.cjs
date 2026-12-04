// Mission 189: Shadab's Dec 4 calls. (1) "Most people" openers = WARNING, not a fail. (2) Links in the body are allowed
// (his Nov winners had the full list inline); exactly one link = warning. Folders before 2026-12-05 keep the old rules.
const fs=require('fs');let bad=0;const say=m=>console.log(m);
function rep(f,a,b,label){const s=fs.readFileSync(f,'utf8');if(s.includes(b)){say('SKIP (already) '+label);return;}if(!s.includes(a)){say('MISSING-ANCHOR '+label);bad=1;return;}fs.writeFileSync(f,s.replace(a,b));say('OK '+label);}
const G='scripts/li-gate.mjs';
rep(G,`if (fw === "charlie" && /^(most people|stop|here|how|the|this)\\b/i.test(l1)) bad("line 1 opens with a dead opener (0.77x in Charlie's data)", "open on your claim: a number, a named tool or a stake");`,
 `if (/^most people\\b/i.test(l1)) warn("line 1 opens with 'Most people' (0.77x in Charlie's data, but Shadab's 53,007 and 10,747 posts used it): keep it only if the rest is specific");
      else if (fw === "charlie" && /^(stop|here|how|the|this)\\b/i.test(l1)) bad("line 1 opens with a dead opener (0.77x in Charlie's data)", "open on your claim: a number, a named tool or a stake");`,'gate: Most people = warning');
rep(G,`const links = body.match(URL_RE) || []; if (links.length) bad("link in the body: " + links[0], "move every link to c1.txt"); else ok("no links in the body");`,
 `const links = body.match(URL_RE) || [];
  if (isFrame(dir)) { if (links.length === 1) warn("exactly one link in the body (0.49x in Charlie's data): give the full list inline, or move it to c1.txt"); else if (links.length) ok(links.length + " links in the body (full list inline: Shadab's Nov winners did 9,323 and 5,639)"); else ok("no links in the body"); }
  else if (links.length) bad("link in the body: " + links[0], "move every link to c1.txt"); else ok("no links in the body");`,'gate: body links allowed from Dec 5');
rep(G,`{ const urls = [...new Set(((c1 || "") + "\\n" + c2).match(URL_RE) || [])];`,`{ const urls = [...new Set(((c1 || "") + "\\n" + c2 + (isFrame(dir) ? "\\n" + li : "")).match(URL_RE) || [])];`,'gate: body links are checked alive too');
const C='scripts/li-caption-check.mjs';
rep(C,`if (/^(most people|stop|here|how|the|this|99%)\\b/i.test(l1)) red.push('hook opens with a dead opener (Most people/Stop/Here/How/The/This/99%)');`,
 `if (/^most people\\b/i.test(l1)) amber.push('hook opens with "Most people": allowed (your 53k and 10.7k posts), keep the rest specific');
else if (/^(stop|here|how|the|this|99%)\\b/i.test(l1)) red.push('hook opens with a dead opener (Stop/Here/How/The/This/99%)');`,'caption check: Most people = amber');
rep(C,`if (links.length === 1) red.push('exactly one link (0.49x): give the full link list or none');`,`if (links.length === 1) amber.push('exactly one link (0.49x): give the full link list inline, or none');`,'caption check: one link = amber');
const F='linkedin/FRAMEWORKS.md';const add=`

## Dec 4 decisions from Shadab's own analytics (beat Charlie's numbers where they disagree)
- **Links in the body are allowed.** Put the FULL list inline: his 12 Claude certificates (9,323) and 14 OpenAI courses (5,639) had every link inline, while "links in the first comment" posts did 405 and 158. Exactly one link = warning (0.49x). Comment-WORD gates stay banned on LinkedIn (127 and 62, his 2 worst).
- **"Most people" is a warning, not a fail.** His 53,007 and 10,747 posts opened with it. Stop / Here / How / The / This stay dead openers.
- **What wins for him (data/me/li-analytics-2026-12-04.md):** a giant brand people already use (Claude, Anthropic, OpenAI, ChatGPT) + free or money-saving + a complete ordered list to act on today. Broad AI learners beat niche dev repo lists (62 to 294).
- **Never self-repost** your own post (0 reposts counted in 28 days).
`;
{const s=fs.readFileSync(F,'utf8');if(s.includes('Dec 4 decisions from Shadab')) say('SKIP (already) FRAMEWORKS');else{fs.writeFileSync(F,s+add);say('OK FRAMEWORKS decisions');}}
say(bad?'PATCH FAILED':'PATCH OK');process.exit(bad);
