C('2026-12-27','carousel-camera-roll-cleanup','Carousel: clean up your camera roll in 20 minutes','object + UI step carousel',
 [cover('Clean up your<br>camera roll in 20 min','Before the new year fills it again.',[ob('phone',70,60,250,-10),ob('trash',380,90,240,4),ob('powerbank',700,80,260,6)])]+
 car([('Delete screenshots first','They’re the biggest pile of junk. Search “screenshots” and select all.'),('Merge duplicates','iPhone has a Duplicates album. Google Photos suggests what to remove.'),('Delete blurry bursts','Keep the best shot of every burst. Delete the rest.'),('Favorite the keepers','Tap the heart on the 20 photos you’d save in a fire.'),('Make 3 albums','Family, travel, work. Don’t build a system you won’t keep.'),('Back it up','iCloud, Google Photos or a drive. A photo on one phone is a photo you can lose.')],
  [ob('phone',120,240,300,-6)+at(470,220,stat('Screenshots','2,418',None,420),4),
   ob('phone',120,240,300,-6)+at(470,220,note('Duplicates','Merge 312 items',420),4),
   ob('phone',120,240,300,-6)+ob('trash',560,300,320,5),
   ob('phone',120,240,300,-6)+at(470,220,note('Favorites','20 photos',420),4),
   ob('phone',120,240,300,-6)+at(470,170,note('Albums','Family · Travel · Work',420),4),
   ob('phone',100,260,280,-6)+ob('macmini',470,320,300,3)+ob('usbstick',800,420,150,8)])+
 [end('20 min','Space back on your phone and memories you can find.','PHOTOS')],
 'Clean up your camera roll in 20 minutes: delete screenshots first, merge duplicates (iPhone has a Duplicates album, Google Photos suggests what to remove), delete blurry bursts, favorite the keepers, make 3 albums and back it up.'+T+'Reply PHOTOS and I’ll send the 20-minute checklist.'+T+'#iphonetips #googlephotos #phonetips #declutter #techtips',
 'Clean up your camera roll in 20 minutes. Reply PHOTOS. #iphonetips #googlephotos #phonetips #declutter #techtips',
 'Clean up your camera roll in 20 minutes (iPhone and Android)','Camera roll cleanup: screenshots, duplicates, blurry bursts, favorites, 3 albums and a backup.',
 'Carousel, 8 slides with a real phone, trash can, Mac mini and USB stick plus phone UI cards. Steps: delete screenshots first; merge duplicates; delete blurry bursts; favorite the keepers; make 3 albums; back it up. End: reply PHOTOS.',
 U('2026-12-27','carousel-camera-roll-cleanup','object + UI step carousel','knowledge','screenshots, duplicates album, bursts, favorites, 3 albums, backup','Reply PHOTOS'))
C('2026-12-28','carousel-not-to-do-2027','Carousel: my not-to-do list for 2027','object + UI step carousel',
 [cover('My not-to-do<br>list for 2027','Stopping things works better than adding things.',[ob('notebook',60,70,330,-6),ob('trash',430,100,230,3),ob('alarmclock',760,70,230,6)])]+
 car([('No email before 10 AM','The first hour goes to my work, not everyone else’s.'),('No yes to calls without an agenda','If it can’t be written down, it can’t be a meeting.'),('No new side project before shipping one','Finish, then start. Not the other way around.'),('No working from bed','Bed is for sleep. The brain learns the difference.'),('No phone in the first 30 minutes','The morning sets the tone. Don’t hand it to an app.'),('No multitasking in meetings','Either I’m there or I’m not. Decline instead.')],
  [ob('laptop',90,330,500,-3)+at(540,200,notif('gmail','Gmail','47 new emails','7:02 AM',440),4),
   ob('phone',140,240,280,-6)+at(470,220,notif('googlecalendar','Calendar','“Quick call?” · no agenda','now',460),4),
   at(110,210,note('Side projects','3 started · 0 shipped',440),-3)+ob('trash',600,260,300,5),
   ob('sleepmask',110,300,380,-4)+ob('laptop',520,340,420,6),
   ob('phone',150,260,280,-6)+ob('alarmclock',520,280,330,5),
   ob('laptop',90,330,500,-3)+at(540,200,notif('zoom','Zoom','Meeting started · you’re on mute','now',440),4)])+
 [end('6 stops','Less to do. More done.','STOP')],
 'My not-to-do list for 2027: no email before 10 AM, no calls without an agenda, no new side project before shipping one, no working from bed, no phone in the first 30 minutes, no multitasking in meetings.'+T+'What would you add? Reply STOP and I’ll send the printable list.'+T+'#productivity #newyear2027 #focus #habits #deepwork',
 'My not-to-do list for 2027. Reply STOP. #productivity #newyear2027 #focus #habits #deepwork',
 'A not-to-do list for 2027: 6 things to stop','Not-to-do list: no email before 10, no agenda-less calls, finish before starting, no work in bed, no morning phone, no multitasking.',
 'Carousel, 8 slides with a real laptop, phone, notebook, trash can, pillow and alarm clock plus app notifications. Stops: no email before 10 AM; no calls without an agenda; no new side project before shipping one; no working from bed; no phone in the first 30 minutes; no multitasking in meetings. End: reply STOP.',
 U('2026-12-28','carousel-not-to-do-2027','object + UI step carousel','knowledge','no email before 10, agenda, finish before start, no bed work, no morning phone, no multitasking','Reply STOP'))
