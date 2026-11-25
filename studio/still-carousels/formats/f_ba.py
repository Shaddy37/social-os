from st import *
N=8; P=[]
TAGC={'context':'#6D28D9','task':'#0B0B0F','constraint':'#DB2777','format':'#EA580C','audience':'#0EA5E9','mode':'#16A34A','scope':'#0B0B0F','stack':'#6D28D9','proof':'#0EA5E9','tone':'#16A34A','input':'#0EA5E9'}
def seg(t,tag):
    c=TAGC[tag]
    return f'<span style="position:relative;display:inline;background:linear-gradient(transparent 62%,{c}22 62%);box-decoration-break:clone;-webkit-box-decoration-break:clone">{t}</span><span style="display:inline-block;transform:translateY(-14px);margin:0 10px 0 6px;font:800 17px JBM;letter-spacing:1px;color:#fff;background:{c};padding:4px 9px;border-radius:7px;text-transform:uppercase">{tag}</span> '
def lab(t,dark=False): return f'<div style="display:inline-flex;align-items:center;gap:12px;font:800 22px JBM;letter-spacing:3px;color:{"#fff" if dark else G1};padding:10px 18px;border-radius:999px;background:{INK if dark else "#E9E9EE"}">{t}</div>'
def pair(i,n,title,bad,badres,good,why):
    top=f'''<div class="a" style="left:0;right:0;top:0;height:520px;background:#F4F4F7"></div>
<div class="a" style="left:64px;top:60px;right:64px;display:flex;justify-content:space-between;align-items:center">{lab("BEFORE")}<span style="font:800 26px Inter;color:{G2}">{title}</span></div>
<div class="a" style="left:64px;top:150px;right:64px;display:flex;gap:20px;align-items:flex-start"><div style="flex:1;background:#fff;border-radius:26px;padding:30px 34px;font:600 44px/1.2 Inter;color:#55555F;box-shadow:inset 0 0 0 2px #E2E2E8">“{bad}”</div></div>
<div class="a" style="left:64px;top:330px;right:64px;display:flex;gap:16px;align-items:center;font:600 28px/1.35 Inter;color:#8A8A94"><span style="flex:none;font:800 20px JBM;letter-spacing:2px;color:#DC2626;padding:8px 14px;border-radius:10px;background:#FEE2E2">YOU GET</span>{badres}</div>
<div class="a" style="left:64px;top:470px"><span style="display:inline-flex;width:100px;height:100px;border-radius:50%;background:#fff;box-shadow:0 10px 30px rgba(15,15,30,.15);align-items:center;justify-content:center;font:900 46px Inter">↓</span></div>'''
    body=''.join(seg(t,g) for t,g in good)
    bot=f'''<div class="a" style="left:200px;top:500px">{lab("AFTER",True)}</div>
<div class="a" style="left:64px;right:64px;top:620px;font:700 50px/1.6 Inter;letter-spacing:-1px">{body}</div>
<div class="a" style="left:64px;right:64px;top:1150px;display:flex;gap:16px;align-items:center;font:600 28px/1.35 Inter;color:{G1}"><span style="flex:none;font:800 20px JBM;letter-spacing:2px;color:#16A34A;padding:8px 14px;border-radius:10px;background:#DCFCE7">WHY</span>{why}</div>'''
    return page(top+bot+foot(i,n))
