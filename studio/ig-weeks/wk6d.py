C('2027-01-01','carousel-30-day-habit','Carousel: start a 30-day habit that actually sticks','object + UI step carousel',
 [cover('Start a 30-day habit<br>that actually sticks','5 rules that work better than motivation.',[ob('planner',60,70,320,-5),ob('runshoes',420,120,300,4),ob('waterglass',800,80,170,6)])]+
 car([('Make it tiny','2 minutes a day. One push-up. One page. Tiny beats perfect.'),('Stack it on something you already do','“After I make coffee, I read one page.”'),('Mark an X every day','A wall calendar and a pen. Don’t break the chain.'),('Never miss twice','Miss one day, fine. Never two in a row.'),('Make it easy to start','Shoes by the door. Book on the pillow. Remove one step.')],
  [ob('hourglass',140,220,240,-5)+at(470,230,note('Today','1 push-up',380),4),
   ob('mug',140,280,260,-5)+at(470,220,note('Habit stack','After coffee → 1 page',420),4),
   ob('planner',110,240,380,-5)+at(560,220,note('January','X X X X X X X',380),4),
   ob('planner',110,240,380,-5)+at(560,220,note('Rule','Never miss twice',380),4),
   ob('runshoes',120,320,400,-5)+ob('books',600,330,300,5)])+
 [end('30 days','Small enough to keep. Big enough to change you.','HABIT')],
 'Start a 30-day habit that actually sticks: make it tiny (2 minutes), stack it on something you already do, mark an X every day, never miss twice and make it easy to start.'+T+'Reply HABIT and I’ll send a printable 30-day tracker. Happy New Year.'+T+'#habits #newyear2027 #atomichabits #selfimprovement #consistency',
 'Start a 30-day habit that sticks. Reply HABIT. #habits #newyear2027 #atomichabits #selfimprovement #consistency',
 'Start a 30-day habit that actually sticks (5 rules)','Habit rules: make it tiny, stack it, mark an X daily, never miss twice and make it easy to start.',
 'Carousel, 7 slides with a real planner, running shoes, glass of water, hourglass, mug and books plus note cards. Rules: make it tiny; stack it on something you already do; mark an X every day; never miss twice; make it easy to start. End: reply HABIT.',
 U('2027-01-01','carousel-30-day-habit','object + UI step carousel','knowledge','tiny, habit stack, X chain, never miss twice, easy start','Reply HABIT'))
C('2027-01-02','carousel-5-meals-week','Carousel: 5 easy meals that cover a whole week','object step carousel',
 [cover('5 easy meals that<br>cover a whole week','Cook 3 times. Eat well for 7 days.',[ob('pot',60,80,300,-4),ob('board',400,120,330,3),ob('ricebowl',770,90,230,6)])]+
 car([('Veggie omelette','Eggs, spinach, peppers. 10 minutes. Breakfast or dinner.'),('One-pot pasta','Pasta, tomatoes, garlic, greens. One pot, 20 minutes, 3 meals.'),('Rice bowls','Cook a big batch of rice. Top with an egg and whatever vegetables you have.'),('Big salad','Greens, beans, a crunchy thing, a simple dressing. Lunch for two days.'),('Soup on Sunday','Onion, carrots, lentils, stock. Makes 4 bowls. Freezes well.')],
  [ob('omelette',140,240,520,-4),
   ob('pot',160,230,460,-4)+ob('board',600,420,360,5),
   ob('ricebowl',180,240,460,-3),
   ob('salad',180,240,460,-3),
   ob('pot',140,240,420,-4)+ob('board',560,380,400,5)])+
 [end('3 cooks','Less delivery. More money left at the end of the month.','MEALS')],
 '5 easy meals that cover a whole week: a veggie omelette, one-pot pasta, rice bowls, a big salad and a Sunday soup. Cook 3 times and eat well for 7 days.'+T+'Reply MEALS and I’ll send the shopping list.'+T+'#mealprep #easyrecipes #cookingathome #savemoney #healthyeating',
 '5 easy meals that cover a whole week. Reply MEALS. #mealprep #easyrecipes #cookingathome #savemoney #healthyeating',
 '5 easy meals that cover a whole week (meal prep for beginners)','Beginner meal prep: veggie omelette, one-pot pasta, rice bowls, big salad and Sunday soup.',
 'Carousel, 7 slides with real food and cookware cutouts: a cooking pot, a cutting board with vegetables, a rice bowl with a fried egg, an omelette in a pan and a salad. Meals: veggie omelette; one-pot pasta; rice bowls; big salad; soup on Sunday. End: reply MEALS.',
 U('2027-01-02','carousel-5-meals-week','object step carousel','knowledge','omelette, one-pot pasta, rice bowls, salad, sunday soup','Reply MEALS'))
