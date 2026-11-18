import base64,html,re,os,zipfile,hashlib
TITLE="630 free Grok Bots: the 20 GitHub repos worth opening first"
SUB="Every repo sorted by job, the 3 that ask before they act, and the 2 I'd install on day one."
G="https://github.com/"
R=[ # (num, name, owner, path, line, note)
('Teams and templates (start here)',[
 ('01','awesome-grok-bot','Anil-matcha','Anil-matcha/awesome-grok-bot','182 ready bots · sales, marketing, ops and personal life','The biggest general list. Good for seeing what a bot role even looks like.'),
 ('02','awesome-grok-bot','majiayu000','majiayu000/awesome-grok-bot','268 live shared bots · add any of them in one click','Browse this one to see what other people actually run.'),
 ('03','awesome-grokbot','mergisi','mergisi/awesome-grokbot','56 copy-paste bot profiles · 3 starter teams','Small enough to read in one sitting.'),
 ('04','grok-bot-templates','cobusgreyling','cobusgreyling/grok-bot-templates','49 bots · 10 teams · 47 skills · each stable one scored 100/100 on its Bot Ready check','If you only open one repo, open this one.'),
 ('05','agent-org-chart','serenakeyitan','serenakeyitan/agent-org-chart','11 org charts · 58 roles · founders, sales, support, even a game studio','Useful before you build a team: it shows how the roles split.')]),
('Crews that do one job together',[
 ('06','grokbot-outreach-agent-team','novusordos666','novusordos666/grokbot-outreach-agent-team','5 bots · find leads, qualify them, write the message, book the call',''),
 ('07','hypergrok-trading-desk','galleonlabs','galleonlabs/hypergrok-trading-desk','7 bots · a trading desk · you approve every trade by ticket','Asks first.'),
 ('08','grok-bot-second-brain','mKay00','mKay00/grok-bot-second-brain','5 bots · capture, sort and remember everything in one vault','')]),
('Life admin',[
 ('09','unlist','shawnyeager','shawnyeager/unlist','Pulls you off Spokeo, Whitepages and 6 more people-search sites',''),
 ('10','PhoneZero','function1st','function1st/PhoneZero','Books a restaurant table by phone when there\'s no online booking',''),
 ('11','grok-bot-shopping','steve228uk','steve228uk/grok-bot-shopping','Tests discount codes on a Shopify cart before you pay',''),
 ('12','grokbot-imessage-skill','jeffhuber','jeffhuber/grokbot-imessage-skill','Triages your iMessages and drafts replies · nothing sends without your click','Asks first.')]),
('Inbox and growth',[
 ('13','grok-bot-super','AgentMindCloud','AgentMindCloud/grok-bot-super','8 skills · email triage, follow-ups, standups, weekly reviews, X threads',''),
 ('14','grokbot-x','YannisKiefer','YannisKiefer/grokbot-x','Finds posts with 20x more views than followers · drafts yours · learns every night',''),
 ('15','permission-slip for Gmail','supersuit-tech','supersuit-tech/permission-slip-grokbot-skill-gmail','Reads your mail freely · every send waits for your ok','Asks first.'),
 ('16','grok-bot-skills','ofershap','ofershap/grok-bot-skills','18 skills · short answers, claim checks, root-cause debugging','')]),
('Control room',[
 ('17','foreman','Archive228','Archive228/foreman','A board for your bot crew · flags stalled work · checks every "done"',''),
 ('18','grok-bot-gateway','dimpurr','dimpurr/grok-bot-gateway','Claude Code and Codex send tasks to your Grok Bots through one webhook','Handy if you already code with agents.'),
 ('19','grokbot-queue','ShuhangGe','ShuhangGe/grokbot-queue','Run tasks on 4 to 8 bots at once from your terminal',''),
 ('20','OpenGrokBot','wolfqing','wolfqing/OpenGrokBot','A self-hosted Grok Bot · any model · every bot gets its own browser','')])]
