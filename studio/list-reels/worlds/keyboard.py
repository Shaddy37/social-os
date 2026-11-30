import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from nrc import *
import ctakw, math
segs,SEG=load(NAME); L=SPEC_ROWS; AG=flat(L); N=len(AG); TOTAL=sum(a[4] for a in AG)
IT=item_times(SEG,L); DUR=round(segs[-1]['t1']+1.2,2)
T_HOOK_END=SEG['r0i0']['t0']-0.45; T_CTA=SEG['cta']['t0']-0.1; T_KW=SEG['cta3']['t0']-0.1
ROWS=[l for l,_ in L]; NR=len(L)
CMD0={'Oh My Zsh':'sh -c "$(curl -fsSL https://install.ohmyz.sh)"','fzf':'brew install fzf','Starship':'brew install starship','zoxide':'brew install zoxide','Atuin':'brew install atuin',
'ripgrep':'brew install ripgrep','bat':'brew install bat','fd':'brew install fd','jq':'brew install jq','eza':'brew install eza',
'lazygit':'brew install lazygit','lazydocker':'brew install lazydocker','GitHub CLI':'brew install gh','Yazi':'brew install yazi','delta':'brew install git-delta',
'Neovim':'brew install neovim','Ghostty':'brew install --cask ghostty','tmux':'brew install tmux','Zellij':'brew install zellij','btop':'brew install btop'}
CMD=EXTRA('cmd',CMD0)
def CMDF(n): return CMD.get(n, 'brew install '+n.lower().replace(' ','-'))
KS=166; KG=18; KX0=(W-(5*KS+4*KG))/2; KY0=880; STAG=[0,26,52,26]
def kpos(j):
    r,i=divmod(j,5); return KX0+i*(KS+KG)+STAG[r]-26, KY0+r*(KS+KG)
def pressed(t):
    if t<T_HOOK_END or t>=T_CTA: return N
    return sum(1 for a,b in IT if t>=a)
def key(ctx,j,t,lit,dim=False):
    x,y=kpos(j); a=AG[j]; k=cur(IT,t) if T_HOOK_END<=t<T_CTA else -1
    down=0.0
    if j==k: u=t-IT[j][0]; down=max(0,1-abs(u-0.12)/0.18) if u<0.3 else 0
    if t<T_HOOK_END: down=0
    d=12*(1-down)
    al=0.3 if dim else 1.0
    rr(ctx,x,y+8,KS,KS,28); fill(ctx,'#CFC6DD' if not lit else '#9A3FC9',al)          # key side
    rr(ctx,x,y+8-d,KS,KS-6,28)
    if lit: ctx.set_source(G(x,y,x+KS,y+KS,al)); ctx.fill()
    else: fill(ctx,'#FFFFFF',al)
    rr(ctx,x+12,y+12-d+8,KS-24,KS-40,20)
    fill(ctx,'#FFFFFF' if lit else '#F7F4FB',(0.16 if lit else 1)*al)
    if lit:
        blit(ctx,avatar(a[3].split('/')[0],78),x+KS/2,y+KS/2-d-14+8,al,1,'cm')
        nm=a[2]; f=('Bold',22)
        while tw(nm,f)>KS-24 and f[1]>14: f=(f[0],f[1]-1)
        text(ctx,nm,f,x+KS/2,y+KS-38-d+8,'#FFFFFF',al,'cm')
    else:
        text(ctx,a[2][0].upper(),('Bold',30),x+20,y+18-d+8,'#C9BFDA',al)
