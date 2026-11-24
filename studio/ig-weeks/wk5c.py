C('2026-12-22','carousel-1-3-12-goals','Carousel: set goals you’ll actually keep (the 1-3-12 method)','object + UI step carousel',
 [cover('Set goals you’ll<br>actually keep','The 1-3-12 method. 20 minutes, once a year.',[ob('planner',60,70,320,-5),ob('notebook',420,110,330,6),ob('mug',800,90,180,4)])]+
 car([('1 word for the year','Focus. Health. Ship. One word to check every decision against.'),('3 goals, not 12','More goals means less of each. Pick 3 that fit your word.'),('12 monthly checkpoints','Split each goal into one thing per month you can tick off.'),('Put them in the calendar','The 1st of every month: a 15-minute check-in with yourself.'),('Allow a bad month','Missed one? Skip it and do next month’s. Don’t restart the whole year.')],
  [ob('notebook',110,180,500,-5)+at(600,320,note('2027','FOCUS',380),5),
   ob('planner',100,190,400,-5)+at(560,250,note('3 goals','1. Health<br>2. The app<br>3. Savings',400),4),
   ob('notebook',100,180,480,-5)+at(560,230,note('The app','Jan: landing page<br>Feb: 10 users<br>Mar: first $1',420),4),
   at(90,220,notif('googlecalendar','Calendar','1st of the month · Goal check-in','monthly',620),-2)+ob('planner',700,450,260,6),
   ob('trash',120,230,320,-4)+at(500,240,note('March','Missed. Skip it.<br>April: back on.',420),4)])+
 [end('1-3-12','One word. Three goals. Twelve checkpoints.','GOALS')],
 'Set goals you’ll actually keep with the 1-3-12 method: 1 word for the year, 3 goals not 12, 12 monthly checkpoints, a calendar check-in on the 1st and permission to have a bad month.'+T+'Reply GOALS and I’ll send the 1-3-12 template.'+T+'#goals2027 #goalsetting #newyear #planning #productivity',
 'Set goals you’ll actually keep: the 1-3-12 method. Reply GOALS. #goals2027 #goalsetting #newyear #planning #productivity',
 'Set goals you’ll actually keep: the 1-3-12 method','Goal-setting method: one word, three goals, twelve monthly checkpoints, a monthly calendar check-in and room for a bad month.',
 'Carousel, 7 slides with a real planner, notebook and calendar cards. Steps: 1 word for the year; 3 goals, not 12; 12 monthly checkpoints; put them in the calendar; allow a bad month. End: 1-3-12, reply GOALS.',
 U('2026-12-22','carousel-1-3-12-goals','object + UI step carousel','knowledge','1 word, 3 goals, 12 monthly checkpoints, calendar 1st, bad month ok','Reply GOALS'))
C('2026-12-23','carousel-ai-christmas-dinner','Carousel: use AI to plan Christmas dinner without stress','chat UI step carousel',
 [cover('Use AI to plan Christmas<br>dinner without stress','5 prompts. ChatGPT, Claude or Gemini.',[ob('salad',60,70,330,-5),ob('candle',430,60,180,0),ob('giftbox',660,100,260,6),TL(['openai','claude','googlegemini'],380,420)])]+
 car([('Plan the menu','“Plan a Christmas dinner for 8. One vegetarian, one gluten-free. Nothing too hard.”'),('Work backward from dinner time','“We eat at 7 PM. Give me a cooking timeline starting in the morning.”'),('Get one shopping list','“Turn the menu into one shopping list grouped by store section.”'),('Scale any recipe','“This recipe serves 4. Rewrite it for 9 in grams.”'),('Plan the leftovers','“Give me 3 easy meals for December 26 using these leftovers.”')],
  [at(110,220,chat([('me','Plan a Christmas dinner for 8. One vegetarian, one gluten-free.'),('ai','Starter: roasted soup. Main: …')],720),-2)+ob('salad',740,540,240,5),
   at(110,220,chat([('me','We eat at 7 PM. Give me a timeline.'),('ai','10:00 prep dessert · 14:00 oven on · …')],700),-2)+ob('alarmclock',740,520,240,5),
   at(110,220,chat([('me','One shopping list, grouped by section.'),('ai','Produce: … Dairy: … Bakery: …')],700),-2)+ob('receipt',760,500,220,6),
   at(110,220,chat([('me','This serves 4. Rewrite it for 9, in grams.')],700),-2)+ob('calculator',700,440,280,6),
   at(110,220,chat([('me','3 easy meals for Dec 26 from these leftovers.'),('ai','1. Roast sandwich · 2. Soup · 3. Hash')],720),-2)+ob('pizza',740,520,220,5)])+
 [end('5 prompts','Less stress. More time at the table.','DINNER')],
 'Use AI to plan Christmas dinner without stress, 5 prompts for ChatGPT, Claude or Gemini: plan the menu for your guests, work backward from dinner time, get one shopping list by store section, scale any recipe and plan the leftovers.'+T+'Reply DINNER and I’ll send all 5 prompts to copy.'+T+'#christmasdinner #christmas #aitools #mealplanning #chatgpt',
 'Use AI to plan Christmas dinner: 5 prompts. Reply DINNER. #christmasdinner #christmas #aitools #mealplanning #chatgpt',
 'Use AI to plan Christmas dinner without stress (5 prompts)','Five AI prompts for Christmas dinner: menu with dietary needs, cooking timeline, grouped shopping list, recipe scaling and leftover meals.',
 'Carousel, 7 slides with chat bubbles and real objects. Prompts: plan the menu; work backward from dinner time; get one shopping list; scale any recipe; plan the leftovers. End: reply DINNER.',
 U('2026-12-23','carousel-ai-christmas-dinner','chat UI step carousel','knowledge','menu for 8 dietary, timeline from 7pm, shopping list by section, scale recipe, leftovers','Reply DINNER'))
