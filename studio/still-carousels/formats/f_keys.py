from st import *
N=6; P=[]
def kc(t,big=False,w=None,dark=False):
    h=150 if big else 92; fs=54 if big else 34
    bg='#0F0F14' if dark else '#fff'; fg='#fff' if dark else INK; sh='#000' if dark else '#CFCFD8'
    return f'<span style="display:inline-flex;align-items:center;justify-content:center;min-width:{w or (150 if big else 92)}px;height:{h}px;padding:0 {34 if big else 24}px;border-radius:{26 if big else 18}px;background:{bg};color:{fg};border:2.5px solid {"#0F0F14" if dark else "#D4D4DC"};box-shadow:0 {10 if big else 7}px 0 {sh};font:800 {fs}px JBM;flex:none">{t}</span>'
def row(keys,what,note=''):
    ks='<span style="font:800 30px Inter;color:#C0C0CA;margin:0 6px">+</span>'.join(keys) if isinstance(keys,list) else keys
    return f'<div style="display:flex;align-items:center;gap:32px;padding:30px 0;border-bottom:2px solid {LN}"><div style="width:380px;display:flex;align-items:center;gap:8px;flex:none">{ks}</div><div><div style="font:800 36px/1.15 Inter;letter-spacing:-.6px">{what}</div><div style="font:500 26px/1.35 Inter;color:{G1};margin-top:6px">{note}</div></div></div>'
def sheet(i,cat,title,rows):
    return page(f'''<div class="a" style="left:64px;top:70px;display:flex;align-items:center;gap:16px">{tile("claude",64)}<span style="font:800 24px JBM;letter-spacing:3px;color:{G1}">{cat}</span></div>
<div class="a" style="left:64px;right:64px;top:170px;font:900 84px/1 Inter;letter-spacing:-3.5px">{title}</div>
<div class="a" style="left:64px;right:64px;top:330px;border-top:3px solid {INK}">{"".join(rows)}</div>'''+foot(i,N))
P.append(page(f'''<div class="a" style="left:64px;right:64px;top:80px;font:900 104px/0.96 Inter;letter-spacing:-5px">Claude Code keys<br>I use {gw("every day.")}</div>
<div class="a" style="left:64px;top:380px;font:600 32px Inter;color:{G1}">Save it. Your future self will thank you.</div>
<div class="a" style="left:64px;top:560px;transform:rotate(-4deg)">{kc("Esc",True,220)}</div>
<div class="a" style="left:330px;top:520px;transform:rotate(3deg)">{kc("Shift",True,300)}</div>
<div class="a" style="left:670px;top:575px;transform:rotate(-2deg)">{kc("Tab",True,260,True)}</div>
<div class="a" style="left:120px;top:800px;transform:rotate(2deg)">{kc("/clear",True)}</div>
<div class="a" style="left:520px;top:820px;transform:rotate(-3deg)">{kc("@",True,170)}</div>
<div class="a" style="left:740px;top:790px;transform:rotate(4deg)">{kc("!",True,170)}</div>
<div class="a" style="left:64px;top:1080px;display:flex;align-items:center;gap:16px;font:700 30px Inter">{tile("claude",70)}14 shortcuts · 4 groups</div>'''+foot(1,N)))
P.append(sheet(2,'KEYS','Control the agent',[row([kc("Esc")],'Stop it mid-task','Your work stays. It just stops typing.'),row([kc("Esc"),kc("Esc")],'Jump back and edit','Pick an earlier message and try again.'),row([kc("Shift"),kc("Tab")],'Cycle the mode','Normal, auto-accept edits, plan mode.'),row([kc("Shift"),kc("Enter")],'New line','Run /terminal-setup once if it doesn’t work.')]))
P.append(sheet(3,'SYMBOLS','Talk to it faster',[row([kc("@")],'Mention a file','@src/app.tsx puts that file in context.'),row([kc("!")],'Run a shell command','!npm test runs it and shows Claude the output.'),row([kc("/")],'Open the command menu','Built-in and your own slash commands.')]).replace('</body>','<div class="a" style="left:64px;right:64px;top:930px;border-radius:28px;background:#F4F4F7;padding:34px 36px"><div style="font:800 22px JBM;letter-spacing:3px;color:#6B6B76">PRO TIP</div><div style="font:600 34px/1.4 Inter;margin-top:14px">Type @ then start typing a filename. It autocompletes, so you never paste paths again.</div></div></body>'))
P.append(sheet(4,'COMMANDS','Keep it sharp',[row(kc("/init",w=300),'Write CLAUDE.md','Reads the repo, writes project notes.'),row(kc("/clear",w=300),'Fresh chat','New task, clean context.'),row(kc("/compact",w=300),'Shrink the chat','Keeps a summary, frees up room.'),row(kc("/model",w=300),'Switch model','Fast model for small stuff, big one for hard bugs.')]))
P.append(sheet(5,'TERMINAL','Before you even start',[row(kc("claude -c",w=330),'Continue last chat','Picks up right where you left off.'),row(kc("claude -r",w=330),'Pick an old chat','A list of past sessions to resume.'),row(kc("claude -p",w=330),'One-shot answer','claude -p "explain this error" prints and exits.')]).replace('</body>','<div class="a" style="left:64px;right:64px;top:930px;border-radius:28px;background:#0F0F14;color:#fff;padding:34px 36px"><div style="font:800 22px JBM;letter-spacing:3px;color:#A3A3AD">PRO TIP</div><div style="font:500 30px/1.55 JBM;margin-top:14px">git diff | claude -p "write the commit message"</div></div></body>'))
P[-1]=P[-1]
P.append(page(f'''<div class="a" style="left:64px;right:64px;top:160px;font:900 100px/0.98 Inter;letter-spacing:-4.5px">Want this as<br>a {gw("desktop wallpaper?")}</div>
<div class="a" style="left:64px;right:64px;top:450px;font:500 34px/1.4 Inter;color:{G1}">All 14 keys on one clean image. Mac and Windows sizes.</div>
<div class="a" style="left:64px;top:640px;display:flex;gap:18px">{kc("K",True)}{kc("E",True)}{kc("Y",True)}{kc("S",True,None,True)}</div>
<div class="a" style="left:64px;right:64px;top:900px;font:900 74px/1 Inter;letter-spacing:-3px">Comment {gw("KEYS")}</div><div class="a" style="left:64px;top:1000px;font:600 30px Inter;color:{G2}">and I’ll DM it to you.</div>'''+foot(6,N,swipe=False)))
save('keys',P)
