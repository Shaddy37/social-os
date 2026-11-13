from r47_shortcuts import *
fr=bg().copy()
for i,(lb,x,y) in enumerate(KEYS):
    y2=y+260; last=lb=='?'
    key(fr,lb,x,y2,w=270,h=170,size=60 if len(lb)<6 else 46,fill=TERRA if last else '#FFFFFF',ink=WHITE if last else INK2,side='#B9603F' if last else '#D9D3CA')
    if last: place(fr,emoji('🔒',80),x+125,y2-85,anchor='c',rot=10)
place(fr,T('7','serif',260,TERRA),190,360,anchor='c')
place(fr,T('Claude Code','ib',104,INK2),320,300,anchor='lc'); place(fr,T('shortcuts','ib',104,INK2),320,420,anchor='lc')
place(fr,T('almost','ib',96,INK2),540,1350,anchor='c'); place(fr,T('nobody uses','serif',118,TERRA),540,1480,anchor='c')
place(fr,T('#7 saves me hours','m',48,(120,113,108)),540,1610,anchor='c')
place(fr,text('@shadabdoai','s',34,(160,154,147)),540,1760,anchor='tc')
c=fr.convert('RGB'); c.save('47_cover.jpg',quality=92)
c.crop((40,210,1040,1710)).save('47_pin.jpg',quality=92)