SUBURL="https://shadabdoai.substack.com"
# blocks: ('p',text) ('h2',t) ('h3',t) ('fig',file,alt,caption) ('ul',[..]) ('ol',[..]) ('repos',group) ('sub',text)
B=[('fig','cover.jpg','Risograph illustration in violet, magenta and orange: a huge crowd of identical small robots fading into the distance, with two robots stepping forward, one holding a clipboard and one an envelope, and the Grok logo printed in the corner.',''),
('p',"Paid bot marketplaces charge $39 for a bot and $19 for a skill. Twenty open GitHub repos now give away 630 Grok Bots and 82 skills for nothing. At marketplace prices, that's $26,128 of bots."),
('p',"Nobody needs 630 bots. Most people need two good ones. This post gives you all 20 repos with links, sorted by the job they do, plus the one check I'd run before any bot touches your inbox, your card or your money."),
('p',"A quick honesty note: I haven't run all 20. I opened each repo, checked it's real, and read what it says it does. Use this as a map of what's out there, then test the two you pick."),
('fig','repo-map.png','A one-page map of all 20 Grok Bot repos as numbered cards in five colour groups, each with the repo name, what it does and its GitHub owner. Three cards are marked asks first.','The whole list on one page. Save it if you like a cheat sheet.'),
('h2','First, what Grok Bot is'),
('p',"Grok Bot is SpaceXAI's team of always-on agents, and version 1.0 shipped last week. Each bot gets its own computer, signs into the tools you connect, and keeps working around the clock. It works inside tools like Slack and it needs a paid plan, so Grok Bot itself isn't free. The bots and skills in these repos are."),
('p',"Two words you'll see a lot. A bot is a ready-made role: a name, a job, instructions and the tools it's allowed to use. A skill is a smaller ability you add to a bot, like triaging email or checking a claim. These repos let you copy a role in instead of writing one from scratch. Open the README first, because each repo explains how its bots or skills get added."),
('h2','The 20 repos, sorted by job')]
for g,items in R: B+= [('h3',g),('repos',items)]
B+=[('p',"If this list saved you an evening of digging, forward it to the one friend who's about to install 20 bots this weekend."),
('h2','The one check before any bot goes in'),
('p',"Ask one question: what can this bot send, buy or trade without me?"),
('p',"A bot with its own computer and your logins can do real things. That's the point, and it's also the risk. Three repos on this list build the brake in:"),
('ul',['<strong>07 hypergrok-trading-desk</strong>: no trade happens until you approve the ticket.','<strong>12 grokbot-imessage-skill</strong>: it drafts, you click send.','<strong>15 permission-slip for Gmail</strong>: reading is free, every send waits for your ok.']),
('p',"Make those your bar. If a bot can email, pay or post on its own, read its instructions line by line and start it on a test account."),
('p',"Three more checks before you trust any community repo:"),
('ol',['<strong>Last commit.</strong> A repo nobody has touched in months may not match how Grok Bot works today.','<strong>License.</strong> Make sure you\'re allowed to use it the way you plan to.','<strong>What it connects to.</strong> Give a bot only the tools its job needs. An outreach bot doesn\'t need your bank.']),
('h2',"The 2 I'd install first"),
('p',"Start with two. Every extra bot eats into the same usage, and most of them will sit idle anyway."),
('p',"<strong>Bot 1 is a team template.</strong> I'd take a team from 04 grok-bot-templates. It's the most complete repo here, and it gives you a shape to copy: which roles exist, how they hand work to each other, and what each one may touch."),
('p',"<strong>Bot 2 saves you an hour today.</strong> Pick the job that eats your time. For most people that's email, so I'd start with 15 permission-slip for Gmail. It reads everything and drafts replies, and it still waits for you before anything leaves."),
('p',"Give each one a single real task this week. Keep the ones that finish it and delete the rest. Next week, add one more."),
('sub',"I write a few free notes a week on how I really use AI. Subscribe and the next one lands in your inbox."),
('h2','Quick answers'),
('p',"<strong>Are these bots official?</strong> No. They're community repos on GitHub. SpaceXAI makes Grok Bot itself; these are roles and skills people built for it."),
('p',"<strong>Is Grok Bot free?</strong> No, it needs a paid plan. The repos are free."),
('p',"<strong>Where does $26,128 come from?</strong> 630 bots at $39 plus 82 skills at $19, the prices paid marketplaces charge. It's what this list would cost you there, not a price anyone pays."),
('p',"<strong>Which repo is best for a beginner?</strong> 03 awesome-grokbot is the easiest to read. 04 grok-bot-templates is the best one to copy from."),
('h2','Your turn'),
('p',"Which single job would you hand your first bot? Reply or leave a comment. I read every one, and the answers decide what I test next."),
('p',"P.S. If you know someone still running one bot for everything, restack this so they see it."),
]
def a(url,t): return f'<a href="{url}">{t}</a>'
def repos_html(items):
    out=[]
    for n,name,own,path,line,note in items:
        out.append(f'<p><strong>{a(G+path,f"{n}. {html.escape(name)}")}</strong><br>{html.escape(line)}<br>By {html.escape(own)}{(" · "+html.escape(note)) if note else ""}</p>')
    return '\n'.join(out)
