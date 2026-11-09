// KINETIC TEMPLATE. scripts/new-reel.mjs copies this. Replace every TODO, keep the engine calls.
// Line 1-3: facts with sources and the date you read them. Voice: the fixed Puck note (PLAYBOOK 2).
const DUR=50.0, STAR_SRC='as/claude.svg';             // TODO: VO length + 0.6 s; the topic's own logo for the corners
const SCN=[0,6.0,12.0,18.0,24.0,30.0,36.0,42.0,47.0];  // TODO: scene start times (silences in the VO)
// Every picture is add(html, 'card'|'lab'|'prop'). Pictures live in y 260 to 1100. Captions own y 1150 to 1570.
// Component styles in reel.html: lg, tg, chip, bub, mid, dq (docs quote), disc2, hc, ring, dot, nd, cc + mr (Claude Code UI), kc (keycaps),
// pp (paper card), bars + brw, hero, fg (figure), pr (press line), hl (logo tile), ckr (checklist), qq (struck quote), endrow, src (source line).
// Gold to borrow scenes from: library/2026-11-10/harness_kinetic/reel.js
const HOOK=add(`<div class="card hl"><img src="as/claude.svg"><b>TODO real asset</b></div>`,'card');
const SRC1=add(`<div class="src">TODO source \u00b7 read Nov 9, 2026</div>`);
const END=add(`<div class="endrow"><div class="fc"><img src="${BRAND.face}"></div><div><b>${BRAND.name}</b><span>${BRAND.handle}</span></div></div>`,'lab');
const CAPS=[
// [start, end, [[size, text], ...]]  sizes s 54 / m 78 / b 100 / p black pill. *word = gradient (ONE phrase per group). word@12.3 = starts at 12.3 s
[0.2,2.8,[['s','TODO hook line'],['b','*TODO.@1.6']]],
[47.2,49.6,[['s','TODO a CTA written for THIS reel'],['m','never a follow line.@48.4']]]];
function scenes(t){
  setT(HOOK,popV(t,0.2,5.9,540,600));setT(SRC1,{x:540,y:900,o:eo3(prog(t,0.6,0.4))*(1-eo3(prog(t,5.9,0.25)))});
  setT(END,{x:540,y:860+(1-eo5(prog(t,47.2,0.45)))*30,o:eo3(prog(t,47.2,0.3))});
}
