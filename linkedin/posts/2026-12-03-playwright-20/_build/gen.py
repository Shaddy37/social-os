import math,sys,json
from data import MCP,PW
W,H,M,G=1080,1350,22,10
TW=(W-2*M-5*G)/6; TH=200; SW=200; SH=177; SY=256
HX,HY,HR=540,628,190
def slots():
    s=[]
    for i in range(6): s.append(('t',M+i*(TW+G),M,TW,TH))
    for k in range(4): s.append(('r',W-M-SW,SY+k*(SH+12),SW,SH))
    for i in range(6): s.append(('b',W-M-TW-i*(TW+G),1034,TW,TH))
    for k in range(4): s.append(('l',M,SY+(3-k)*(SH+12),SW,SH))
    return s
COL={'t':'#6D28D9','r':'#C026D3','b':'#EA580C','l':'#DB2777'}
def build(D,TL):
    from shapely.geometry import LineString, box, Point
    S=slots();n=20
    TOPC=(222+SY)/2; BOTC=(SY+4*SH+36+1034)/2
    # anchors + exit points (corridor routing for the 4 corner cards)
    info=[]
    for i,slot in enumerate(S):
        side,x,y,w,h=slot
        if side=='t': ax,ay=x+w/2,y+h
        elif side=='b': ax,ay=x+w/2,y
        elif side=='r': ax,ay=x,y+h/2
        else: ax,ay=x+w,y+h/2
        pts=[(ax,ay)]
        if i==0: pts+= [(ax,TOPC),(M+SW+18,TOPC)]
        if i==5: pts+= [(ax,TOPC),(W-M-SW-18,TOPC)]
        if i==10: pts+= [(ax,BOTC),(W-M-SW-18,BOTC)]
        if i==15: pts+= [(ax,BOTC),(M+SW+18,BOTC)]
        ex,ey=pts[-1]
        info.append(dict(i=i,side=side,rect=(x,y,w,h),pts=pts,ang=math.atan2(ey-HY,ex-HX)))
    order=sorted(range(n),key=lambda i:info[i]['ang'])
    # evenly spaced tile angles, same circular order, rotated to best fit the exit angles
    best=None
    for off in [k*0.01 for k in range(-160,160)]:
        angs=[order_i for order_i in range(n)]
        cost=0;assign={}
        base=info[order[0]]['ang']+off
        for r,i in enumerate(order):
            ta=base+2*math.pi*r/n; assign[i]=ta
            d=(ta-info[i]['ang']+math.pi)%(2*math.pi)-math.pi; cost+=d*d
        if best is None or cost<best[0]: best=(cost,assign)
    RX,RY=268,330
    tiles=[None]*n
    for i in range(n):
        ta=best[1][i]; tiles[i]=(HX+RX*math.cos(ta),HY+RY*math.sin(ta))
    # build card->tile segment (ends on the tile edge) and tile->hub radial line
    segs={};hubl={}
    def edge(tx,ty,px,py,half=27):
        dx,dy=px-tx,py-ty;m=max(abs(dx),abs(dy));return (tx+dx/m*half,ty+dy/m*half)
    for i in range(n):
        tx,ty=tiles[i];ex,ey=info[i]['pts'][-1]
        segs[i]=info[i]['pts']+[edge(tx,ty,ex,ey)]
        dx,dy=HX-tx,HY-ty;L=math.hypot(dx,dy);ux,uy=dx/L,dy/L
        p0=edge(tx,ty,tx+ux*100,ty+uy*100);hubl[i]=[p0,(HX-ux*(HR+8),HY-uy*(HR+8))]
    # ---------- verification ----------
    errs=[]
    cards=[box(r[0],r[1],r[0]+r[2],r[1]+r[3]) for r in (info[i]['rect'] for i in range(n))]
    tb=[box(tx-27,ty-27,tx+27,ty+27) for tx,ty in tiles]
    hubc=Point(HX,HY).buffer(HR+6)
    for i in range(n):
        L=LineString(segs[i]);H=LineString(hubl[i])
        for j in range(n):
            if j!=i and L.intersects(cards[j]): errs.append(f'wire {i+1} crosses card {j+1}')
            if L.difference(cards[i].buffer(.5)).intersects(cards[i].buffer(-1)): errs.append(f'wire {i+1} re-enters its card')
            if j!=i and L.intersects(tb[j].buffer(4)): errs.append(f'wire {i+1} touches tile of {j+1}')
            if j!=i and H.intersects(tb[j].buffer(4)): errs.append(f'hub line {i+1} touches tile of {j+1}')
            if j>i and L.intersects(LineString(segs[j])): errs.append(f'wires {i+1} and {j+1} cross')
            if j!=i and L.intersects(LineString(hubl[j])): errs.append(f'wire {i+1} crosses hub line {j+1}')
            if j>i and tb[i].buffer(6).intersects(tb[j]): errs.append(f'tiles {i+1} and {j+1} too close')
        if L.intersects(hubc): errs.append(f'wire {i+1} enters hub')
        if any(tb[i].intersects(c) for c in cards): errs.append(f'tile {i+1} overlaps a card')
        if TL[i] not in D['cards'][i][2]: errs.append(f'tile {i+1} logo {TL[i]} is not on card {i+1}')
    gaps=[min(tb[i].distance(c) for c in cards) for i in range(n)]
    print(D['slug'],'| checks:',len(errs),'errors | wires 20, tiles 20, hub lines 20 | min tile-card gap %.0fpx'%min(gaps))
    for e in sorted(set(errs)): print('  ERR',e)
    # ---------- draw ----------
    cards_html='';wires='';hub_lines='';tl=''
    for i,(slot,(title,desc,logos,use)) in enumerate(zip(S,D['cards'])):
        side,x,y,w,h=slot;c=COL[side]
        d='M'+' L'.join(f'{px:.1f},{py:.1f}' for px,py in segs[i])
        (ax,ay)=segs[i][0];(qx,qy)=segs[i][-1]
        wires+=f'<path class="w" data-i="{i}" d="{d}" stroke="{c}"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="4" fill="{c}"/><circle cx="{qx:.1f}" cy="{qy:.1f}" r="3.5" fill="{c}"/>'
        sep=' <span class="ar">+</span> ' if title=='Phone check' else ' <span class="ar">→</span> '
        chips=sep.join(f'<img src="logos/{l}.svg">' for l in logos)
        usetag='<em class="use">I use it</em>' if use else ''
        cls='cd side' if side in 'lr' else 'cd'
        cards_html+=f'<div class="{cls}" data-i="{i}" style="left:{x:.1f}px;top:{y}px;width:{w:.1f}px;height:{h}px;--c:{c}"><div class="hd"><i class="n">{i+1}</i><b>{title}</b></div><p>{desc}</p><div class="ch">{chips}{usetag}</div></div>'
        (sx,sy),(exx,eyy)=hubl[i]
        hub_lines+=f'<line class="hl" data-i="{i}" x1="{sx:.1f}" y1="{sy:.1f}" x2="{exx:.1f}" y2="{eyy:.1f}"/><circle cx="{exx:.1f}" cy="{eyy:.1f}" r="3.5" fill="#C026D3" opacity=".6"/>'
        tx,ty=tiles[i]
        tl+=f'<div class="tile" data-i="{i}" style="left:{tx-27:.1f}px;top:{ty-27:.1f}px;--c:{c}"><img src="logos/{TL[i]}.svg"></div>'
    cards=cards_html
    html=f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="ring.css"></head><body><div class="page">
