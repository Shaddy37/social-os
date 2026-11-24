C('2027-01-05','carousel-nutrition-label','Carousel: read a nutrition label in 30 seconds','object + UI step carousel',
 [cover('Read a nutrition label<br>in 30 seconds','5 things to check, in this order.',[ob('salad',60,70,300,-5),ob('ricebowl',420,100,280,4),ob('cupnoodles',780,70,220,6)])]+
 car([('Serving size first','Every number on the label is for one serving. The pack might be three.'),('Calories per serving','Multiply by the servings you actually eat.'),('Look for added sugars','It has its own line on many labels now. Less is better.'),('Fiber and protein','These keep you full. More is usually better.'),('Read the ingredients','They’re listed by weight, biggest first. Short lists are a good sign.'),('5% is low, 20% is high','The % Daily Value tells you fast if a food is high or low in something.')],
  [ob('cupnoodles',150,240,320,-5)+at(520,230,note('Serving size','1 cup · 3 servings per pack',420),4),
   ob('cupnoodles',150,240,320,-5)+at(520,230,stat('Calories','290 × 3',None,380),4),
   ob('energycan',170,240,180,-5)+at(470,230,note('Added sugars','Check this line',400),4),
   ob('ricebowl',120,250,380,-4)+at(560,230,note('Fiber · Protein','Higher keeps you full',400),4),
   ob('salad',120,260,360,-4)+at(560,230,note('Ingredients','Biggest first',380),4),
   ob('omelette',110,260,400,-4)+at(560,220,stat('% Daily Value','5% low · 20% high',None,400),4)])+
 [end('30 sec','Shop faster. Eat better. No diet needed.','LABEL')],
 'Read a nutrition label in 30 seconds: serving size first, calories per serving, look for added sugars, check fiber and protein, read the ingredients (listed by weight, biggest first) and remember 5% Daily Value is low and 20% is high.'+T+'Reply LABEL and I’ll send a 1-page cheat sheet.'+T+'#nutrition #healthyeating #foodlabels #wellness #groceryshopping',
 'Read a nutrition label in 30 seconds. Reply LABEL. #nutrition #healthyeating #foodlabels #wellness #groceryshopping',
 'How to read a nutrition label in 30 seconds','Nutrition label checklist: serving size, calories, added sugars, fiber and protein, ingredients by weight and the 5/20 % Daily Value rule.',
 'Carousel, 8 slides with real food cutouts: salad, rice bowl, cup noodles, energy drink and omelette plus label note cards. Steps: serving size first; calories per serving; added sugars; fiber and protein; read the ingredients; 5% is low, 20% is high. End: reply LABEL.',
 U('2027-01-05','carousel-nutrition-label','object + UI step carousel','knowledge','serving size, calories, added sugars, fiber protein, ingredients order, 5/20 DV','Reply LABEL'))
C('2027-01-06','carousel-passwords-20-min','Carousel: make your passwords safe in 20 minutes','object + UI step carousel',
 [cover('Make your passwords<br>safe in 20 minutes','Do this once. Sleep better all year.',[ob('padlock',70,60,240,-6),ob('phone',380,90,230,4),ob('laptop',680,100,330,5)])]+
 car([('Get a password manager','It remembers everything so you only remember one strong password.'),('Lock down your email first','Your email resets every other account. Give it 2-factor today.'),('Turn on 2-factor everywhere it matters','Bank, email, socials, cloud storage. An app beats SMS codes.'),('Check if you’ve been leaked','haveibeenpwned.com is free. Change anything it finds.'),('Use passkeys where you can','Google, Apple and many apps support them. No password to steal.'),('Save your backup codes','Print them or keep them in the password manager. Not in your email.')],
  [ob('laptop',90,330,500,-3)+at(560,190,note('Password manager','One strong main password',420),4),
   ob('phone',140,240,300,-6)+at(470,220,notif('gmail','Gmail','2-Step Verification is on','now',460),4),
   ob('phone',140,240,300,-6)+at(470,220,toggle('2-factor login',True,440),4),
   ob('laptop',90,330,500,-3)+at(560,190,note('haveibeenpwned.com','Check your email address',420),4),
   ob('phone',140,240,300,-6)+at(470,220,note('Passkey saved','Sign in with Face ID',420),4),
   ob('padlock',150,250,300,-4)+at(520,230,note('Backup codes','Printed · in a drawer',400),4)])+
 [end('20 min','Fewer hacks. Fewer “I lost my account” days.','SAFE')],
 'Make your passwords safe in 20 minutes: get a password manager, lock down your email first, turn on 2-factor everywhere it matters, check haveibeenpwned.com, use passkeys where you can and save your backup codes.'+T+'Reply SAFE and I’ll send the full checklist.'+T+'#cybersecurity #passwords #2fa #onlinesafety #techtips',
 'Make your passwords safe in 20 minutes. Reply SAFE. #cybersecurity #passwords #2fa #onlinesafety #techtips',
 'Make your passwords safe in 20 minutes (6 steps)','Password safety: a manager, email 2-factor first, 2FA everywhere, a breach check, passkeys and saved backup codes.',
 'Carousel, 8 slides with a real padlock, phone and laptop plus security cards. Steps: get a password manager; lock down your email first; turn on 2-factor; check haveibeenpwned.com; use passkeys; save your backup codes. End: reply SAFE.',
 U('2027-01-06','carousel-passwords-20-min','object + UI step carousel','knowledge','password manager, email 2fa first, 2fa everywhere, haveibeenpwned, passkeys, backup codes','Reply SAFE'))
