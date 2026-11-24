C('2026-12-15','carousel-real-break','Carousel: how to take a real break from work','object + UI step carousel',
 [cover('How to take a real<br>break from work','6 steps so nobody needs you for a week.',[ob('laptop',50,90,420,-4),ob('sleepmask',510,60,300,4),ob('mug',840,120,160,6),ob('phone',560,300,170,-10)])]+
 car([('Set the out-of-office','Dates, who to contact instead and when you’re back. Nothing else.'),('Hand off the 3 open things','Write them down, give each an owner. Most “emergencies” are just undocumented tasks.'),('Log out of work apps','Slack, email, dashboards. Logged out beats “notifications off”.'),('Pick one emergency contact','One person can reach you by phone. Everyone else waits.'),('Plan day one back','Write tomorrow’s first task before you leave. Returning stops feeling scary.'),('Plan something fun','Rest is easier with a plan: a trip, a game, a book, a friend.')],
  [ob('laptop',90,320,520,-3)+at(520,190,toggle('Out of office',True,460),4)+at(560,400,note('Auto-reply','Back Jan 4. Urgent: Sam.',420),-3),
   ob('notebook',100,190,480,-5)+at(560,240,note('Handoff','1. Invoice → Sam<br>2. Bug #42 → Ana<br>3. Launch → Jan',420),4),
   ob('phone',140,180,300,-8)+''.join(at(500+(i%2)*200,230+(i//2)*200,tile(t,150),[-5,4,-3,5][i]) for i,t in enumerate(['slack','gmail','notion','github'])),
   ob('phone',140,180,300,-8)+at(500,280,notif('phone','Emergency only','Sam can call. Nobody else.','',500),3),
   ob('planner',110,220,380,-5)+at(560,300,note('Jan 4, 9 AM','Reply to 5 emails. Then lunch.',400),4),
   ob('passport',100,200,320,-6)+ob('books',470,190,340,5)+ob('controller',560,480,320,-4)])+
 [end('Off','Means off. The work will be there.','BREAK')],
 'How to take a real break from work: set the out-of-office, hand off the 3 open things, log out of work apps, pick one emergency contact, plan day one back and plan something fun.'+T+'Reply BREAK and I’ll send the out-of-office template I use.'+T+'#worklifebalance #holidays #burnout #outofoffice #remotework',
 'How to take a real break from work: 6 steps. Reply BREAK. #worklifebalance #holidays #burnout #outofoffice #remotework',
 'How to take a real break from work (6 steps)','Holiday break checklist: out-of-office, handoff, log out of work apps, one emergency contact, plan day one back, plan something fun.',
 'Carousel, 8 slides with a real laptop, phone, planner, passport and app cards. Steps: set the out-of-office; hand off the 3 open things; log out of work apps; pick one emergency contact; plan day one back; plan something fun. End: reply BREAK.',
 U('2026-12-15','carousel-real-break','object + UI step carousel','knowledge','ooo, handoff 3 things, log out apps, one emergency contact, plan day one back, plan fun','Reply BREAK'))
C('2026-12-16','carousel-desk-gifts','Carousel: 8 useful gifts for people who work at a desk','object gift carousel',
 [cover('8 useful gifts for people<br>who work at a desk','No gadgets they’ll never use.',[ob('giftbox',60,70,300,-5),ob('desklamp',400,40,260,0),ob('mug',700,140,200,6),ob('snakeplant',880,40,150,0)])]+
 carK('Gift',[('A warm desk lamp','Warm light in the evening is easier on the eyes than a bright ceiling light.'),('A mug that keeps coffee hot','Insulated or a mug warmer. Coffee goes cold during the first meeting.'),('A paper planner','A daily page to plan 3 tasks. No notifications.'),('Noise-canceling headphones','For open offices, cafés and loud homes.'),('A plant that’s hard to kill','Snake plants handle low light and missed watering.'),('A big water bottle','Most desk workers forget to drink. A big bottle on the desk helps.'),('A cozy desk blanket','Home offices get cold in winter.'),('Walking shoes','The best desk gift is time away from the desk.')],
  [ob('desklamp',300,150,460,0)]+[ob('mug',320,180,420,0)]+[ob('planner',340,150,380,-4)]+[ob('headphones',260,170,520,-3)]+[ob('snakeplant',350,120,360,0)]+[ob('tumbler',420,130,200,0)]+[ob('blanket',240,220,600,-3)]+[ob('sneakers',220,220,620,-4)])+
 [end('8 gifts','For the desk worker in your life.','GIFTS')],
 '8 useful gifts for people who work at a desk: a warm desk lamp, a mug that keeps coffee hot, a paper planner, noise-canceling headphones, a plant that’s hard to kill, a big water bottle, a cozy desk blanket and walking shoes.'+T+'Save this for your shopping list. Reply GIFTS and I’ll send the full list with links.'+T+'#giftideas #christmasgifts #giftguide #workfromhome #desksetup',
 '8 useful gifts for people who work at a desk. Reply GIFTS for links. #giftideas #christmasgifts #giftguide #workfromhome #desksetup',
 '8 useful gifts for people who work at a desk','Desk worker gift guide: desk lamp, insulated mug, paper planner, headphones, snake plant, water bottle, desk blanket and walking shoes.',
 'Carousel, 10 slides, each with one large real object: desk lamp, mug, planner, headphones, snake plant, water bottle, blanket and sneakers, with a short reason for each. End: reply GIFTS.',
 U('2026-12-16','carousel-desk-gifts','object gift carousel','knowledge','desk lamp, hot mug, planner, headphones, snake plant, water bottle, blanket, walking shoes','Reply GIFTS'))
C('2026-12-17','carousel-ai-plan-2027','Carousel: use AI to plan your 2027 (5 prompts)','chat UI step carousel',
 [cover('Use AI to plan<br>your 2027','5 prompts. Works in ChatGPT, Claude or Gemini.',[ob('planner',50,70,330,-5),ob('laptop',420,100,420,4),TL(['openai','claude','googlegemini'],390,700)])]+
 car([('Review the year','“Here are my 2026 notes. What patterns do you see in what worked and what didn’t?”'),('Pick 3 goals, not 12','“From these 12 goals, help me choose the 3 that matter most and explain why.”'),('Break each into months','“Turn this goal into 12 monthly milestones I can check.”'),('Find the first step','“What’s the smallest action I can do this week for each goal?”'),('Plan for bad weeks','“What will probably stop me, and what’s my backup plan?”')],
  [at(110,220,chat([('me','Here are my 2026 notes. What patterns do you see?'),('ai','You shipped most in weeks with no travel…')],700),-2)+ob('notebook',700,520,280,6),
   at(110,220,chat([('me','From these 12 goals, help me pick 3.'),('ai','Keep: health, the app, savings. Pause the rest.')],700),-2)+ob('planner',720,520,240,5),
   at(110,220,chat([('me','Turn “launch the app” into 12 monthly milestones.')],700),-2)+at(140,420,note('Jan','Landing page + 10 signups',420),3)+ob('map',620,430,340,6),
   at(110,220,chat([('me','Smallest step this week for each goal?'),('ai','Health: 2 walks. App: write the homepage.')],720),-2)+ob('sneakers',660,520,320,5),
   at(110,220,chat([('me','What will probably stop me?'),('ai','Late nights. Backup: no screens after 11 PM.')],700),-2)+ob('alarmclock',700,500,260,6)])+
 [end('3 goals','12 milestones. One step this week.','PLAN2027')],
 'Use AI to plan your 2027 with 5 prompts: review the year, pick 3 goals not 12, break each into monthly milestones, find the first step this week and plan for bad weeks. Works in ChatGPT, Claude or Gemini.'+T+'Reply PLAN2027 and I’ll send all 5 prompts to copy.'+T+'#goals2027 #newyear #aitools #planning #chatgpt',
 'Use AI to plan your 2027: 5 prompts. Reply PLAN2027. #goals2027 #newyear #aitools #planning #chatgpt',
 'Use AI to plan your 2027 (5 prompts for ChatGPT, Claude, Gemini)','Five AI planning prompts: review the year, choose 3 goals, monthly milestones, a first step and a plan for bad weeks.',
 'Carousel, 7 slides with chat bubbles and real objects. Prompts: review the year; pick 3 goals, not 12; break each into months; find the first step; plan for bad weeks. End: reply PLAN2027.',
 U('2026-12-17','carousel-ai-plan-2027','chat UI step carousel','knowledge','review year, 3 goals, monthly milestones, first step, bad weeks plan','Reply PLAN2027'))