C('2027-01-03','carousel-50-30-20','Carousel: make a budget in 15 minutes (the 50/30/20 rule)','object + UI step carousel',
 [cover('Make a budget<br>in 15 minutes','The 50/30/20 rule. No spreadsheet skills needed.',[ob('calculator',60,70,260,-6),ob('cash',380,110,300,4),ob('wallet',740,80,250,6)])]+
 car([('Start with take-home pay','What actually lands in your account, after tax.'),('50% for needs','Rent, bills, groceries, transport. The things you can’t skip.'),('30% for wants','Eating out, games, trips, the nice coffee. Guilt-free.'),('20% for savings and debt','Emergency fund first, then extra debt payments or investing.'),('Automate it on payday','Move the 20% the day you get paid. You can’t spend what you don’t see.'),('Check it once a month','15 minutes on the 1st. Adjust, don’t quit.')],
  [ob('phone',140,240,300,-6)+at(470,220,stat('Take-home pay','100%',None,400),4),
   ob('receipt',150,230,300,-6)+at(470,220,stat('Needs','50%',None,400),4),
   ob('latte',170,250,200,-6)+ob('controller',380,420,300,5)+at(640,220,stat('Wants','30%',None,340),4),
   ob('piggybank',140,260,360,-4)+at(560,220,stat('Savings','20%',None,380),4),
   ob('phone',140,240,300,-6)+at(470,220,notif('apple','Bank','Auto-transfer: 20% to savings','Payday',460),4),
   ob('calculator',150,250,300,-6)+at(520,230,note('1st of the month','15-minute check',400),4)])+
 [end('50/30/20','Needs, wants, future you.','BUDGET')],
 'Make a budget in 15 minutes with the 50/30/20 rule: start with take-home pay, 50% for needs, 30% for wants, 20% for savings and debt, automate it on payday and check it once a month.'+T+'Reply BUDGET and I’ll send a simple template.'+T+'#budgeting #503020 #personalfinance #moneytips #savingmoney',
 'Make a budget in 15 minutes: 50/30/20. Reply BUDGET. #budgeting #503020 #personalfinance #moneytips #savingmoney',
 'The 50/30/20 budget in 15 minutes (beginner guide)','50/30/20 budget: take-home pay, 50% needs, 30% wants, 20% savings and debt, automate on payday, check monthly.',
 'Carousel, 8 slides with a real calculator, cash, wallet, phone, receipt, iced latte, controller and piggy bank plus percentage cards. Steps: start with take-home pay; 50% for needs; 30% for wants; 20% for savings and debt; automate it on payday; check it once a month. End: reply BUDGET.',
 U('2027-01-03','carousel-50-30-20','object + UI step carousel','knowledge','take-home, 50 needs, 30 wants, 20 savings, automate, monthly check','Reply BUDGET'))
C('2027-01-04','carousel-better-meetings','Carousel: run a better meeting (or cancel it)','object + UI step carousel',
 [cover('Run a better meeting<br>(or cancel it)','6 rules for the first week back.',[ob('laptop',60,80,380,-4),ob('latte',480,80,150,5),ob('hourglass',720,70,220,6)])]+
 car([('Ask: could this be a message?','If nobody needs to talk back, send it in writing.'),('No agenda, no meeting','Three bullets in the invite. If you can’t write them, cancel.'),('25 minutes, not 30','Google Calendar has “speedy meetings” built in. Use the 5 minutes.'),('One owner','One person runs it and ends it on time.'),('Write the decisions down','Who does what by when. In the chat, before people leave.'),('End early on purpose','Done in 15? End in 15. Nobody has ever complained.')],
  [ob('laptop',90,330,500,-3)+at(540,200,notif('slack','Slack','“Sharing the update here instead”','now',440),4),
   ob('laptop',90,330,500,-3)+at(560,190,note('Agenda','1. Goal 2. Options 3. Decide',400),4),
   ob('hourglass',150,240,260,-4)+at(520,230,note('Speedy meetings','30 → 25 min',400),4),
   ob('watch',160,260,320,-4)+at(560,240,note('Owner','Sam · ends at :25',360),4),
   ob('notebook',110,250,380,-5)+at(560,230,note('Decisions','Ali · landing page · Fri',400),4),
   ob('alarmclock',150,260,320,-4)+at(560,240,stat('Meeting','15 min',None,360),4)])+
 [end('25 min','Shorter meetings. More real work.','MEET')],
 'Run a better meeting or cancel it: ask if it could be a message, no agenda no meeting, 25 minutes not 30 (Google Calendar has speedy meetings), one owner, write the decisions down and end early on purpose.'+T+'Reply MEET and I’ll send an agenda template.'+T+'#meetings #productivity #remotework #leadership #worksmarter',
 'Run a better meeting (or cancel it). Reply MEET. #meetings #productivity #remotework #leadership #worksmarter',
 'Run a better meeting or cancel it: 6 rules','Better meetings: message test, agenda first, 25 minutes, one owner, written decisions and ending early.',
 'Carousel, 8 slides with a real laptop, iced latte, hourglass, smartwatch, notebook and alarm clock plus Slack and note cards. Rules: could this be a message; no agenda no meeting; 25 minutes not 30; one owner; write the decisions down; end early on purpose. End: reply MEET.',
 U('2027-01-04','carousel-better-meetings','object + UI step carousel','knowledge','message test, agenda, 25 min speedy, owner, decisions, end early','Reply MEET'))
