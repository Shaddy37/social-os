// Mission 180a (Wed Dec 2): swap the Dec 2 LinkedIn post text for Shadab's POV version (he approved it in Brain, 9:24 AM PKT).
const fs=require('fs');const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));
const ID='li-2026-12-02-lemo-opuscar',P='linkedin/posts/2026-12-02-lemo-opuscar/';
const NEW="99 video styles for Claude Code. Free on GitHub.\nI spent weeks getting one style right. This repo ships 99.\n⠀\nI already make my reels in code. An HTML engine, a Gemini voice, a quiet music bed, and Claude Code doing the edits.\nGetting one style to look right took me weeks of small fixes.\n⠀\nThen I opened Lemo-Opuscar. 23K+ stars.\n99 styles in 15 categories. Ink wash, pixel RPG, 80s anime, blueprint, even a spreadsheet film.\n⠀\nNo video model. No stock footage.\nClaude writes the script, draws every frame, adds the voice and music, and cuts the film. All in code.\n⠀\nHow it works:\n⠀\n1. Pick a style in the gallery. Each one has a real demo film.\n2. Add the plugin to Claude Code (2 install lines).\n3. Type one sentence: \"Make a 45 second film in the Watercolor style about my coffee farm.\"\n4. Wait 30 to 60 minutes while the agent works alone.\n⠀\nThe first one I'm making: a 45 second Whiteboard Explainer on how I test tools for GoPickStack. 224+ tools, one site, built solo with agents. That story has never had a video.\n⠀\nTwo things before your first film.\nType /effort high first. The styles come out weaker without it.\nAnd build your own style with your brand colours and logo. That's the part I care about most.\n⠀\nThe films you make are yours, client work included.\n⠀\nComment STYLES and I'll send you the repo and the gallery.";
const H1="1) 99 video styles for Claude Code. Free on GitHub.\nI spent weeks getting one style right. This repo ships 99.";
const p=b.pieces.find(q=>q.id===ID);if(!p){console.log('PIECE NOT FOUND');process.exit(1)}
const li=p.copy&&p.copy.linkedin;if(!li||!li.length){console.log('NO LINKEDIN COPY');process.exit(1)}
li[0].text=NEW;li[0].label='Post (Wed Dec 2, 12:00 to 1:00 PM PKT, upload the GIF) · Shadab POV';
const h=li.find(x=>/hook/i.test(x.label||''));if(h){h.text=h.text.replace(/1\) [^\n]*\n[^\n]*/,H1);h.label='5 hook options (pick #1, in the post)'}
fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');
fs.writeFileSync(P+'linkedin.txt','\ufeff'+NEW.replace(/\n/g,'\r\n')+'\r\n');
if(h)fs.writeFileSync(P+'hooks.txt','\ufeff'+h.text.replace(/\n/g,'\r\n')+'\r\n');
console.log('UPDATED',ID,'| li chars',NEW.length,'| hooks',h?'updated':'not found');