def keyboard(ctx,t,dimrow=None):
    n=pressed(t)
    x0,y0=KX0-60,KY0-46; w,h=5*KS+4*KG+92,4*(KS+KG)+88
    draw_shadow(ctx,x0,y0,w,h,44,40,0.16); rr(ctx,x0,y0,w,h,44); fill(ctx,'#ECE7F3')
    rr(ctx,x0+10,y0+10,w-20,h-20,36); fill(ctx,'#F6F3FA')
    for j in range(N):
        lit=j<n
        if t>=T_HOOK_END and t<T_CTA and j==n-1: lit=t>=IT[j][0]+0.1
        key(ctx,j,t,lit,dim=(dimrow is not None and j//5!=dimrow))
    # status strip
    y=y0+h+18
    lab=f'KEYS {n:02d}/{N}'; f=('MonoB',28)
    text(ctx,lab,f,x0+16,y,INK,1)
    s=sum(a[4] for a in AG[:n]); st=f'{s:,}'; f2=('ExtraBold',30)
    text(ctx,st,f2,x0+w-16,y-2,V,1,'rt'); star(ctx,x0+w-16-tw(st,f2)-22,y+16,13,G(0,0,40,0))
def term(ctx,t):
    x,y,w,h=60,330,960,470
    draw_shadow(ctx,x,y,w,h,30,36,0.18); rr(ctx,x,y,w,h,30); fill(ctx,'#17121F')
    for i,c in enumerate(['#FF5F57','#FEBC2E','#28C840']): circle(ctx,x+40+i*30,y+34,9); fill(ctx,c)
    text(ctx,TX('kb_title','~ zsh'),('MonoB',24),x+w/2,y+34,'#8E84A3',1,'cm')
    f=('MonoB',34); lh=56; ty=y+92
    def prompt(yy,cmd,p=1.0,cursor=True):
        text(ctx,TX('kb_ps','$'),f,x+40,yy,'#C084FC'); c=cmd[:int(len(cmd)*p+0.001)]
        ff=f
        while tw(cmd,ff)>w-130 and ff[1]>20: ff=(ff[0],ff[1]-1)
        text(ctx,c,ff,x+84,yy+(f[1]-ff[1])/2,'#FFFFFF')
        if cursor and int(t*3)%2==0: rr(ctx,x+86+tw(c,ff),yy+2,18,ff[1]+4,3); fill(ctx,'#FFFFFF',0.8)
    if t<T_HOOK_END:
        prompt(ty,TX('kb_hook','brew install --all-the-good-stuff'),1.0)
        text(ctx,f'{N} tools  ·  {TOTAL:,} stars',f,x+40,ty+lh,'#F9A8D4')
        text(ctx,'ready.',f,x+40,ty+2*lh,'#86EFAC'); return
    if t>=T_CTA:
        u=t-T_CTA; t2=SEG['cta2']['t0']-T_CTA
        if u<t2: prompt(ty,TX('kb_all','brew install everything'),1.0); text(ctx,'nope. too much.',f,x+40,ty+lh,'#FCA5A5')
        else:
            prompt(ty,TX('kb_one','brew install fzf starship zoxide atuin'),clamp((u-t2)/0.8))
            if u>t2+0.9: text(ctx,'one row. done.',f,x+40,ty+lh,'#86EFAC')
        return
    k=cur(IT,t)
    if k<0: prompt(ty,'',0); return
    a=AG[k]; u=t-IT[k][0]; cmd=CMDF(a[2])
    # previous one, dimmed above
    if k>0:
        pa=AG[k-1]; text(ctx,'$ '+CMDF(pa[2])[:40],('MonoB',26),x+40,ty-6,'#5E5570')
        yy=ty+44
    else: yy=ty
    prompt(yy,cmd,clamp(u/0.35))
    if u>0.38:
        e=clamp((u-0.38)/0.2)
        text(ctx,f'{a[2]}  ',f,x+40,yy+lh,'#F9A8D4',e)
        sx=x+40+tw(f'{a[2]}  ',f); star(ctx,sx+16,yy+lh+20,14,G(sx,0,sx+30,0,e)); text(ctx,f'{a[4]:,}',f,sx+38,yy+lh,'#FDBA74',e)
        nf=('Mono',28); nt=a[5]
        while tw(nt,nf)>w-90 and nf[1]>18: nf=(nf[0],nf[1]-1)
        text(ctx,nt,nf,x+40,yy+2*lh+4,'#D6D0E2',e)
        text(ctx,'installed',('MonoB',30),x+40,yy+3*lh+10,'#86EFAC',clamp((u-0.55)/0.2))
def top(ctx,t):
    if t<T_HOOK_END:
        text(ctx,TX('hook1','20 TERMINAL TOOLS'),('Black',86),W/2,128,INK,1,'ct')
        text(ctx,TX('hook2','THAT MAKE YOU LOOK LIKE A HACKER'),('Black',46),W/2,226,V,1,'ct'); return
    if t>=T_CTA:
        u=t-T_CTA; e=spring(clamp(u/0.45))
        text(ctx,TX('cta1',"Don't install all 20"),('Black',70),W/2,140,INK,min(1,e),'ct')
        ww=tw(TX('cta_strike','all 20'),('Black',70)); x1=W/2+tw(TX('cta1',"Don't install all 20"),('Black',70))/2
        strike(ctx,x1-ww-8,184,x1+8,clamp((u-0.45)/0.3),RED,8)
        t2=SEG['cta2']['t0']-T_CTA; e2=spring(clamp((u-t2)/0.4))
        if e2>0: text(ctx,TX('cta2','Start with one row.'),('ExtraBold',50),W/2,236,V,min(1,e2),'ct')
        return
    k=max(0,cur(IT,t)); r=k//5; a0=IT[r*5][0]-0.25; e=spring(clamp((t-a0)/0.4))
    lab=f'ROW {r+1} OF {NR}'; fw=tw(lab,('Black',28))+44
    rr(ctx,W/2-fw/2,136,fw,54,27); ctx.set_source(G(W/2-fw/2,0,W/2+fw/2,0,min(1,e))); ctx.fill()
    text(ctx,lab,('Black',28),W/2,163,'#FFFFFF',min(1,e),'cm')
    ctx.save(); ctx.translate(0,(1-e)*-30); text(ctx,ROWS[r],('Black',76),W/2,212,INK,min(1,e),'ct'); ctx.restore()
CAP=mkcap(segs,y=1735)
def draw(ctx,t):
    ctx.set_source_rgba(1,1,1,1); ctx.paint()
    ctx.set_source(rad(W/2,900,100,1100,[(0,'#FFFFFF',0),(1,'#F3EEFA',0.9)])); ctx.paint()
    if t>=T_KW:
        header(ctx); ctakw.kw_scene(ctx,t-T_KW,KW,N,NAME); handle(ctx); return
    header(ctx); top(ctx,t); term(ctx,t)
    dr=0 if (t>=T_CTA and t-T_CTA>SEG['cta2']['t0']-T_CTA+0.2) else None
    keyboard(ctx,t,dr)
    CAP.draw(ctx,t); handle(ctx)
EV=[(T_HOOK_END-0.3,sfx_whoosh(0.5,0.18))]
for j,(a,b) in enumerate(IT):
    EV.append((a,sfx_type(6,0.05,0.07))); EV.append((a+0.12,sfx_thud(0.18)))
    if j%5==0 and j>0: EV.append((a-0.25,sfx_whoosh(0.4,0.12)))
EV+=[(T_CTA,sfx_whoosh(0.5,0.18)),(T_CTA+0.45,sfx_tick(0.12)),(SEG['cta2']['t0'],sfx_type(10,0.06,0.07)),(SEG['cta2']['t0']+0.9,sfx_ding(0.12))]
EV+=ctakw.events(KW,T_KW)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='still':
        ts=[float(x) for x in sys.argv[2].split(',')]; ims=[still(draw,t,'/tmp/x.jpg',0.3) for t in ts]
        S=Image.new('RGB',(ims[0].width*len(ims),ims[0].height),'white')
        for i,im in enumerate(ims): S.paste(im,(i*im.width,0))
        S.save(sys.argv[3],quality=80)
    else:
        render(draw,DUR,f'{WORK}/{NAME}_v.mp4'); mix_audio(f'{WORK}/{NAME}_vo.wav',DUR,EV,f'{WORK}/{NAME}_a.wav'); print('dur',DUR)
