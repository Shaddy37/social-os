# Shared chrome for the v2 list-reel worlds (receipt, subway_map, periodic, homescreen, slot_machine).
# A v2 world only draws its centerpiece: stage(ctx,t,k,mode) where mode is 'hook' | 'list' | 'cta'
# and k is the index of the item being said (or -1). Everything else (headline, row label, item card,
# captions, keyword ending, sound) comes from here, with a per-world card style so worlds do not look alike.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from nrc import *
import ctakw, math
segs,SEG=load(NAME); L=SPEC_ROWS; AG=flat(L); N=len(AG); TOTAL=sum(a[4] for a in AG)
IT=item_times(SEG,L); DUR=round(segs[-1]['t1']+1.2,2)
T_HOOK_END=SEG['r0i0']['t0']-0.45; T_CTA=SEG['cta']['t0']-0.1; T_KW=SEG['cta3']['t0']-0.1
ROWS=[l for l,_ in L]; NR=len(L)
ROWN=[len(items) for _,items in L]; ROW0=[sum(ROWN[:r]) for r in range(NR)]
TINT=[V,M,O,'#0EA5E9','#16A34A','#EAB308']
def mode(t): return 'hook' if t<T_HOOK_END else ('cta' if t>=T_CTA else 'list')
def kk(t): return cur(IT,t) if mode(t)=='list' else -1
def prog(j,t,d=0.35):
    if mode(t)!='list': return 1.0
    a=IT[j][0]+0.05
    return spring(clamp((t-a)/d)) if t>=a else 0.0
def done(j,t): return mode(t)!='list' or t>=IT[j][0]+0.05
def row_t0(r): return IT[ROW0[r]][0]
def owner(j): return AG[j][3].split('/')[0]
def short(n,f,maxw):
    while tw(n,f)>maxw and f[1]>14: f=(f[0],f[1]-1)
    return f

def top(ctx,t,word='ROW'):
    m=mode(t)
    if m=='hook':
        text(ctx,TX('hook1','FREE TOOLS'),('Black',66),W/2,128,INK,1,'ct')
        text(ctx,TX('hook2','YOU NEED'),('Black',72),W/2,210,V,1,'ct'); return
    if m=='cta':
        u=t-T_CTA; e=spring(clamp(u/0.45)); c1=TX('cta1',f"Don't install all {N}"); cs=TX('cta_strike',f'all {N}')
        text(ctx,c1,('Black',68),W/2,140,INK,min(1,e),'ct')
        ww=tw(cs,('Black',68)); x1=W/2+tw(c1,('Black',68))/2
        strike(ctx,x1-ww-8,182,x1+8,clamp((u-0.45)/0.3),RED,8)
        t2=SEG['cta2']['t0']-T_CTA; e2=spring(clamp((u-t2)/0.4))
        if e2>0: text(ctx,TX('cta2','Start with row one, tonight.'),short(TX('cta2','Start with row one, tonight.'),('ExtraBold',46),960),W/2,236,V,min(1,e2),'ct')
        return
    k=max(0,kk(t)); r=AG[k][0]; e=spring(clamp((t-row_t0(r)+0.25)/0.4))
    lab=f'{word} {r+1} OF {NR}'; fw=tw(lab,('Black',28))+44
    rr(ctx,W/2-fw/2,132,fw,54,27); ctx.set_source(G(W/2-fw/2,0,W/2+fw/2,0,min(1,e))); ctx.fill()
    text(ctx,lab,('Black',28),W/2,159,'#FFFFFF',min(1,e),'cm')
    ctx.save(); ctx.translate(0,(1-e)*-30); text(ctx,ROWS[r],short(ROWS[r],('Black',72),980),W/2,206,INK,min(1,e),'ct'); ctx.restore()

def total_line(ctx,y=1360,lab=None):
    txt_=f'{TOTAL:,}'; f=('ExtraBold',40); lab=lab or TX('stars_label','GitHub stars · all free')
    tot=tw(txt_,f)+tw(lab,('SemiBold',30))+70; x0=W/2-tot/2
    star(ctx,x0+18,y+22,18,G(x0,0,x0+40,0)); text(ctx,txt_,f,x0+44,y,V); text(ctx,lab,('SemiBold',30),x0+58+tw(txt_,f),y+8,MUTED)

