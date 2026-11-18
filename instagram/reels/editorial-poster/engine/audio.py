# Editorial Poster bed (r58): sub drone + 80 BPM heartbeat + whooshes on beat changes + countdown ticks + riser > boom.
# Fully synthesized, no licence needed. Writes bed.wav (mono 44.1 kHz). Retime CUTS / RISER to the reel's T list.
import numpy as np, wave
from scipy.signal import butter, sosfilt
SR=44100; D=19.0; n=int(SR*D); t=np.arange(n)/SR
CUTS=[2.4,5.0,7.6,9.8,12.0]; BOOM=14.42; RISER=13.4
rng=np.random.default_rng(1)
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],btype='band',fs=SR,output='sos'),x)
def lpf(x,f): return sosfilt(butter(2,f,fs=SR,output='sos'),x)
out=np.zeros(n)
sw=np.clip(t/1.0,0,1)*(0.75+0.25*np.clip((t-5)/9,0,1))
dr=(np.sin(2*np.pi*73.42*t)*0.5+np.sin(2*np.pi*110*t+0.3)*0.22+np.sin(2*np.pi*146.83*t)*0.16+np.sin(2*np.pi*36.71*t)*0.35)
dr*=(0.85+0.15*np.sin(2*np.pi*0.18*t))
out+=(dr+lpf(rng.normal(0,1,n),400)*0.25)*sw*0.35
pad=np.sin(2*np.pi*293.66*t)*0.08+np.sin(2*np.pi*349.23*t)*0.05
out+=pad*np.clip((t-4.5)/4,0,1)*(1-np.clip((t-BOOM)/0.2,0,1))*0.9
def kick(at,amp=0.5):
    i=int(at*SR); L=int(0.35*SR); tt=np.arange(L)/SR
    s=np.sin(2*np.pi*np.cumsum(55*np.exp(-tt*8)+38)/SR)*np.exp(-tt*9)*amp
    j=min(n,i+L); out[i:j]+=s[:j-i]
for k in np.arange(0.0,BOOM-0.1,0.75): kick(k,0.42 if int(k/0.75)%2==0 else 0.25)
def whoosh(at,dur=0.45,amp=0.35):
    i=int((at-dur*0.6)*SR); L=int(dur*SR); tt=np.linspace(0,1,L)
    s=bp(rng.normal(0,1,L),600,4500)*np.sin(np.pi*tt)**2*amp
    j=min(n,i+L); out[max(0,i):j]+=s[max(0,-i):j-i]
for c in CUTS: whoosh(c)
def ease_out(x): x=min(max(x,0),1); return 1-(1-x)**3
prev=None
for k in np.arange(5.1,6.1,1/30):
    v=int(round(99+(30-99)*ease_out((k-5.1)/0.9)))
    if v!=prev:
        i=int(k*SR); L=int(0.012*SR); out[i:i+L]+=bp(rng.normal(0,1,L),2500,7000)*np.exp(-np.arange(L)/(L/4))*0.25
    prev=v
i0=int(RISER*SR); i1=int(BOOM*SR); L=i1-i0; tt=np.linspace(0,1,L)
out[i0:i1]+=bp(rng.normal(0,1,L),1500,9000)*tt**2.5*0.35+np.sin(2*np.pi*np.cumsum(200+600*tt**2)/SR)*tt**3*0.06
L=int(2.2*SR); tt=np.arange(L)/SR
out[i1:i1+L]+=np.sin(2*np.pi*np.cumsum(70*np.exp(-tt*3)+32)/SR)*np.exp(-tt*1.6)*0.9+lpf(rng.normal(0,1,L),300)*np.exp(-tt*6)*0.5
out*=np.clip((D-t)/1.6,0,1); out=out/np.max(np.abs(out))*0.8
w=wave.open('bed.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
print('bed ok')
