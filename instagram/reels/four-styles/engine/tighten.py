import numpy as np, soundfile as sf, json, sys
def run(src,dst,mapf,maxgap=.30,pad=.12,lead=.06):
    x,sr=sf.read(src); x=x if x.ndim==1 else x.mean(1)
    hop=int(sr*.01); n=len(x)//hop
    e=np.array([np.sqrt((x[i*hop:(i+1)*hop]**2).mean()) for i in range(n)]); db=20*np.log10(e+1e-6); sp=db>db.max()-40
    segs=[];i=0
    while i<n:
        if sp[i]:
            j=i
            while j<n and (sp[j] or (j+12<n and sp[j:j+12].any())): j+=1
            segs.append([i/100,j/100]); i=j
        else: i+=1
    # merge tiny blips into neighbours
    segs=[s for s in segs if s[1]-s[0]>0.03]
    knots=[];out=[];tn=0.0
    first=max(0,segs[0][0]-lead); knots.append([0.0,first]); prev_end=first
    for k,(a,b) in enumerate(segs):
        a0=max(prev_end,a-pad) if k else first
        gap=a0-prev_end
        if k and gap>0:
            g=min(gap,maxgap-2*pad if maxgap>2*pad else 0) if gap>maxgap-2*pad else gap
            # keep g seconds of the gap (taken from its middle), mapping old gap -> new g
            if g<gap:
                mid=prev_end+gap/2
                out.append(x[int(prev_end*sr):int((prev_end+g/2)*sr)]); out.append(x[int((a0-g/2)*sr):int(a0*sr)])
            else: out.append(x[int(prev_end*sr):int(a0*sr)])
            tn+=g; knots.append([round(tn,4),round(a0,4)])
        b1=min(len(x)/sr,b+pad); out.append(x[int(a0*sr):int(b1*sr)]); tn+=b1-a0; knots.append([round(tn,4),round(b1,4)]); prev_end=b1
    y=np.concatenate(out); fo=int(.01*sr)
    sf.write(dst,y.astype(np.float32),sr)
    json.dump(knots,open(mapf,'w'))
    return len(x)/sr,len(y)/sr
for k,nm in [('w1','r48'),('w2','r49'),('w3','r50'),('w4','r51')]:
    a,b=run(f'/home/user/s/in/{k}.wav',f'/home/user/s/in/{nm}_t.wav',f'/home/user/s/au/{nm}_map.json')
    print(nm,round(a,2),'->',round(b,2))