C('2027-01-07','carousel-ai-learn-faster','Carousel: use AI to learn anything faster (5 prompts)','chat + object step carousel',
 [cover('Use AI to learn<br>anything faster','5 prompts. Works in ChatGPT, Claude or Gemini.',[ob('books',60,80,300,-5),ob('laptop',400,110,360,4),ob('notebook',800,90,200,6)])]+
 car([('Explain it like a good teacher','“Explain [topic] to a beginner with one everyday example.”'),('Quiz me','“Ask me 5 questions on this, one at a time. Wait for my answer.”'),('Find my gaps','“Here’s what I think I know. What did I get wrong or miss?”'),('Make a 2-week plan','“I have 20 minutes a day. Give me a 14-day plan with one task a day.”'),('Explain my mistake','“Here’s my answer and the right one. Why was mine wrong?”')],
  [ob('laptop',80,360,440,-3)+at(470,170,chat([('me','Explain compound interest to a beginner, one everyday example'),('ai','Think of a snowball rolling downhill…')],520),3),
   ob('laptop',80,360,440,-3)+at(470,170,chat([('me','Quiz me, 5 questions, one at a time'),('ai','Question 1 of 5: …')],520),3),
   ob('notebook',80,320,400,-4)+at(470,170,chat([('me','Here’s what I know. What did I miss?'),('ai','You’ve got the basics. Two gaps: …')],520),3),
   ob('planner',120,300,270,-4)+at(470,170,chat([('me','20 min a day, 14-day plan'),('ai','Day 1: … Day 2: …')],520),3),
   ob('notebook',80,320,400,-4)+at(470,170,chat([('me','Why was my answer wrong?'),('ai','You mixed up two ideas: …')],520),3)])+
 [end('5 prompts','Use AI as a tutor, not a cheat sheet.','LEARN')],
 'Use AI to learn anything faster with 5 prompts that work in ChatGPT, Claude or Gemini: explain it like a good teacher, quiz me, find my gaps, make a 2-week plan and explain my mistake.'+T+'Reply LEARN and I’ll send all 5 prompts to copy.'+T+'#ai #chatgpt #learning #studytips #productivity',
 'Use AI to learn anything faster (5 prompts). Reply LEARN. #ai #chatgpt #learning #studytips #productivity',
 'Use AI to learn anything faster: 5 prompts','Five AI tutor prompts: teacher explanation, quiz me, find my gaps, a 2-week plan and explain my mistake.',
 'Carousel, 7 slides with a real laptop, books, notebook and planner plus chat cards. Prompts: explain it like a good teacher; quiz me; find my gaps; make a 2-week plan; explain my mistake. End: reply LEARN.',
 U('2027-01-07','carousel-ai-learn-faster','chat + object step carousel','knowledge','teacher explain, quiz me, find gaps, 2-week plan, explain mistake','Reply LEARN'))
C('2027-01-08','carousel-desk-breaks','Carousel: 2-minute desk breaks that actually help','object + UI step carousel',
 [cover('2-minute desk breaks<br>that actually help','For people who sit 8 hours and feel it.',[ob('monitor',60,80,360,-4),ob('watch',470,110,220,5),ob('waterglass',800,90,160,6)])]+
 car([('The 20-20-20 rule','Every 20 minutes, look at something 20 feet away for 20 seconds.'),('Roll your shoulders','10 slow rolls back. Your shoulders creep up while you type.'),('Stretch your wrists','Arm out, palm up, gently pull the fingers back. 15 seconds each.'),('Stand up every hour','Refill your water. Take a call standing. Any excuse works.'),('Set a reminder','A watch or phone nudge every 50 minutes. You won’t remember on your own.')],
  [ob('monitor',100,280,460,-3)+at(600,230,note('20-20-20','20 min · 20 ft · 20 sec',380),4),
   ob('hoodie',150,240,360,-5)+at(560,230,note('Shoulders','10 rolls back',360),4),
   ob('keyboard',90,380,520,-3)+at(600,220,note('Wrists','15 sec each side',360),4),
   ob('waterglass',180,250,200,-4)+ob('sneakers',460,380,400,5),
   ob('watch',160,260,320,-4)+at(560,240,notif('apple','Watch','Time to stand','every 50 min',420),4)])+
 [end('2 min','Small breaks. Fewer headaches by Friday.','MOVE')],
 '2-minute desk breaks that actually help: the 20-20-20 rule for your eyes, shoulder rolls, a wrist stretch, standing up every hour and a reminder every 50 minutes so you actually do it.'+T+'Reply MOVE and I’ll send a printable desk card.'+T+'#deskjob #officeworkout #wellbeing #wfh #posture',
 '2-minute desk breaks that actually help. Reply MOVE. #deskjob #officeworkout #wellbeing #wfh #posture',
 '2-minute desk breaks for people who sit all day','Desk break routine: 20-20-20 for eyes, shoulder rolls, wrist stretches, standing every hour and reminders.',
 'Carousel, 7 slides with a real monitor, smartwatch, glass of water, hoodie, keyboard and sneakers plus note cards. Breaks: the 20-20-20 rule; roll your shoulders; stretch your wrists; stand up every hour; set a reminder. End: reply MOVE.',
 U('2027-01-08','carousel-desk-breaks','object + UI step carousel','wellbeing','20-20-20, shoulder rolls, wrist stretch, stand hourly, reminder','Reply MOVE'))