C('2026-12-24','carousel-phone-family-photos','Carousel: take better family photos with your phone','object + UI step carousel',
 [cover('Take better family photos<br>with your phone','6 settings and habits. No new camera needed.',[ob('phone',60,60,240,-10),ob('candle',360,90,180,0),ob('giftbox',580,60,260,5),ob('desklamp',860,80,170,0)])]+
 car([('Clean the lens','Your pocket leaves a film on it. Wipe it with your shirt before every photo.'),('Turn on the grid','Settings, Camera, Grid. Put faces on the top lines, not the center.'),('Tap and hold to lock focus','It locks focus and brightness, so the photo stops jumping around.'),('Shoot near a window','Soft daylight from the side beats any ceiling light.'),('Hold the shutter for kids','Burst mode takes many photos at once. One of them will have open eyes.'),('Portrait mode for faces','It blurs the messy background so people stand out.')],
  [ob('phone',140,180,320,-8)+ob('hoodie',540,240,380,5),
   ob('phone',140,180,320,-8)+at(500,260,toggle('Grid',True,440),3),
   ob('phone',140,180,320,-8)+at(500,260,note('AE/AF lock','Tap and hold on the face.',420),4),
   ob('desklamp',120,160,360,0)+ob('phone',560,240,300,8),
   ob('phone',140,180,320,-8)+at(500,260,stat('Burst','24 photos','',400),3),
   ob('phone',140,180,320,-8)+at(500,260,toggle('Portrait mode',True,460),3)+ob('candle',640,470,200,0)])+
 [end('6 tips','Better photos tonight with the phone you have.','PHOTO')],
 'Take better family photos with your phone: clean the lens, turn on the grid, tap and hold to lock focus, shoot near a window, hold the shutter for burst photos of kids and use portrait mode for faces.'+T+'Reply PHOTO and I’ll send the full checklist for tonight.'+T+'#phonephotography #photographytips #christmas #family #iphonephotography',
 'Take better family photos with your phone: 6 tips. Reply PHOTO. #phonephotography #photographytips #christmas #family #iphonephotography',
 'Take better family photos with your phone (6 tips)','Phone photo tips: clean the lens, grid, focus lock, window light, burst mode and portrait mode.',
 'Carousel, 8 slides with a real phone, lamp, candle and camera setting cards. Tips: clean the lens; turn on the grid; tap and hold to lock focus; shoot near a window; hold the shutter for kids; portrait mode for faces. End: reply PHOTO.',
 U('2026-12-24','carousel-phone-family-photos','object + UI step carousel','knowledge','clean lens, grid, ae af lock, window light, burst, portrait mode','Reply PHOTO'))
