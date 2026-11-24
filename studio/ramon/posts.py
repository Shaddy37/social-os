import os as _os
STUDIO=globals().get('STUDIO') or _os.environ.get('STUDIO') or _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
exec(open(STUDIO+'/ramon/rk.py').read())
import json,os
P={}
def a(x,y,inner,z=2): return f'<div style="position:absolute;left:{x}px;top:{y}px;z-index:{z}">{inner}</div>'
# ---- carousel 1: your ex vs claude
def vs(left_ui,lcap,right_ui,rcap,uy=600):
    b=a(205,250,'<img src="'+R+'rosewilted.png" style="height:150px">')+H('Your ex',420,104,480).replace('left:300px','left:30px')
    b+=a(740,260,tile('claude',140))+f'<div style="position:absolute;top:420px;left:560px;width:500px;text-align:center;font:800 104px/1 Inter;letter-spacing:-4.7px">Claude</div>'
    b+=f'<div style="position:absolute;top:420px;left:30px;width:500px;text-align:center;font:800 104px/1 Inter;letter-spacing:-4.7px">Your ex</div>'
    b=b.replace(H('Your ex',420,104,480).replace('left:300px','left:30px'),'')
    b+=a(40,uy,left_ui)+a(570,uy,right_ui)+cap(lcap,30,1090,500)+cap(rcap,560,1090,500)
    return page(b+arrow())
C1=[vs(blue([('hey','09:58',False),('are you free later?','10:02',True)]),'Leaves you on read',cchat('let’s build a startup','Love it. Here’s a first plan:<br><b>1.</b> Pick one problem<br><b>2.</b> Talk to 10 people<br><b>3.</b> Ship a tiny MVP'),'Replies in 2 seconds',uy=600),
 vs(grey('I just need some space right now.','21:14'),'Needs space',cchat('you still up?','Always. What are we building tonight?'),'Up at 1 AM with you',uy=640),
 vs(blocked(),'Blocks you',cchat('explain it again, I still don’t get it','No problem. Let’s go slower, one step at a time. I’m not going anywhere.'),'Never gets annoyed',uy=600),
 vs('<div style="position:relative;width:470px;height:420px">'+''.join(f'<img src="{R}receipt.png" style="position:absolute;left:{x}px;top:{y}px;width:180px;transform:rotate({r}deg)">' for x,y,r in [(0,10,-8),(140,0,5),(280,20,-4),(60,180,6),(220,170,-6)])+'</div>','Surprise bills',plan(),'One flat plan',uy=580),
 page(H('Okay. Claude has<br>limits too.',260,96)+a(260,560,limit())+cap('Nobody’s perfect.',140,900,800,56,800)+cap('Comment “EX” if Claude knows you<br>better than your last relationship.',90,1010,900,38)+bar(480,1230)+handle())]
# ---- carousel 2: builder on instagram vs real life
def igvr(role,items):
    b=H(f'{role} on Instagram',70,78)+a(190,190,avatar(240))+a(640,170,igempty(250))
    b+=H(f'{role} in real life',690,78)+items
    return page(b+handle())
C2=[igvr('Builder', ob('laptop',60,820,380,-4)+ob('macmini',470,850,250,0)+ob('monitor',760,790,280,3)+a(80,1080,contrib(430))+a(570,1090,deploy('my-app','Ready',430))+a(450,780,clawd(120))+ob('latte',920,1060,110,4)+arrow()),
 igvr('Developer', ob('hoodie',50,820,330,-6)+ob('energycan',400,830,130,4)+ob('headphones',560,820,250,-3)+ob('usbc-hub-tangled',830,830,200,5)+a(90,1080,term(['$ npm run build','✓ built in 2.4s'],480))+a(640,1070,clawd(150))+ob('iced-coffee-cup',880,1040,130,-3)+arrow()),
 igvr('Indie hacker', ob('phone',60,800,200,-8)+a(250,820,notif('stripe','Stripe','Payment received · first customer','now',520))+ob('cupnoodles',820,800,190,4)+ob('notebook',60,1040,330,-5)+a(470,1040,clawd(140))+ob('laptop',660,1010,360,3)
   +'<div style="position:absolute;bottom:80px;left:0;right:0;text-align:center;font:700 34px Inter;color:#0B0B0F">Post what you build. Reply <span style="background:'+G+';color:#fff;padding:4px 14px;border-radius:10px">BUILD</span></div>')]
