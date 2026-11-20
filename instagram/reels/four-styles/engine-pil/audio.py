import numpy as np, wave, sys
sys.argv=['x','stills']
import half as Hm
from scipy.signal import butter, sosfilt
SR=44100; D=Hm.DUR; n=int(SR*D); t=np.arange(n)/SR; rng=np.random.default_rng(5)
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],btype='band',fs=SR,output='sos'),x)
def lpf(x,f): return sosfilt(butter(2,f,fs=SR,output='sos'),x)
out=np.zeros(n)
dr=(np.sin(2*np.pi*55*t)*0.4+np.sin(2*np.pi*82.4*t)*0.2+np.sin(2*np.pi*110*t+0.4)*0.12)*(0.8+0.2*np.sin(2*np.pi*0.15*t))
out+=dr*0.28*np.clip(t/0.6,0,1)+lpf(rng.normal(0,1,n),300)*0.08
pad=sum(np.sin(2*np.pi*f*t) for f in (220,261.6,329.6))*0.03
out+=pad*np.clip((t-Hm.S[4])/2,0,1)
def kick(at,amp):
    i=int(at*SR); L=int(0.3*SR); tt=np.arange(L)/SR; f=55*np.exp(-tt*9)+40; s=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*9)*amp; j=min(n,i+L); out[i:j]+=s[:j-i]
k=0.0
while k<D-1.5: kick(k,0.30 if (Hm.S[3]<=k<Hm.S[4]) else 0.18); k+=0.6
def tick(at,amp=0.18):
    i=int(at*SR); L=int(0.014*SR); s=bp(rng.normal(0,1,L),2500,7000)*np.exp(-np.arange(L)/(L/4))*amp; j=min(n,i+L); out[i:j]+=s[:j-i]
prev=None
for tt in np.arange(Hm.S[3],Hm.S[4],1/30):
    v=int(round(Hm.bid_value(tt)))
    if prev is not None and v!=prev: tick(tt,0.22)
    prev=v
def whoosh(at,dur=0.45,amp=0.28):
    i=int((at-dur*0.6)*SR); L=int(dur*SR); tt=np.linspace(0,1,L); s=bp(rng.normal(0,1,L),600,4500)*np.sin(np.pi*tt)**2*amp; j=min(n,i+L); out[max(0,i):j]+=s[max(0,-i):j-i]
for c in Hm.S[1:-1]: whoosh(c)
def boom(at,amp=0.9):
    L=int(2.0*SR); tt=np.arange(L)/SR; s=np.sin(2*np.pi*np.cumsum(70*np.exp(-tt*3)+32)/SR)*np.exp(-tt*1.8)*amp+lpf(rng.normal(0,1,L),300)*np.exp(-tt*6)*0.4; i=int(at*SR); j=min(n,i+L); out[i:j]+=s[:j-i]
def riser(at,dur=1.0):
    i0=int((at-dur)*SR); L=int(dur*SR); tt=np.linspace(0,1,L); r=bp(rng.normal(0,1,L),1500,9000)*tt**2.5*0.3; out[i0:i0+L]+=r
riser(Hm.S[3]); boom(Hm.S[3]); boom(Hm.W_(13,5),0.7)
def chime(at,amp=0.16):
    L=int(1.6*SR); tt=np.arange(L)/SR; s=sum(np.sin(2*np.pi*f*tt)*np.exp(-tt*(2.5+j)) for j,f in enumerate((1046.5,1568,2093)))*amp; i=int(at*SR); j=min(n,i+L); out[i:j]+=s[:j-i]
for at in (Hm.W_(1,1),Hm.W_(16,7),Hm.S[4]): chime(at)
def thump(at):
    L=int(0.5*SR); tt=np.arange(L)/SR; s=np.sin(2*np.pi*np.cumsum(90*np.exp(-tt*7)+45)/SR)*np.exp(-tt*6)*0.5; i=int(at*SR); out[i:i+L]+=s[:min(L,n-i)]
for at in (Hm.W_(2,6),Hm.W_(5,2),Hm.W_(15,4)): thump(at)
out*=np.clip((D-t)/1.4,0,1)
out=out/np.max(np.abs(out))*0.8
w=wave.open('bed.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close(); print('bed',D)
