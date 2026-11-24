C('2026-12-18','carousel-fake-reviews','Carousel: spot fake reviews before you buy (6 signs)','review UI step carousel',
 [cover('Spot fake reviews<br>before you buy','6 signs. Save money this Christmas.',[ob('phone',60,60,230,-10),at(330,90,rev(5,'Best product ever!!','Amazing amazing amazing. Must buy.','1 review',520),4),ob('magnifier',780,330,240,8)])]+
 car([('Lots of 5 stars in one week','A burst of perfect reviews on the same few days is a red flag.'),('Vague words, no details','“Amazing! Best ever!” says nothing. Real buyers mention size, setup, problems.'),('The reviewer has 1 review','Tap the name. One review ever, or 40 reviews in one day, is suspicious.'),('The brand name, again and again','Real people don’t repeat the full product name 5 times.'),('Stars don’t match the words','5 stars with “it broke after 2 days” means the stars are fake or a mistake.'),('Read the 3-star reviews','They’re the most honest. Real pros and real cons.')],
  [at(100,200,rev(5,'Jen','Love it!','Dec 2',420),-3)+at(560,230,rev(5,'Mark','Perfect!!','Dec 2',420),4)+at(320,440,rev(5,'Lee','Best ever','Dec 3',420),-2),
   at(110,220,rev(5,'Anonymous','Amazing! Best product ever! Must buy!','',600),-2)+ob('magnifier',720,420,260,8),
   ob('phone',120,180,300,-8)+at(460,250,rev(5,'User8821','Great!!!','1 review · joined today',500),3),
   at(110,220,rev(5,'Sam','The UltraMax Pro 3000 is the best. I love my UltraMax Pro 3000.','',640),-2)+ob('receipt',760,400,220,6),
   at(110,220,rev(5,'Kim','It broke after 2 days.','',560),-2)+ob('trash',700,380,280,6),
   at(110,220,rev(3,'Dana','Good sound, but the battery lasts 4 hours, not 10.','',640),-2)+ob('headphones',640,460,340,5)])+
 [end('3 stars','The most honest reviews you’ll read.','REVIEWS')],
 'Spot fake reviews before you buy: lots of 5 stars in one week, vague words with no details, a reviewer with just 1 review, the brand name repeated again and again, stars that don’t match the words. And read the 3-star reviews first.'+T+'Reply REVIEWS and I’ll send the 30-second checklist.'+T+'#shoppingtips #onlineshopping #fakereviews #consumertips #christmasshopping',
 'Spot fake reviews before you buy: 6 signs. Reply REVIEWS. #shoppingtips #onlineshopping #fakereviews #consumertips #christmasshopping',
 'How to spot fake reviews before you buy (6 signs)','Fake review warning signs: review bursts, vague praise, one-review accounts, repeated brand names, mismatched stars and why 3-star reviews are best.',
 'Carousel, 8 slides with star review cards and real objects. Signs: lots of 5 stars in one week; vague words, no details; the reviewer has 1 review; the brand name again and again; stars don’t match the words; read the 3-star reviews. End: reply REVIEWS.',
 U('2026-12-18','carousel-fake-reviews','review UI step carousel','knowledge','review burst, vague words, 1 review account, brand name repeated, stars mismatch, read 3 star','Reply REVIEWS'))
C('2026-12-19','carousel-travel-tech','Carousel: holiday travel tech checklist','object + UI step carousel',
 [cover('Holiday travel<br>tech checklist','6 things to do before you leave for the airport.',[ob('passport',70,60,210,-6),ob('powerbank',400,90,300,5),ob('airpods',740,60,220,6),ob('phone',580,300,170,-8)])]+
 car([('Power bank in your carry-on','Airlines don’t allow spare lithium batteries in checked bags. Keep it with you.'),('Download maps offline','Google Maps lets you save an area to use without signal.'),('Download shows and music','Most streaming apps let you download for the flight. Do it on home Wi-Fi.'),('Back up your photos first','Losing a phone abroad is bad. Losing 3 years of photos is worse.'),('Get a travel eSIM','Buy it before you fly if your phone supports eSIM. Data works when you land.'),('Charger cable in your pocket','Not in the suitcase. Your phone will be at 1% at the gate.')],
  [ob('powerbank',100,220,420,-5)+ob('passport',620,180,220,6)+at(540,520,note('Carry-on','Power bank ✓',360),-3),
   ob('phone',120,180,300,-8)+at(460,260,toggle('Offline maps',True,500),3)+ob('map',520,450,380,5),
   ob('phone',120,180,300,-8)+''.join(at(480+i*180,260,tile(t,150),[-5,4,-3][i]) for i,t in enumerate(['netflix','spotify','youtube']))+at(480,470,toggle('Download on Wi-Fi',True,480),-2),
   ob('phone',120,180,300,-8)+at(460,250,notif('googledrive','Photos','Backup complete · 12,480 photos','now',500),3),
   ob('phone',120,180,300,-8)+at(460,260,toggle('Travel eSIM',True,480),3)+ob('passport',620,430,190,-5),
   ob('usbstick',110,220,360,-5)+ob('phone',560,200,200,8)+at(520,520,stat('Battery','1%','',360),-3)])+
 [end('6 checks','10 minutes before you leave.','TRAVEL')],
 'Holiday travel tech checklist: power bank in your carry-on (spare lithium batteries aren’t allowed in checked bags), download maps offline, download shows and music on home Wi-Fi, back up your photos first, get a travel eSIM and keep a charger cable in your pocket.'+T+'Reply TRAVEL and I’ll send the printable checklist.'+T+'#traveltips #travelhacks #holidaytravel #techtips #packingtips',
 'Holiday travel tech checklist: 6 things before the airport. Reply TRAVEL. #traveltips #travelhacks #holidaytravel #techtips #packingtips',
 'Holiday travel tech checklist (6 things before you fly)','Travel tech checklist: power bank in carry-on, offline maps, downloaded shows, photo backup, travel eSIM and a charger cable in your pocket.',
 'Carousel, 8 slides with a real passport, power bank, phone, AirPods and USB-C hub. Steps: power bank in your carry-on; download maps offline; download shows and music; back up your photos first; get a travel eSIM; charger cable in your pocket. End: reply TRAVEL.',
 U('2026-12-19','carousel-travel-tech','object + UI step carousel','knowledge','power bank carry-on, offline maps, downloads, photo backup, esim, charger pocket','Reply TRAVEL'))