C('2026-12-25','carousel-phone-free-christmas','Carousel: how to have a phone-free Christmas','object + UI step carousel',
 [cover('How to have a<br>phone-free Christmas','5 rules the whole family can follow.',[ob('phone',60,60,230,-10),ob('giftbox',340,90,280,5),ob('candle',680,90,200,0),ob('mug',870,170,140,6)])]+
 car([('A basket by the door','Everyone’s phone goes in when they arrive. Including yours.'),('One camera for photos','Pick one phone as the family camera. The rest stay in the basket.'),('Notifications off for 24 hours','Do Not Disturb with calls from favorites only.'),('One check at 6 PM','10 minutes to reply to wishes. Then back in the basket.'),('Play something together','Cards, a board game, a walk. Boredom is where the good talks start.')],
  [ob('phone',150,200,260,-10)+ob('phone',420,230,240,8)+ob('blanket',580,380,380,-3),
   ob('phone',140,180,320,-8)+at(500,260,note('Family camera','Only this one.',380),4),
   ob('phone',140,180,320,-8)+at(500,260,toggle('Do Not Disturb',True,460),3),
   ob('alarmclock',110,200,320,-5)+at(500,260,notif('whatsapp','WhatsApp','47 Christmas wishes','6:00 PM',500),3),
   ob('mug',120,220,260,-4)+ob('giftbox',420,200,300,5)+ob('candle',760,260,200,0)])+
 [end('Present','Is the best present. Merry Christmas.','FAMILY')],
 'How to have a phone-free Christmas: a basket by the door for phones, one camera for photos, notifications off for 24 hours, one check at 6 PM and something to play together.'+T+'Merry Christmas. Reply FAMILY and I’ll send the printable basket sign.'+T+'#phonefree #christmas #digitaldetox #family #merrychristmas',
 'How to have a phone-free Christmas: 5 rules. Reply FAMILY. #phonefree #christmas #digitaldetox #family #merrychristmas',
 'How to have a phone-free Christmas (5 family rules)','Phone-free Christmas rules: a phone basket, one family camera, Do Not Disturb, one 6 PM check and playing together.',
 'Carousel, 7 slides with real phones, gift box, candle, mug and blanket. Rules: a basket by the door; one camera for photos; notifications off for 24 hours; one check at 6 PM; play something together. End: present is the best present, reply FAMILY.',
 U('2026-12-25','carousel-phone-free-christmas','object + UI step carousel','wellbeing','phone basket, one camera, dnd 24h, one check 6pm, play together','Reply FAMILY'))
C('2026-12-26','carousel-new-laptop-setup','Carousel: got a new laptop? Do these 7 things first','object + UI step carousel',
 [cover('Got a new laptop?<br>Do these 7 things first','30 minutes now saves hours later.',[ob('laptop',50,70,460,-4),ob('giftbox',560,60,260,5),ob('mug',860,160,150,6)])]+
 car([('Install every update','Before anything else. New laptops ship weeks behind.'),('Set up a password manager','Bitwarden has a free plan. Stop reusing passwords on day one.'),('Turn on backups','Time Machine on Mac, File History on Windows, or a cloud backup.'),('Turn on Find My','Find My Mac or Find My Device on Windows. Takes 1 minute.'),('Remove what came preinstalled','Trial antivirus, games, toolbars. Uninstall what you didn’t choose.'),('Install only 5 apps','Browser, notes, chat, music, one work app. Add the rest when you need them.'),('Learn 3 shortcuts','Search, switch apps, screenshot. You’ll use them 50 times a day.')],
  [ob('laptop',90,320,520,-3)+at(520,190,notif('apple','Software Update','Update ready to install','now',460),4),
   at(110,210,note('Password manager','One strong main password',420),-3)+ob('padlock',600,230,340,5),
   ob('laptop',90,320,520,-3)+at(520,190,toggle('Backups',True,440),4),
   ob('laptop',90,320,520,-3)+at(520,190,toggle('Find My',True,440),4),
   ob('trash',120,230,340,-4)+ob('laptop',500,300,460,4),
   ob('laptop',90,320,520,-3)+''.join(at(560+(i%2)*190,170+(i//2)*190,tile(t,150),[-5,4,-3,5][i]) for i,t in enumerate(['googlechrome','notion','slack','spotify'])),
   at(160,250,keys('Cmd','Space'),-3)+ob('keyboard',420,430,520,4)])+
 [end('30 min','A new laptop that stays fast and safe.','SETUP')],
 'Got a new laptop? Do these 7 things first: install every update, set up a password manager (Bitwarden has a free plan), turn on backups, turn on Find My, remove preinstalled apps, install only 5 apps and learn 3 shortcuts.'+T+'Reply SETUP and I’ll send the full setup checklist.'+T+'#newlaptop #techtips #macbook #windows #cybersecurity',
 'Got a new laptop? 7 things to do first. Reply SETUP. #newlaptop #techtips #macbook #windows #cybersecurity',
 'New laptop setup checklist: 7 things to do first','New laptop checklist: updates, password manager, backups, Find My, remove preinstalled apps, only 5 apps and 3 shortcuts.',
 'Carousel, 9 slides with a real laptop, padlock, trash can, keyboard and settings cards. Steps: install every update; set up a password manager; turn on backups; turn on Find My; remove what came preinstalled; install only 5 apps; learn 3 shortcuts. End: reply SETUP.',
 U('2026-12-26','carousel-new-laptop-setup','object + UI step carousel','knowledge','updates, password manager bitwarden, backups, find my, remove bloat, 5 apps, 3 shortcuts','Reply SETUP'))