<svg class="wires" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{hub_lines}{wires}</svg>
{tl}
<div class="hub" style="left:{HX-HR}px;top:{HY-HR}px;width:{2*HR}px;height:{2*HR}px"><div class="hin">
<div class="lg"><span><img src="logos/{D['a']}.svg"></span><i>+</i><span><img src="logos/{D['b']}.svg"></span></div>
<div class="big">{D['big']}</div><div class="l2">{D['l2']}</div><div class="l3">{D['l3']}</div><div class="note">{D['note']}</div></div></div>
{cards}
<footer class="foot"><span class="stk"><span class="rg"></span><img src="face.png" alt="Muhammad Shadab Shams sticker"></span><b>Muhammad Shadab Shams</b><span class="sep"></span><img class="ss" src="logos/substack.svg"><span class="sl">Free weekly AI build guide:</span><span class="url">shadabdoai.substack.com</span></footer>
</div>
<script>
(function(){{const b=document.querySelector('.big');let f=62;b.style.fontSize=f+'px';while(b.scrollWidth>318&&f>40){{f--;b.style.fontSize=f+'px'}};document.body.dataset.fit='1'}})();
const cl=x=>Math.max(0,Math.min(1,x));
window.seek=function(t){{const N=20,step=0.34,k=Math.floor(t/step);
document.querySelectorAll('.cd').forEach((e,i)=>{{const on=(t<N*step)&&(i===k);e.classList.toggle('on',on);e.style.opacity=cl((t-0.02*i)/.25+1).toFixed(3)}});
document.querySelectorAll('.w').forEach((e,i)=>{{e.style.strokeDashoffset=(-t*28).toFixed(1);e.classList.toggle('on',(t<N*step)&&(+e.dataset.i===k))}});
document.querySelectorAll('.hl').forEach(e=>{{e.style.strokeDashoffset=(-t*20).toFixed(1);e.classList.toggle('on',(t<N*step)&&(+e.dataset.i===k))}});
document.querySelectorAll('.tile').forEach((e,i)=>{{const on=(t<N*step)&&(i===k);e.classList.toggle('on',on);e.style.transform=on?'scale(1.12)':'scale(1)'}});
}};
</script></body></html>'''
    open(D['slug']+'.html','w').write(html)
from tiles import MCP_T,PW_T
build(MCP,MCP_T);build(PW,PW_T)
print('ok')
