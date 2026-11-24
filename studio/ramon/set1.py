import os as _os
STUDIO=globals().get('STUDIO') or _os.environ.get('STUDIO') or _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
exec(open(STUDIO+'/ig-weeks/common.py').read().split('TL=lambda')[0])
exec(open(STUDIO+'/ramon/rk2.py').read())
EX='Extra post (Ramon Frost style): post as a 3rd post that day, or swap it in for one of the day’s singles.'
def vs2(l_icon,lname,left_ui,lcap,r_icon,rname,right_ui,rcap,uy=600):
    b=a(205,250,l_icon)+a(740,260,r_icon)
    b+=f'<div style="position:absolute;top:420px;left:30px;width:500px;text-align:center;font:800 {104 if len(lname)<9 else 84}px/1 Inter;letter-spacing:-4px">{lname}</div><div style="position:absolute;top:420px;left:560px;width:500px;text-align:center;font:800 {104 if len(rname)<9 else 84}px/1 Inter;letter-spacing:-4px">{rname}</div>'
    return page(b+a(40,uy,left_ui)+a(570,uy,right_ui)+cap(lcap,30,1090,500)+cap(rcap,560,1090,500)+arrow())
ROSE='<img src="'+R+'rosewilted.png" style="height:150px">'
def vsx(*args,**k): return vs2(ROSE,'Your ex',args[0],args[1],tile('claude',140),'Claude',args[2],args[3],**k)
C('2026-11-26','rf-ex-vs-claude','Carousel: your ex vs Claude (Ramon style)','comparison carousel, 5 slides',
 [vsx(blue([('hey','09:58',False),('are you free later?','10:02',True)]),'Leaves you on read',cchat('let’s build a startup','Love it. Here’s a first plan:<br><b>1.</b> Pick one problem<br><b>2.</b> Talk to 10 people<br><b>3.</b> Ship a tiny MVP'),'Replies in 2 seconds'),
  vsx(grey('I just need some space right now.','21:14'),'Needs space',cchat('you still up?','Always. What are we building tonight?'),'Up at 1 AM with you',uy=640),
  vsx(blocked(),'Blocks you',cchat('explain it again, I still don’t get it','No problem. Let’s go slower, one step at a time. I’m not going anywhere.'),'Never gets annoyed'),
  vsx('<div style="position:relative;width:470px;height:420px">'+''.join(f'<img src="{R}receipt.png" style="position:absolute;left:{x}px;top:{y}px;width:180px;transform:rotate({r}deg)">' for x,y,r in [(0,10,-8),(140,0,5),(280,20,-4),(60,180,6),(220,170,-6)])+'</div>','Surprise bills',plan(),'One flat plan',uy=580),
  page(H('Okay. Claude has<br>limits too.',260,96)+a(260,560,limit())+cap('Nobody’s perfect.',140,900,800,56,800)+cap('Comment “EX” if Claude knows you<br>better than your last relationship.',90,1010,900,38)+bar(480,1230)+handle())],
 'Your ex vs Claude 😂 (swipe to the end)'+T+'One leaves you on read. One replies in 2 seconds with a 3-step startup plan. One needs space. One is up at 1 AM asking what we’re building. Okay, Claude has a usage limit too. Nobody’s perfect.'+T+'Comment “EX” if Claude knows you better than your last relationship.'+T+'#claudeai #aihumor #vibecoding #techhumor',
 'Your ex vs Claude 😂 Claude has limits too. Comment EX.','Your ex vs Claude: funny AI comparison carousel','A funny comparison carousel: your ex vs Claude AI. Leaves you on read vs replies in 2 seconds, needs space vs up at 1 AM, blocks you vs never gets annoyed, surprise bills vs one flat plan. AI humor for builders and vibe coders.',
 'White carousel comparing Your ex (a dying plant) with Claude. Slide 1: a blue message left on read vs Claude replying with a startup plan. Slide 2: needs space vs up at 1 AM. Slide 3: a blocked contact vs Claude explaining again. Slide 4: a pile of receipts vs one flat plan. Slide 5: a usage limit card, nobody is perfect.',
 U('2026-11-26','rf-ex-vs-claude','comparison carousel','humor','your ex vs Claude, left on read vs replies in 2 seconds, needs space vs up at 1 AM, blocks you vs never annoyed, surprise bills vs one flat plan, usage limit nobody is perfect','Comment EX'))
def igvr(role,items,last=''):
    return page(H(f'{role} on Instagram',70,78)+a(190,190,avatar(240))+a(640,170,igempty(250))+H(f'{role} in real life',690,78)+items+last+handle())
C('2026-11-29','rf-builder-ig-vs-real','Carousel: builder on Instagram vs in real life (Ramon style)','comparison carousel, 3 slides',
 [igvr('Builder', ob('laptop',60,820,380,-4)+ob('macmini',470,850,250,0)+ob('monitor',760,790,280,3)+a(70,1080,contrib(430))+a(560,1070,deploy('my-app','Ready',430))+a(450,780,clawd(120))+'<div style="position:absolute;top:1235px;right:60px">'+arrow().replace('position:absolute;bottom:70px;left:0;right:0;','')+'</div>'),
  igvr('Developer', ob('hoodie',50,820,330,-6)+ob('energycan',400,830,130,4)+ob('headphones',560,820,250,-3)+ob('usbc-hub-tangled',830,830,200,5)+a(90,1080,term(['$ npm run build','✓ built in 2.4s'],480))+a(640,1070,clawd(150))+ob('iced-coffee-cup',880,1040,130,-3)+arrow()),
  igvr('Indie hacker', ob('phone',40,790,190,-8)+a(250,800,notif('stripe','Stripe','Payment received · first customer','now',520))+ob('cupnoodles',830,790,180,4)+ob('notebook',50,990,300,-5)+a(420,990,clawd(130))+ob('laptop',640,960,380,3),
   '<div style="position:absolute;bottom:84px;left:0;right:0;text-align:center;font:700 34px Inter;color:#0B0B0F">Post what you build. Reply <span style="background:'+G+';color:#fff;padding:4px 14px;border-radius:10px">BUILD</span></div>')],
 'Builders on Instagram: 0 posts. Builders in real life: 3 monitors, a deploy that just went green and a first customer 👀'+T+'If you build things, post them. Nobody can find work you never show.'+T+'Reply BUILD and I’ll send you my simple posting checklist.'+T+'#buildinpublic #indiehacker #developerlife #vibecoding',
 'Builders on Instagram: 0 posts. In real life: shipping every day. Post what you build. Reply BUILD.','Builder on Instagram vs builder in real life','Funny carousel: builders, developers and indie hackers have empty Instagram profiles but busy real lives full of deploys, laptops, GitHub streaks and first customers. Build in public.',
 'Three slides. Top: an empty Instagram profile with 0 posts. Bottom: real life. Builder: laptop, Mac mini, monitor, GitHub streak, deploy ready. Developer: hoodie, energy drink, headphones, tangled hub, terminal build passed. Indie hacker: Stripe first payment, noodles, notebook, laptop. Ends with Reply BUILD.',
 U('2026-11-29','rf-builder-ig-vs-real','comparison carousel','humor','builder developer indie hacker on Instagram 0 posts vs real life shipping, deploy ready, GitHub streak, first Stripe payment, post what you build','Reply BUILD'))
