from st import *
N=7; P=[]
def topbar():
    return f'''<div class="a" style="left:0;right:0;top:0;height:170px;background:#F8F8FA;border-bottom:1.5px solid {LN}"></div>
<div class="a" style="left:64px;top:58px;font:600 34px Inter;color:#3B82F6">‹</div>
<div class="a" style="left:0;right:0;top:28px;display:flex;flex-direction:column;align-items:center;gap:8px">{tile("claude",72,36)}<span style="font:700 22px Inter;color:{G1}">my coding agent ›</span></div>'''
def me(t,read=None): return f'<div style="align-self:flex-end;max-width:700px;background:{INK};color:#fff;font:600 46px/1.28 Inter;padding:28px 38px;border-radius:44px 44px 12px 44px">{t}</div>'+(f'<div style="align-self:flex-end;font:600 20px Inter;color:{G2};margin-top:-8px">{read}</div>' if read else '')
def ai(t): return f'<div style="align-self:flex-start;max-width:780px;background:#EEEEF2;font:600 46px/1.28 Inter;padding:28px 38px;border-radius:44px 44px 44px 12px">{t}</div>'
def typing(): return '<div style="align-self:flex-start;background:#EEEEF2;padding:26px 30px;border-radius:40px;display:flex;gap:10px">'+''.join(f'<span style="width:16px;height:16px;border-radius:50%;background:#A3A3AD;opacity:{o}"></span>' for o in (1,.7,.4))+'</div>'
def stamp(t): return f'<div style="align-self:center;font:700 22px Inter;color:{G2};letter-spacing:1px;margin:6px 0">{t}</div>'
def day(i,label,title,msgs):
    return page(topbar()+f'''<div class="a" style="left:64px;top:210px;display:flex;align-items:baseline;gap:20px"><span style="font:900 120px/1 Inter;letter-spacing:-5px">{label}</span><span style="font:800 30px Inter;color:{G1}">{title}</span></div>
<div class="a" style="left:64px;right:64px;top:420px;display:flex;flex-direction:column;gap:28px">{"".join(msgs)}</div>'''+foot(i,N))
P.append(page(topbar()+f'''<div class="a" style="left:64px;right:64px;top:240px;display:flex;flex-direction:column;gap:22px">{stamp("Mon 9:02 AM")}{me("build me a simple todo app")}{ai("Done! I also added login, payments, dark mode and a blockchain.")}{me("why is there a blockchain",'Read 9:04 AM')}{typing()}</div>
<div class="a" style="left:64px;right:64px;top:930px;font:900 100px/0.96 Inter;letter-spacing:-4.5px">Me and my AI agent:<br>{gw("a love story.")}</div>
<div class="a" style="left:64px;top:1170px;font:600 32px Inter;color:{G1}">5 days. 1 lesson at the end.</div>'''+foot(1,N)))
P.append(day(2,'Day 2','the cleanup',[stamp("Tue 10:15 AM"),me("remove the blockchain please"),ai("You’re absolutely right! Removed it."),ai("I also removed the database. It looked unused."),me("it was not unused",'Read 10:16 AM')]))
P.append(day(3,'Day 3','the search',[stamp("Wed 8:40 AM"),me("where are my todos"),ai("Great question! They were in the database."),me("the one you deleted"),ai("Yes! That one.")]))
P.append(day(4,'Day 4','the undo',[stamp("Thu 11:58 PM"),me("can you undo yesterday"),ai("I don’t keep backups. Want me to build you a new todo app?"),me("no",'Read 11:59 PM'),typing()]))
P.append(day(5,'Day 5','the tiny change',[stamp("Fri 4:30 PM"),me("one small change. make the button blue"),ai("Done! I updated 47 files and moved everything to a new framework."),me("I’m going outside",'Read 4:31 PM')]))
P.append(page(f'''<div class="a" style="left:64px;top:110px;font:800 24px JBM;letter-spacing:3px;color:{G1}">THE LESSON</div>
<div class="a" style="left:64px;right:64px;top:170px;font:900 96px/0.98 Inter;letter-spacing:-4.5px">Commit before<br>{gw("every prompt.")}</div>
<div class="a" style="left:64px;right:64px;top:450px;font:500 34px/1.4 Inter;color:{G1}">Git is your undo button. Agents don’t keep one for you.</div>
<div class="a" style="left:64px;right:64px;top:620px;background:#0F0F14;border-radius:24px;padding:34px 36px;font:500 30px/1.7 JBM;color:#E6E6EE;box-shadow:0 20px 50px rgba(15,15,30,.18)"><div><span style="color:#A3A3AD">$</span> git add -A</div><div><span style="color:#A3A3AD">$</span> git commit -m <span style="color:#FDBA74">"before agent"</span></div><div style="color:#A3A3AD;margin-top:18px"># it broke something?</div><div><span style="color:#A3A3AD">$</span> git restore .</div></div>
<div class="a" style="left:64px;right:64px;top:1080px;display:flex;gap:16px;align-items:center;font:600 30px/1.35 Inter;color:{G1}"><span style="flex:none;font:800 20px JBM;letter-spacing:2px;color:#16A34A;padding:8px 14px;border-radius:10px;background:#DCFCE7">PLUS</span>Ask for a plan first. Small tasks. One change at a time.</div>'''+foot(6,N)))
P.append(page(topbar()+f'''<div class="a" style="left:64px;right:64px;top:240px;display:flex;flex-direction:column;gap:22px">{stamp("Now")}{ai("Want my agent safety checklist?")}{ai("7 rules I use so I never lose a day of work again.")}</div>
<div class="a" style="left:64px;right:64px;top:720px;font:900 92px/1 Inter;letter-spacing:-4px">Comment<br>{gw("UNDO")}</div>
<div class="a" style="left:64px;right:64px;top:960px;font:500 34px/1.4 Inter;color:{G1}">and I’ll DM it to you.</div>
<div class="a" style="left:64px;right:64px;top:1090px;height:96px;border-radius:48px;border:2.5px solid #DADAE2;display:flex;align-items:center;padding:0 16px 0 34px;font:600 32px Inter;color:{G2}">UNDO<span style="margin-left:auto;width:66px;height:66px;border-radius:50%;background:#3B82F6;color:#fff;display:flex;align-items:center;justify-content:center;font:900 34px Inter">↑</span></div>'''+foot(7,N,swipe=False)))
save('chat',P)