def img64(f):
    mime='image/jpeg' if f.endswith('.jpg') else 'image/png';return f'data:{mime};base64,'+base64.b64encode(open('images/'+f,'rb').read()).decode()
def body_html():
    o=[]
    for b in B:
        k=b[0]
        if k=='p': o.append(f'<p>{b[1]}</p>')
        elif k in('h2','h3'): o.append(f'<{k}>{b[1]}</{k}>')
        elif k=='fig': o.append(f'<figure><img src="{img64(b[1])}" alt="{html.escape(b[2])}">'+(f'<figcaption>{b[3]}</figcaption>' if b[3] else '')+'</figure>')
        elif k=='ul': o.append('<ul>'+''.join(f'<li>{x}</li>' for x in b[1])+'</ul>')
        elif k=='ol': o.append('<ol>'+''.join(f'<li>{x}</li>' for x in b[1])+'</ol>')
        elif k=='repos': o.append(repos_html(b[1]))
        elif k=='sub': o.append(f'<p><strong>{b[1]}</strong> {a(SUBURL,"Subscribe to Shadab Do AI")}</p>')
    return '\n'.join(o)
CSS='''@font-face{font-family:Inter;src:local("Inter")}body{margin:0;background:#fff;color:#1a1a1a;font:400 19px/1.65 Inter,system-ui,-apple-system,Segoe UI,Arial,sans-serif}
main{max-width:720px;margin:0 auto;padding:40px 22px 80px}h1{font:800 40px/1.15 Inter,system-ui,sans-serif;letter-spacing:-.8px;margin:0 0 10px}
.sub{font:500 21px/1.4 Inter,system-ui,sans-serif;color:#555;margin:0 0 14px}.by{color:#6b6b76;font-size:15px;margin-bottom:28px}
h2{font:800 28px/1.25 Inter,system-ui,sans-serif;margin:44px 0 12px}h3{font:800 21px/1.3 Inter,system-ui,sans-serif;margin:30px 0 8px;color:#6D28D9}
a{color:#C026D3}figure{margin:28px 0}img{max-width:100%;height:auto;border-radius:10px;display:block}figcaption{font-size:15px;color:#6b6b76;margin-top:8px}
li{margin:6px 0}p{margin:0 0 16px}'''
def page(full):
    head=f'<h1>{html.escape(TITLE)}</h1><p class="sub">{html.escape(SUB)}</p><p class="by">Muhammad Shadab Shams · Shadab Do AI</p>' if full else ''
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(TITLE)}</title><style>{CSS}</style></head><body><main>{head}{body_html()}</main></body></html>'
os.makedirs('kit/images',exist_ok=True)
open('kit/01-ARTICLE-READING-COPY.html','w').write(page(True))
open('kit/02-ARTICLE-TO-PASTE.html','w').write(page(False))
def txt(s): return '\ufeff'+s.replace('\n','\r\n')
def strip(s): return re.sub(r'<[^>]+>','',s).replace('&amp;','&').replace('&quot;','"')
T=[]
for b in B:
    k=b[0]
    if k=='p': T.append(strip(re.sub(r'<a href="([^"]+)">([^<]+)</a>',r'\2 (\1)',b[1])))
    elif k=='h2': T.append('## '+b[1])
    elif k=='h3': T.append('### '+b[1])
    elif k=='fig': T.append(f'[IMAGE: images/{b[1]}]'+(f' Caption: {b[3]}' if b[3] else ''))
    elif k in('ul','ol'): T.append('\n'.join((('- ' if k=='ul' else f'{i+1}. ')+strip(x)) for i,x in enumerate(b[1])))
    elif k=='repos': T.append('\n\n'.join(f'{n}. {name} ({G+path})\n{line}\nBy {own}'+(f' · {note}' if note else '') for n,name,own,path,line,note in b[1]))
    elif k=='sub': T.append(f'{b[1]} Subscribe to Shadab Do AI ({SUBURL})')
