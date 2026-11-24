C('2026-12-29','carousel-cv-30-min','Carousel: update your CV in 30 minutes before January','object + UI step carousel',
 [cover('Update your CV<br>in 30 minutes','Do it before January, when everyone else starts applying.',[ob('laptop',60,80,380,-4),ob('notebook',480,100,290,5),ob('latte',830,70,150,6)])]+
 car([('Lead with results, not duties','“Cut support tickets by a third”, not “handled support tickets”. Use your real numbers.'),('Cut it to one page','Recruiters skim. Old jobs get one line each.'),('Use the words from the job post','If they say “project management”, you say “project management”.'),('Add one link that proves it','A portfolio, GitHub or a live project. One link, not five.'),('Name the file properly','firstname-lastname-cv.pdf. Not “final_v3_NEW.pdf”.'),('Ask one person to read it','Fresh eyes catch the typo you’ve read 40 times.')],
  [ob('laptop',90,330,500,-3)+at(560,190,note('Before → After','“Handled tickets” → “Cut tickets by a third”',420),4),
   ob('notebook',110,250,380,-5)+at(560,230,stat('Pages','1',None,360),4),
   ob('laptop',90,330,500,-3)+at(560,190,note('Job post','“project management”',420),4),
   ob('laptop',90,330,500,-3)+at(520,190,tile('github',150),6)+at(700,260,deploy('my-portfolio','Ready',320),4),
   ob('laptop',90,330,500,-3)+at(560,200,note('File name','firstname-lastname-cv.pdf',420),4),
   ob('phone',140,240,280,-6)+at(470,220,notif('whatsapp','WhatsApp','“Can you read my CV? 2 min”','now',460),4)])+
 [end('30 min','A CV that gets read, not skimmed past.','CV')],
 'Update your CV in 30 minutes before January: lead with results not duties, cut it to one page, use the words from the job post, add one link that proves it, name the file properly and ask one person to read it.'+T+'Reply CV and I’ll send my one-page template.'+T+'#cvtips #resume #jobsearch #careeradvice #newjob',
 'Update your CV in 30 minutes before January. Reply CV. #cvtips #resume #jobsearch #careeradvice #newjob',
 'Update your CV in 30 minutes: 6 fixes before January','CV checklist: results not duties, one page, job post keywords, one proof link, a proper file name and a second reader.',
 'Carousel, 8 slides with a real laptop, notebook, iced latte and phone plus note and app cards. Steps: lead with results not duties; cut it to one page; use the words from the job post; add one link that proves it; name the file properly; ask one person to read it. End: reply CV.',
 U('2026-12-29','carousel-cv-30-min','object + UI step carousel','knowledge','results not duties, one page, job post words, one link, file name, second reader','Reply CV'))