cover=f'''<div class="a" style="left:0;top:0;width:540px;height:1350px;background:#F4F4F7"></div>
<div class="a" style="left:537px;top:0;width:6px;height:770px;background:{INK}"></div>
<div class="a" style="left:500px;top:640px;width:80px;height:80px;border-radius:50%;background:#fff;border:6px solid {INK};display:flex;align-items:center;justify-content:center;font:900 30px Inter;z-index:3">‹›</div>
<div class="a" style="left:64px;top:70px">{lab("BEFORE")}</div><div class="a" style="left:604px;top:70px">{lab("AFTER",True)}</div>
<div class="a" style="left:64px;top:300px;width:420px;font:600 54px/1.15 Inter;color:#8A8A94">“fix this bug”</div>
<div class="a" style="left:604px;top:300px;width:420px;font:700 32px/1.5 Inter">{seg("This form submits twice on Enter.","context")}{seg("Find the cause first.","task")}{seg("Show only changed lines.","format")}</div>
<div class="a" style="left:64px;right:64px;top:820px;font:900 118px/0.95 Inter;letter-spacing:-5.5px">Same AI.<br>{gw("Better prompt.")}</div>
<div class="a" style="left:64px;top:1100px;font:600 34px Inter;color:{G1}">5 lazy prompts, fixed. Steal the formula on slide 7.</div>'''
P.append(page(cover+foot(1,N)))
P.append(pair(2,N,'Coding','fix this bug','A random guess and 200 lines of rewritten code.',[('This React form submits twice when I press Enter.','context'),('Here is the component and the console log.','input'),('Find the cause before you change anything.','task'),('Show only the lines you changed.','format')],'It has the evidence, a clear order of work, and a size limit.'))
P.append(pair(3,N,'Writing','write a landing page','“Unlock your potential with our innovative solution.”',[('Hero copy for a free invoice tool for freelancers.','context'),('Reader: designers who hate admin work.','audience'),('One headline under 8 words, one subline, one button.','format'),('No buzzwords.','constraint')],'A real reader and a hard word limit kill the generic stuff.'))
P.append(pair(4,N,'Reading','summarize this pdf','A vague paragraph that skips the parts you needed.',[('A 40-page contract, explained for a non-lawyer.','context'),('List every date, fee and cancel rule.','task'),('Quote the clause number for each.','proof'),('Table, max 15 rows.','format')],'Asking for clause numbers makes it easy to check every line.'))
P.append(pair(5,N,'Editing','make it better','Longer. Somehow worse. Now with three exclamation marks.',[('Cut this email to 80 words.','task'),('Keep the deadline and the price.','constraint'),('Friendly, not formal.','tone'),('Give me 2 versions.','format')],'“Better” means nothing. A word count and two must-keeps mean a lot.'))
P.append(pair(6,N,'Building','build me an app','A huge app you did not ask for, with login and a blockchain.',[('Plan first. No code yet.','mode'),('A habit tracker: add a habit, tick today, see a 30-day streak.','scope'),('Next.js and Supabase.','stack'),('List the files and steps, then wait for my OK.','format')],'Small scope plus a plan step keeps the agent from wandering off.'))
blk=lambda t,c,s: f'<div style="flex:1;border-radius:26px;padding:30px 26px;background:{c};color:#fff;min-height:330px;display:flex;flex-direction:column;justify-content:space-between"><div style="font:800 22px JBM;letter-spacing:2px;opacity:.75">{s}</div><div style="font:900 46px/1.02 Inter;letter-spacing:-1.5px">{t}</div></div>'
P.append(page(f'''<div class="a" style="left:64px;top:90px;font:800 24px JBM;letter-spacing:3px;color:{G1}">THE FORMULA</div>
<div class="a" style="left:64px;right:64px;top:150px;font:900 92px/1 Inter;letter-spacing:-4px">Every good prompt<br>has 4 parts.</div>
<div class="a" style="left:64px;right:64px;top:480px;display:flex;gap:18px">{blk("Context","#6D28D9","01 WHAT IS GOING ON")}{blk("Task","#0B0B0F","02 WHAT TO DO")}</div>
<div class="a" style="left:64px;right:64px;top:830px;display:flex;gap:18px">{blk("Limit","#DB2777","03 WHAT NOT TO DO")}{blk("Format","#EA580C","04 HOW IT LOOKS")}</div>
<div class="a" style="left:64px;right:64px;top:1190px;font:600 30px Inter;color:{G1}">Works in ChatGPT, Claude, Gemini and any coding agent.</div>'''+foot(7,N)))
P.append(page(f'''<div class="a" style="left:0;right:0;top:0;height:1350px;background:#F4F4F7"></div>
<div class="a" style="left:64px;right:64px;top:170px;font:900 104px/0.98 Inter;letter-spacing:-5px">Want 30 more<br>{gw("before / afters?")}</div>
<div class="a" style="left:64px;right:64px;top:450px;font:500 36px/1.4 Inter;color:{G1}">Coding, writing, research and design prompts. One doc, free.</div>
<div class="a" style="left:64px;right:64px;top:700px;background:#fff;border-radius:34px;padding:46px;box-shadow:0 24px 60px rgba(15,15,30,.12)"><div style="font:700 30px Inter;color:{G1}">Comment this word</div><div style="font:900 150px/1 Inter;letter-spacing:-6px;margin-top:16px">PROMPT</div><div style="font:600 28px Inter;color:{G2};margin-top:22px">and I’ll send it in your DMs.</div></div>'''+foot(8,N,swipe=False)))
save('ba',P)