C('2026-12-20','carousel-say-no','Carousel: how to say no without feeling bad (5 scripts)','chat UI step carousel',
 [cover('How to say no without<br>feeling bad','5 scripts you can copy today.',[ob('phone',60,60,230,-10),at(330,100,chat([('ai','Can you help with one more thing before the holidays?'),('me','…')],560),4)])]+
 car([('The honest no','“I can’t take this on right now. I don’t want to do it badly.”'),('The pause','“Let me check what I have this week and get back to you tomorrow.”'),('The kind no','“Not this time, but thank you for thinking of me.”'),('The trade','“I can’t do all of it, but I can do the first part by Friday.”'),('The calendar no','“My plate is full until January. Can we look at it then?”')],
  [at(110,220,chat([('ai','Can you build the new page?'),('me','I can’t take this on right now. I don’t want to do it badly.')],720),-2)+ob('mug',760,560,180,5),
   at(110,220,chat([('ai','Can you join the project?'),('me','Let me check my week and get back to you tomorrow.')],720),-2)+ob('planner',740,540,220,5),
   at(110,220,chat([('ai','Party on Saturday?'),('me','Not this time, but thank you for thinking of me.')],720),-2)+ob('giftbox',740,520,240,5),
   at(110,220,chat([('ai','Can you do the whole report?'),('me','I can do the first part by Friday.')],700),-2)+ob('notebook',700,520,280,5),
   at(110,220,chat([('ai','Can we start next week?'),('me','My plate is full until January. Can we look at it then?')],720),-2)+ob('alarmclock',740,530,240,5)])+
 [end('No.','Is a full sentence. These just make it kinder.','NO')],
 'How to say no without feeling bad, 5 scripts: the honest no, the pause, the kind no, the trade and the calendar no. Copy them before the holiday requests start.'+T+'Reply NO and I’ll send 10 more scripts.'+T+'#boundaries #sayno #communication #mentalhealth #worklife',
 'How to say no without feeling bad: 5 scripts. Reply NO. #boundaries #sayno #communication #mentalhealth #worklife',
 'How to say no without feeling bad (5 scripts)','Five copy-ready scripts to say no: the honest no, the pause, the kind no, the trade and the calendar no.',
 'Carousel, 7 slides with chat bubbles and real objects. Scripts: the honest no; the pause; the kind no; the trade; the calendar no. End: No is a full sentence, reply NO.',
 U('2026-12-20','carousel-say-no','chat UI step carousel','knowledge','honest no, pause, kind no, trade, calendar no','Reply NO'))
C('2026-12-21','carousel-darkest-weeks','Carousel: 5 ways to get through the darkest weeks','object + UI step carousel',
 [cover('5 ways to get through<br>the darkest weeks','Shortest day today. Here’s what helps.',[ob('candle',60,90,240,0),ob('desklamp',340,40,300,0),ob('sneakers',680,120,340,-4)])]+
 car([('Morning light first','Go outside in the first hour you’re up, even when it’s cloudy.'),('Walk at lunch','The middle of the day has the most light. Use it.'),('Warm lights at night','Lamps and candles instead of bright ceiling lights after sunset.'),('Keep your sleep times','Same bedtime and wake time, even on holidays. Your mood follows your clock.'),('Call one friend a week','Winter isolates people. One call a week is enough to feel connected.')],
  [ob('sneakers',100,260,460,-4)+ob('mug',620,200,240,5)+at(560,500,note('7:30 AM','10 minutes outside',380),-3),
   ob('sneakers',90,250,420,-4)+ob('salad',580,230,360,5),
   ob('candle',150,220,300,0)+ob('desklamp',560,140,380,0),
   ob('alarmclock',110,220,340,-5)+ob('sleepmask',520,230,420,4),
   ob('phone',140,180,300,-8)+at(480,260,notif('whatsapp','WhatsApp','“Call this weekend?”','now',500),3)])+
 [end('Light','Brighter days start tomorrow.','WINTER')],
 '5 ways to get through the darkest weeks of winter: morning light first, a walk at lunch, warm lights at night, keep your sleep times and call one friend a week. Today is the shortest day, brighter days start tomorrow.'+T+'Reply WINTER and I’ll send my winter routine.'+T+'#winter #wintersolstice #mentalhealth #selfcare #wellness',
 '5 ways to get through the darkest weeks: light, walks, warm lamps, sleep times, friends. Reply WINTER. #winter #wintersolstice #mentalhealth #selfcare #wellness',
 '5 ways to get through the darkest weeks of winter','Winter wellbeing tips: morning light, lunch walks, warm evening light, steady sleep and a weekly call with a friend.',
 'Carousel, 7 slides with a real candle, desk lamp, sneakers, alarm clock and phone. Steps: morning light first; walk at lunch; warm lights at night; keep your sleep times; call one friend a week. End: reply WINTER.',
 U('2026-12-21','carousel-darkest-weeks','object + UI step carousel','wellbeing','morning light, lunch walk, warm lights, sleep times, call a friend','Reply WINTER'))