C('2026-12-30','carousel-phone-focus-2027','Carousel: set up your phone for focus in 2027','object + UI step carousel',
 [cover('Set up your phone<br>for focus in 2027','iPhone and Android both have this built in. Free.',[ob('phone',80,60,260,-10),ob('airpods',400,110,240,4),ob('alarmclock',730,70,250,6)])]+
 car([('Make a Work focus','iPhone: Focus. Android: Digital Wellbeing, Focus mode. Pick the apps that can reach you.'),('Allow people, not apps','Let your 5 most important people through. Everyone else waits.'),('Give it its own home screen','iPhone lets each Focus show its own page. Work apps only.'),('Set app limits','Screen Time on iPhone, app timers on Android. 30 minutes for the apps that eat your day.'),('Turn on Bedtime','Sleep focus or Bedtime mode at the same time every night.'),('Bundle notifications','iPhone’s Scheduled Summary sends the non-urgent ones twice a day.')],
  [ob('phone',140,240,300,-6)+at(470,220,toggle('Work focus',True,420),4),
   ob('phone',140,240,300,-6)+at(470,200,note('Allowed','5 people · calls only',420),4),
   ob('phone',140,240,300,-6)+''.join(at(520+(i%2)*190,190+(i//2)*190,tile(t,150),[-5,4,-3,5][i]) for i,t in enumerate(['gmail','slack','notion','googledrive'])),
   ob('phone',140,240,300,-6)+at(470,220,screentime('30m','App limit · Social',420),4),
   ob('phone',140,240,300,-6)+ob('sleepmask',520,330,400,5),
   ob('phone',140,240,300,-6)+at(470,220,note('Scheduled Summary','8:00 AM · 6:00 PM',420),4)])+
 [end('15 min','A phone that works for you, not the other way around.','FOCUS')],
 'Set up your phone for focus in 2027 (free, built in): make a Work focus, allow people not apps, give it its own home screen, set app limits, turn on Bedtime and bundle notifications with Scheduled Summary.'+T+'Reply FOCUS and I’ll send the exact settings for iPhone and Android.'+T+'#iphonetips #androidtips #focus #digitalwellbeing #productivity',
 'Set up your phone for focus in 2027. Reply FOCUS. #iphonetips #androidtips #focus #digitalwellbeing #productivity',
 'Set up your phone for focus in 2027 (iPhone and Android)','Phone focus setup: Work focus, allowed people, a focus home screen, app limits, Bedtime and Scheduled Summary.',
 'Carousel, 8 slides with a real phone, AirPods, alarm clock and sleep mask plus settings cards. Steps: make a Work focus; allow people not apps; give it its own home screen; set app limits; turn on Bedtime; bundle notifications. End: reply FOCUS.',
 U('2026-12-30','carousel-phone-focus-2027','object + UI step carousel','knowledge','work focus, allowed people, focus home screen, app limits, bedtime, scheduled summary','Reply FOCUS'))
C('2026-12-31','carousel-5-minute-year-end','Carousel: 5-minute tasks to finish 2026','object + UI step carousel',
 [cover('5-minute tasks<br>to finish 2026','Do them today. Thank yourself on January 2nd.',[ob('hourglass',80,60,220,-6),ob('notebook',360,110,300,4),ob('candle',740,80,200,5)])]+
 car([('Back up your phone','Plug it in, let it back up overnight. A year of photos, safe.'),('Write 3 wins','Three things that went right. You’ll want them in March.'),('Cancel one subscription','The one you didn’t open in December.'),('Clear your desktop','Make one folder called 2026. Drag everything in. Done.'),('Set up January 1st','Water by the bed, alarm at a kind time, one easy plan.')],
  [ob('phone',140,240,300,-6)+ob('powerbank',540,330,340,5),
   ob('notebook',110,250,380,-5)+at(560,230,note('3 wins','1. … 2. … 3. …',380),4),
   ob('card',110,300,400,-6)+at(560,210,notif('apple','App Store','Subscription canceled','now',420),4),
   ob('laptop',90,330,500,-3)+at(560,190,note('Desktop','1 folder: 2026',400),4),
   ob('waterglass',150,260,200,-4)+ob('alarmclock',480,280,330,5)])+
 [end('25 min','A clean start without a big plan.','2027')],
 '5-minute tasks to finish 2026: back up your phone, write 3 wins, cancel one subscription, clear your desktop into one 2026 folder and set up January 1st with water by the bed and a kind alarm.'+T+'Reply 2027 and I’ll send the checklist. Happy New Year’s Eve.'+T+'#newyearseve #productivity #freshstart #2027 #lifehacks',
 '5-minute tasks to finish 2026. Reply 2027. #newyearseve #productivity #2027 #lifehacks #reset',
 '5-minute tasks to finish 2026 before midnight','Five quick year-end tasks: phone backup, 3 wins, cancel a subscription, clear the desktop and set up January 1st.',
 'Carousel, 7 slides with a real hourglass, notebook, candle, phone, power bank, black card, laptop, glass of water and alarm clock plus cards. Tasks: back up your phone; write 3 wins; cancel one subscription; clear your desktop; set up January 1st. End: reply 2027.',
 U('2026-12-31','carousel-5-minute-year-end','object + UI step carousel','knowledge','phone backup, 3 wins, cancel sub, desktop folder, set up jan 1','Reply 2027'))