# ---- singles
def lab(t,x,y,w=440): return cap(t,x,y,w,68,800)
S={}
S['vitamin-c']=page(H('I need more Vitamin C',190,96)+a(170,420,clawd(250))+lab('Claude',70,700)+a(580,440,mrr('$5,214','343%',430))+lab('Customers',570,700)+ob('mug',170,880,240,0)+lab('Coffee',70,1150)+a(565,880,usage(460))+lab('Credits',570,1150)+handle())
S['social-circle']=page(H('My social circle<br>over the years',220,92)+a(40,560,wagroup('Uni gang','48 members',300))+a(390,560,wagroup('Close friends','3 members',300))+a(790,600,clawd(230))+cap('2019',40,940,300,64,800)+cap('2023',390,940,300,64,800)+cap('Now',740,940,330,64,800)+bar(480,1110)+handle())
S['pain-relief']=page(H('Pain relief as a kid:',110,84)+ob('bandage',250,260,580,0)+H('Pain relief as an adult:',600,84)+ob('laptop',90,760,380,-3)+ob('dumbbells',520,760,240,0)+a(810,770,clawd(170))+ob('latte',110,1060,170,0)+a(330,1080,mrr('$50,000','343%',380))+ob('energycan',820,980,140,4)+handle())
S['people-my-age']=page(H('People my age:',110,88,560).replace('text-align:center','text-align:left').replace('left:260px','left:70px')+ob('phone',150,260,260,-10)+a(560,190,dating(330))
 +H('Me:',740,110,300).replace('text-align:center','text-align:left').replace('left:390px','left:70px')+ob('laptop',240,800,470,0)+a(640,760,deploy('my-saas','Ready',400))+a(560,1030,contrib(470))+handle())
S['ask-my-team']=page(H('Wait, let me ask<br>my team first.',90,84)+ob('monkey',120,330,620,0)+cap('My team:',700,420,330,52,800)+''.join(a(760,520+i*170,tile(t,110))+cap(n,870,548+i*170,200,34,700).replace('text-align:center','text-align:left') for i,(t,n) in enumerate([('claude','Claude'),('cursor','Cursor'),('openai','ChatGPT'),('perplexity','Perplexity')]))+handle())
row=lambda y,items: ''.join(a(130+i*300,y,tile(t,150))+cap(n,60+i*300,y+170,290,32,700) for i,(t,n) in enumerate(items))
S['three-choices']=page(H('Builders have 3 big<br>choices in life:',90,84)+row(330,[('claude','Claude'),('openai','ChatGPT'),('googlegemini','Gemini')])+'<div style="position:absolute;left:120px;right:120px;top:600px;height:2px;background:#EEE"></div>'+row(660,[('cursor','Cursor'),('visualstudiocode','VS Code'),('windsurf','Windsurf')])+'<div style="position:absolute;left:120px;right:120px;top:930px;height:2px;background:#EEE"></div>'+row(990,[('lovable','Lovable'),('replit','Replit'),('supabase','Supabase')])+bar(480,1250)+handle())
os.makedirs('out',exist_ok=True); jobs=[]
for k,h in list(S.items())+[(f'c1-{i+1:02d}',h) for i,h in enumerate(C1)]+[(f'c2-{i+1:02d}',h) for i,h in enumerate(C2)]:
    open(f'out/{k}.html','w').write(h); jobs.append({'html':os.path.abspath(f'out/{k}.html'),'still':os.path.abspath(f'out/{k}.png')})
json.dump(jobs,open('/tmp/ram.json','w')); print(len(jobs))
