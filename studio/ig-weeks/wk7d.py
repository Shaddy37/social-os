C('2027-01-09','carousel-free-newsletter','Carousel: start a newsletter for free in one afternoon','object + UI step carousel',
 [cover('Start a newsletter<br>in one afternoon','Free to start. No website needed.',[ob('laptop',60,80,380,-4),ob('notebook',480,100,290,5),ob('latte',830,70,150,6)])]+
 car([('Pick one topic','Narrow beats broad. “Cheap travel in Europe” beats “travel”.'),('Pick a free platform','Substack is free to start and only takes a cut if you charge.'),('Name it in 5 minutes','Your name + the topic works. You can rename it later.'),('Write issue #1: 300 words','One useful idea, one example, one question at the end.'),('Send it to 10 people','Friends who’d care about the topic. Ask them to reply.'),('Pick a day and keep it','Weekly, same day. Consistency beats length.')],
  [ob('notebook',110,250,380,-5)+at(560,230,note('Topic','Cheap travel in Europe',400),4),
   ob('laptop',90,330,500,-3)+at(560,190,tile('substack',160),6),
   ob('laptop',90,330,500,-3)+at(560,190,note('Name','Alex’s Cheap Trips',400),4),
   ob('laptop',90,330,500,-3)+at(560,190,stat('Issue #1','300 words',None,380),4),
   ob('phone',140,240,300,-6)+at(470,220,notif('gmail','Gmail','“Loved it. Send me the next one.”','now',460),4),
   ob('planner',110,250,380,-5)+at(560,230,note('Every Tuesday','Issue goes out at 9 AM',400),4)])+
 [end('1 afternoon','Your own list of readers. No algorithm in the way.','LETTER')],
 'Start a newsletter for free in one afternoon: pick one narrow topic, pick a free platform (Substack is free to start), name it in 5 minutes, write a 300-word issue #1, send it to 10 people and pick one day a week.'+T+'Reply LETTER and I’ll send a template for issue #1.'+T+'#newsletter #substack #writing #creatoreconomy #sidehustle',
 'Start a newsletter for free in one afternoon. Reply LETTER. #newsletter #substack #writing #creatoreconomy #sidehustle',
 'Start a newsletter for free in one afternoon (6 steps)','Newsletter starter: one topic, a free platform like Substack, a quick name, a 300-word first issue, 10 readers and a weekly day.',
 'Carousel, 8 slides with a real laptop, notebook, iced latte, phone and planner plus a Substack icon and note cards. Steps: pick one topic; pick a free platform; name it in 5 minutes; write issue 1 in 300 words; send it to 10 people; pick a day and keep it. End: reply LETTER.',
 U('2027-01-09','carousel-free-newsletter','object + UI step carousel','knowledge','one topic, substack free, name, 300 words, 10 people, weekly day','Reply LETTER'))
C('2027-01-10','carousel-clean-laptop','Carousel: clean your laptop safely in 10 minutes','object step carousel',
 [cover('Clean your laptop<br>safely in 10 minutes','No damage. No sticky keys.',[ob('laptop',60,80,400,-4),ob('cloth',500,110,260,5),ob('keyboard',780,120,260,6)])]+
 car([('Power off and unplug','Never clean a laptop that’s on or charging.'),('Dry cloth on the screen first','A soft microfiber cloth. Gentle circles. No paper towels.'),('Never spray the laptop','Lightly dampen the cloth, never the device.'),('70% isopropyl for the outside','A lightly damp cloth or wipe on the keys and case. Not the screen coating.'),('Air between the keys','Hold it at an angle, short bursts of compressed air.'),('Let it dry fully','Two minutes before you open apps or plug in.')],
  [ob('laptop',90,330,500,-3)+at(560,190,toggle('Power',False,400),4),
   ob('laptop',80,330,480,-3)+ob('cloth',600,360,320,5),
   ob('cloth',140,280,380,-5)+at(560,230,note('Rule','Cloth damp, laptop dry',380),4),
   ob('keyboard',80,380,520,-3)+ob('cloth',620,300,280,5),
   ob('keyboard',80,380,520,-3)+at(600,220,note('Compressed air','Short bursts, at an angle',380),4),
   ob('laptop',90,330,500,-3)+at(560,190,stat('Dry time','2 min',None,360),4)])+
 [end('10 min','A laptop that looks new and still works.','CLEAN')],
 'Clean your laptop safely in 10 minutes: power off and unplug, dry microfiber cloth on the screen first, never spray the laptop, 70% isopropyl on a cloth for the keys and case, compressed air between the keys and let it dry fully.'+T+'Reply CLEAN and I’ll send the checklist.'+T+'#techtips #laptop #cleaningtips #macbook #wfh',
 'Clean your laptop safely in 10 minutes. Reply CLEAN. #techtips #laptop #cleaningtips #macbook #wfh',
 'How to clean your laptop safely in 10 minutes','Laptop cleaning: power off, dry cloth on the screen, never spray, 70% isopropyl on a cloth, compressed air and dry time.',
 'Carousel, 8 slides with a real laptop, grey microfiber cloth and keyboard plus note cards. Steps: power off and unplug; dry cloth on the screen first; never spray the laptop; 70% isopropyl for the outside; air between the keys; let it dry fully. End: reply CLEAN.',
 U('2027-01-10','carousel-clean-laptop','object step carousel','knowledge','power off, dry cloth screen, never spray, 70% isopropyl, compressed air, dry','Reply CLEAN'))
