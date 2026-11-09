# Mission 22 edits. Every edit checks its anchor and prints OK, SKIP or MISS.
import io, os
OK = MISS = 0
def rd(p): return io.open(p, encoding='utf-8').read()
def wr(p, s): io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
def rep(p, a, b, label):
    global OK, MISS
    if not os.path.exists(p): print('MISS (no file)', label); MISS += 1; return
    s = rd(p)
    if b in s: print('SKIP', label); OK += 1; return
    if a not in s: print('MISS', label); MISS += 1; return
    wr(p, s.replace(a, b, 1)); print('OK', label); OK += 1
def app(p, text, mark, label):
    global OK
    s = rd(p) if os.path.exists(p) else ''
    if mark in s: print('SKIP', label); OK += 1; return
    wr(p, s.rstrip('\n') + '\n\n' + text.strip('\n') + '\n'); print('OK', label); OK += 1
K = 'instagram/reels/kinetic/'
# 1. punch words (~word = serif italic) in the caption engine
rep(K + 'core_b.js', "let g=tk.startsWith('*');if(g)tk=tk.slice(1);", "let pw=tk.startsWith('~');if(pw)tk=tk.slice(1);let g=tk.startsWith('*');if(g)tk=tk.slice(1);", 'core_b punch 1')
rep(K + 'core_b.js', "sp.className='w'+(g?' g':'');", "sp.className='w'+(g?' g':'')+(pw?' pw':'');", 'core_b punch 2')
rep(K + 'core_b.js', "words.push({el:sp,txt:tk,at,g,pill:cls==='p'})", "words.push({el:sp,txt:tk,at,g:g||pw,pill:cls==='p'})", 'core_b punch 3')
# 2. the template carries the motion library
T = K + 'template/reel.html'
if os.path.exists(T):
    s = rd(T); css = rd(K + 'motion.css')
    if 'm-cur' not in s: s = s.replace('</style>', css + '</style>', 1); print('OK template css'); OK += 1
    else: print('SKIP template css'); OK += 1
    if 'motion.js' not in s: s = s.replace('<script src="reel.js"></script>', '<script src="motion.js"></script><script src="reel.js"></script>', 1); print('OK template script'); OK += 1
    else: print('SKIP template script'); OK += 1
    wr(T, s)
else: print('MISS template'); MISS += 1
# 3. new reels get motion.js and a hook.md
rep('scripts/new-reel.mjs', "for (const f of ['core_a.js', 'core_b.js'])", "for (const f of ['core_a.js', 'core_b.js', 'motion.js'])", 'new-reel motion.js')
rep('scripts/new-reel.mjs', "'pinterest.txt', 'facts.md']", "'pinterest.txt', 'facts.md', 'hook.md']", 'new-reel hook.md')
# 4. the hook comes first in the loop
rep('instagram/reels/START-HERE.md', '3. **Plan the beats.** Hook (the most surprising true thing) in the first 3 s,', '3. **Plan the beats.** Write the hook FIRST with `HOOKS.md` (frame 0 rules, 5 line variants, the voice, the hook check), then', 'START-HERE hook first')
app('instagram/reels/PLAYBOOK.md', '''## 18. Hooks and the motion library (Nov 9, 11:15)
- His words: "please focus on hooks this is very very imporattn the voice of hooks and atyles first few frames they should be veyr very best to keep users". Every reel follows `HOOKS.md`: frame 0 already moving with the best real asset, a 10-word hook line with the pause after it, line 2 opens a loop, and the 5-still hook check before render.
- "add all the more assets ... add even more": `kinetic/motion.js` + `motion.css` add 13 pieces (cursor, browser scroll-zoom, self-drawing chart with crash, code diff, chat stack, split-flap, drop + stack, race bars, swarm, marker sweep / strike, pings, meter, steps rail) and punch-word captions (`~word`). All shown in `library/2026-11-10/motion_demo/`.''', '## 18. Hooks and the motion library', 'PLAYBOOK 18')
app(K + 'COMPONENTS.md', '''## Motion library (`motion.js` + `motion.css`, Nov 9)
Loaded by the template. Build with `M.<piece>()` inside `add()`, drive it in `scenes(t)`. All 13 in one reel: `library/2026-11-10/motion_demo/`. Never give a piece the id st, grid, wm, L or cap.
| piece | build | drive | use it for |
|---|---|---|---|
| Cursor | `M.cursor()` (add it last) | `M.cursorTo(el,t,[[t,x,y,click?]],[show,hide])` | clicking the real button in a screenshot |
| Browser scroll-zoom | `M.browser(id,src,url,w,h)` | `M.scrollZoom(id,t,[[t,scrollY,zoom,fx,fy]])` | a README, docs or pricing page, zoom on the line that matters |
| Self-drawing chart + crash | `M.chart(id,pts,w,h,crashFrom)` | `M.drawChart(id,t,a,d,crashAt)` | price drops, benchmark falls, real data only |
| Code diff | `M.diff(id,file,[[+/-/' ',text]])` | `M.diffReveal(id,t,a,step)` | what an agent changed, config files |
| Chat / social stack | `M.chat(id,msgs)` | `M.chatReveal(id,t,times)` | asked vs did, reactions, report agents |
| Split-flap number | `M.flap(id,cells)` | `M.flapTo(id,'84,956',t,a,d)` | stars, prices, dates |
| Drop + stack | any card | `M.dropAt(el,t,a,x,y)` | cost piling up, limits, files |
| Race bars + crown | `M.race(id,title,rows)` | `M.raceRun(id,t,a,d,rows)` | model or tool comparisons with real numbers |
| Swarm | `M.swarm(id,n,w,h,seed)` | `M.swarmStep(id,t,a,d,link,pulse,gather)` | agents, crowds, networks; a great hook (alive on frame 0) |
| Marker sweep / strike | `M.mark(id,html,'under'|'strike')` | `M.sweep(id,t,a)` | the key phrase, killing a myth |
| Pings | `M.pings(id,[[x,y]])` | `M.pingRun(id,t,times)` | countries, users, servers |
| Meter | `M.meter(id,label)` | `M.meterTo(id,t,[[t,v]])` | tokens, credits, battery, limits |
| Steps rail | `M.steps(id,items)` | `M.stepsRun(id,t,times)` | how-tos, workflows |
| Punch word | in CAPS write `~word` | automatic | the one word per line that carries the feeling |''', '## Motion library', 'COMPONENTS motion')
app('instagram/reels/LEARNED.md', '''## Nov 9, 11:15: hooks first, and more motion pieces for every agent
- His words: "add all the more assets we add the better new agensts will egt and make better reels add even more then make a reels about mirofish repo ... please focus on hooks ... the voice of hooks and atyles first few frames they should be veyr very best to keep users".
- Built: `HOOKS.md` (frame 0, the line, the voice, styles, the check), the 13-piece motion library, punch-word captions, and the motion demo on MiroFish's real assets.
- Blocked: the workspace ran out of AI credits (no voice, video or music), so the MiroFish voiceover reel waits; its hook is written ("Test your launch on thousands of fake people first." / "A student built this in ten days. A billionaire backed it within a day.").
- Learned: the page already uses the id `st` for the stage, so a piece called `st` broke the frame. Ids st, grid, wm, L, cap are reserved.''', '## Nov 9, 11:15: hooks first', 'LEARNED')
print(f'EDITS ok={OK} miss={MISS}')