open('kit/03-ARTICLE-COPY.txt','w',encoding='utf-8',newline='').write(txt('\n\n'.join(T)+'\n'))
open('kit/04-TITLE-AND-SUBTITLE.txt','w',encoding='utf-8',newline='').write(txt(f'TITLE:\n{TITLE}\n\nSUBTITLE:\n{SUB}\n'))
figs=[b for b in B if b[0]=='fig']
open('kit/IMAGE-PLACEMENT.txt','w',encoding='utf-8',newline='').write(txt('\n\n'.join([f'images/cover.jpg\nPlacement: very top of the body (also set it as the post cover / social image)\nCaption: none\nAlt text: {figs[0][2]}',f'images/repo-map.png\nPlacement: after the paragraph that starts "A quick honesty note"\nCaption: {figs[1][3]}\nAlt text: {figs[1][2]}'])+'\n'))
open('kit/START-HERE.txt','w',encoding='utf-8',newline='').write(txt('1. Open 02-ARTICLE-TO-PASTE.html in Chrome (double-click it, not a text editor).\n2. Ctrl+A, Ctrl+C, then paste normally into the Substack post body.\n3. Paste the title and subtitle from 04-TITLE-AND-SUBTITLE.txt into their own fields.\n4. If an image did not come across, upload it from images/ at the spot listed in IMAGE-PLACEMENT.txt.\n5. Preview on desktop and phone, click 2 or 3 repo links, then publish.\n6. Copy the live article link into the LinkedIn first comment and the X reply.\n'))
for f in os.listdir('images'): open('kit/images/'+f,'wb').write(open('images/'+f,'rb').read())
# checks
p2=open('kit/02-ARTICLE-TO-PASTE.html').read();txt3=open('kit/03-ARTICLE-COPY.txt',encoding='utf-8').read()
words=len(strip(re.sub(r'<figure>.*?</figure>','',p2,flags=re.S)).split())
print('words',words,'| tables',p2.count('<table'),'| pipe rows',len(re.findall(r'^\s*\|.*\|',txt3,re.M)),'| github links',p2.count('href="https://github.com/'),'| title in body',TITLE in p2,'| dashes',bool(re.search('[\u2014\u2013]',p2+txt3)))
for f in figs:
    emb=re.search(r'data:image/[a-z]+;base64,([A-Za-z0-9+/=]+)',p2[p2.find(f[2][:30])-2000000 if False else 0:]) 
import base64 as b6
embs=re.findall(r'data:image/[a-z]+;base64,([A-Za-z0-9+/=]+)',p2)
print('embedded',len(embs),[hashlib.md5(b6.b64decode(e)).hexdigest()[:8] for e in embs],[hashlib.md5(open('images/'+f[1],'rb').read()).hexdigest()[:8] for f in figs])
bad=[w for w in ['leverage','utilize','game-changer','game changer','delve','dive in','unlock','seamless','robust','what do you think','in today','landscape','journey'] if w in (p2+txt3).lower()]
print('banned',bad)
with zipfile.ZipFile('substack-grok-bots-kit.zip','w',zipfile.ZIP_DEFLATED) as z:
    for root,_,fs in os.walk('kit'):
        for f in fs: z.write(os.path.join(root,f),os.path.relpath(os.path.join(root,f),'kit'))
print(os.path.getsize('substack-grok-bots-kit.zip'))