C('2027-01-11','carousel-faster-wifi','Carousel: 6 free ways to make your Wi-Fi faster','object + UI step carousel',
 [cover('6 free ways to make<br>your Wi-Fi faster','No new plan. No new router.',[ob('router',60,60,360,-4),ob('ethernet',480,120,260,5),ob('laptop',760,110,260,6)])]+
 car([('Move the router','Center of the home, up high, out in the open. Not in a cabinet.'),('Keep it away from metal and microwaves','They block and interfere with the signal.'),('Restart it once a month','Unplug for 30 seconds. It clears a lot of slowdowns.'),('Use 5 GHz near the router','Faster up close. 2.4 GHz reaches further but slower.'),('Update the firmware','Log in to the router app or page and install updates.'),('Use a cable for your desk','Ethernet beats Wi-Fi for calls and big uploads.')],
  [ob('router',140,240,400,-3)+at(600,230,note('Best spot','Center · high · open',380),4),
   ob('router',140,240,400,-3)+at(600,230,note('Avoid','Metal shelves · microwaves',380),4),
   ob('router',140,240,400,-3)+at(600,230,toggle('Router power',False,380),4),
   ob('router',140,240,400,-3)+at(600,230,note('Network','Home-5G',360),4),
   ob('router',140,240,400,-3)+at(600,230,notif('apple','Router app','Firmware update available','now',400),4),
   ob('laptop',90,330,480,-3)+ob('ethernet',600,320,340,5)])+
 [end('Free','Faster Wi-Fi without paying for a better plan.','WIFI')],
 '6 free ways to make your Wi-Fi faster: move the router to the center and up high, keep it away from metal and microwaves, restart it once a month, use 5 GHz near the router, update the firmware and use a cable for your desk.'+T+'Reply WIFI and I’ll send the checklist.'+T+'#wifi #techtips #internet #homeoffice #wfh',
 '6 free ways to make your Wi-Fi faster. Reply WIFI. #wifi #techtips #internet #homeoffice #wfh',
 '6 free ways to make your Wi-Fi faster','Faster Wi-Fi for free: router placement, avoid interference, monthly restart, 5 GHz up close, firmware updates and ethernet at the desk.',
 'Carousel, 8 slides with a real white Wi-Fi router, a blue ethernet cable and a laptop plus note cards. Steps: move the router; keep it away from metal and microwaves; restart it once a month; use 5 GHz near the router; update the firmware; use a cable for your desk. End: reply WIFI.',
 U('2027-01-11','carousel-faster-wifi','object + UI step carousel','knowledge','router placement, interference, restart, 5ghz, firmware, ethernet','Reply WIFI'))
C('2027-01-12','carousel-touch-typing','Carousel: learn touch typing in 10 minutes a day','object + UI step carousel',
 [cover('Learn touch typing<br>in 10 minutes a day','Free tools. 30 days. Type without looking.',[ob('keyboard',60,110,460,-4),ob('hourglass',560,80,190,5),ob('laptop',780,110,240,6)])]+
 car([('Learn the home row','Left hand on A S D F, right on J K L ;. The bumps on F and J are your anchors.'),('Never look down','Cover your hands with a cloth if you have to. Slow is fine.'),('Accuracy first, speed later','Speed comes from not fixing mistakes.'),('Use a free trainer','keybr.com and monkeytype.com are free and track your progress.'),('10 minutes, every day','Short and daily beats an hour on Sunday.')],
  [at(140,260,keys('A','S','D','F'),-3)+at(560,420,keys('J','K','L',';'),4),
   ob('keyboard',80,380,520,-3)+ob('cloth',620,280,280,5),
   ob('keyboard',80,380,520,-3)+at(600,220,stat('Accuracy','97%',None,360),4),
   ob('laptop',90,330,500,-3)+at(560,190,note('Free trainers','keybr.com · monkeytype.com',420),4),
   ob('hourglass',160,240,240,-4)+at(520,230,note('Daily','10 minutes · 30 days',380),4)])+
 [end('30 days','Type without looking. Save hours every month.','TYPE')],
 'Learn touch typing in 10 minutes a day: learn the home row (the bumps on F and J are your anchors), never look down, accuracy first and speed later, use a free trainer like keybr.com or monkeytype.com and practice 10 minutes every day.'+T+'Reply TYPE and I’ll send a 30-day plan.'+T+'#touchtyping #productivity #typing #skills #learnfree',
 'Learn touch typing in 10 minutes a day. Reply TYPE. #touchtyping #productivity #typing #skills #learnfree',
 'Learn touch typing in 10 minutes a day (free tools)','Touch typing plan: home row, no looking, accuracy first, free trainers keybr and monkeytype, 10 minutes daily.',
 'Carousel, 7 slides with a real keyboard, hourglass, laptop and microfiber cloth plus key caps and note cards. Steps: learn the home row; never look down; accuracy first; use a free trainer like keybr.com or monkeytype.com; 10 minutes every day. End: reply TYPE.',
 U('2027-01-12','carousel-touch-typing','object + UI step carousel','knowledge','home row, no looking, accuracy first, keybr monkeytype, 10 min daily','Reply TYPE'))