def card(ctx,t,style):
    """Item card under the stage. style: paper | dark | tile | banner | ticket"""
    k=kk(t)
    if k<0: total_line(ctx); return
    a=AG[k]; u=t-IT[k][0]; e=spring(clamp(u/0.35)); al=min(1,e)
    x,y,w,h=60,1330,960,176; col=TINT[a[0]%len(TINT)]
    ctx.save(); ctx.translate(0,(1-e)*40)
    dark=style=='dark'; fg='#FFFFFF' if dark else INK; sub='#B9AFCB' if dark else MUTED
    if style=='paper':
        rr(ctx,x,y,w,h,10); fill(ctx,'#FFFDF7',al); rr(ctx,x+8,y+8,w-16,h-16,6)
        ctx.set_dash([10,8]); stroke(ctx,'#D8CFC0',3,al); ctx.set_dash([])
    elif style=='dark':
        draw_shadow(ctx,x,y,w,h,34,28,0.2,al); rr(ctx,x,y,w,h,34); fill(ctx,'#16112A',al)
        rr(ctx,x,y,18,h,9); fill(ctx,col,al)
    elif style=='tile':
        draw_shadow(ctx,x,y,w,h,18,24,0.14,al); rr(ctx,x,y,w,h,18); fill(ctx,'#FFFFFF',al)
        rr(ctx,x,y,w,h,18); stroke(ctx,col,5,al)
        text(ctx,f'{k+1:02d}',('Black',30),x+w-30,y+22,col,al,'rt')
    elif style=='banner':
        draw_shadow(ctx,x,y,w,h,44,30,0.16,al); rr(ctx,x,y,w,h,44); fill(ctx,'#F7F5FB',al)
        text(ctx,'INSTALLED',('Black',20),x+w-36,y+26,GREEN,al,'rt',track=3)
    elif style=='neon':
        rr(ctx,x-4,y-4,w+8,h+8,30); ctx.set_source(G(x,y,x+w,y+h,al)); ctx.fill()
        rr(ctx,x,y,w,h,26); fill(ctx,'#07050F',al); dark=True; fg='#FFFFFF'; sub='#8E84A3'
        text(ctx,'NEW HIGH SCORE',('MonoB',20),x+w-30,y+22,'#FDE68A',al,'rt')
    elif style=='flap':
        rr(ctx,x,y,w,h,16); fill(ctx,'#111014',al); dark=True; fg='#FDE68A'; sub='#9CA3AF'
        ctx.move_to(x,y+h/2); ctx.line_to(x+w,y+h/2); stroke(ctx,'#000000',3,al)
        text(ctx,'NOW BOARDING',('MonoB',20),x+w-30,y+22,'#22C55E',al,'rt')
    else:  # ticket
        draw_shadow(ctx,x,y,w,h,22,24,0.14,al); rr(ctx,x,y,w,h,22); ctx.set_source(G(x,y,x+w,y+h,al)); ctx.fill()
        rr(ctx,x+6,y+6,w-12,h-12,18); fill(ctx,'#FFFFFF',al)
        for cy_ in (y+h/2,):
            circle(ctx,x,cy_,20); fill(ctx,'#FFFFFF',al); circle(ctx,x+w,cy_,20); fill(ctx,'#FFFFFF',al)
        text(ctx,'WIN',('Black',22),x+w-40,y+24,M,al,'rt',track=4)
    blit(ctx,avatar(owner(k),112),x+34,y+32,al)
    text(ctx,a[2],short(a[2],('ExtraBold',46),600),x+170,y+26,fg,al)
    sf=f'{a[4]:,}'; star(ctx,x+184,y+104,14,G(x,0,x+w,0,al)); text(ctx,sf,('ExtraBold',30),x+204,y+87,V if not dark else '#C4B5FD',al)
    nx=x+226+tw(sf,('ExtraBold',30)); text(ctx,a[5],short(a[5],('SemiBold',26),x+w-30-nx),nx,y+91,fg,al)
    text(ctx,'github.com/'+a[3],short('github.com/'+a[3],('Medium',22),700),x+170,y+138,sub,al)
    ctx.restore()

CAP=mkcap(segs,y=1600)
def frame(ctx,t,stage,word,style,bg='#F3EEFA'):
    ctx.set_source_rgba(1,1,1,1); ctx.paint()
    ctx.set_source(rad(W/2,900,100,1100,[(0,'#FFFFFF',0),(1,bg,0.9)])); ctx.paint()
    if t>=T_KW:
        header(ctx); ctakw.kw_scene(ctx,t-T_KW,KW,N,NAME); handle(ctx); return
    header(ctx); top(ctx,t,word)
    stage(ctx,t,kk(t),mode(t))
    card(ctx,t,style)
    CAP.draw(ctx,t); handle(ctx)

def base_events(per_item):
    EV=[(T_HOOK_END-0.3,sfx_whoosh(0.5,0.18))]
    for j,(a,b) in enumerate(IT):
        EV+=per_item(j,a)
        if j>0 and AG[j][1]==0: EV.append((a-0.25,sfx_whoosh(0.4,0.12)))
    EV+=[(T_CTA,sfx_whoosh(0.5,0.18)),(T_CTA+0.45,sfx_tick(0.12)),(SEG['cta2']['t0']+0.3,sfx_ding(0.12))]
    EV+=ctakw.events(KW,T_KW); return EV

def main(draw,EV):
    m=sys.argv[1]
    if m=='still':
        ts=[float(x) for x in sys.argv[2].split(',')]; ims=[still(draw,t,'/tmp/x.jpg',0.3) for t in ts]
        S=Image.new('RGB',(ims[0].width*len(ims),ims[0].height),'white')
        for i,im in enumerate(ims): S.paste(im,(i*im.width,0))
        S.save(sys.argv[3],quality=80)
    elif m=='audio':
        mix_audio(f'{WORK}/{NAME}_vo.wav',DUR,EV,f'{WORK}/{NAME}_a.wav'); print('dur',DUR)
    elif m=='chunk':
        a,b=int(sys.argv[2]),int(sys.argv[3]); render(draw,DUR,f'{WORK}/{NAME}_v_{a}.mp4',a,b); print('chunk',a,b)
    else:
        render(draw,DUR,f'{WORK}/{NAME}_v.mp4'); mix_audio(f'{WORK}/{NAME}_vo.wav',DUR,EV,f'{WORK}/{NAME}_a.wav'); print('dur',DUR)
