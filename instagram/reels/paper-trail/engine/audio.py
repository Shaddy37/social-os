import numpy as np, wave
SR=44100; D=59.62; n=int(SR*D); t=np.arange(n)/SR
rng=np.random.default_rng(1)
def lp(x,a):  # one-pole lowpass
    y=np.zeros_like(x); s=0.0
    for i in range(len(x)): s+=a*(x[i]-s); y[i]=s
    return y
from scipy.signal import butter, sosfilt
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],btype='band',fs=SR,output='sos'),x)
def lpf(x,f): return sosfilt(butter(2,f,fs=SR,output='sos'),x)
out=np.zeros(n)
# drone
sw=np.clip(t/1.0,0,1)*(0.7+0.3*np.clip((t-5)/36,0,1))
dr=(np.sin(2*np.pi*73.42*t)*0.5+np.sin(2*np.pi*110*t+0.3)*0.22+np.sin(2*np.pi*146.83*t)*0.16+np.sin(2*np.pi*36.71*t)*0.35)
dr*=(0.85+0.15*np.sin(2*np.pi*0.18*t))
nz=lpf(rng.normal(0,1,n),400)*0.25
out+=(dr+nz)*sw*0.35
# cello-ish pad swell from 5s
pad=np.sin(2*np.pi*293.66*t+0.6*np.sin(2*np.pi*5*t)*0.02)*0.08+np.sin(2*np.pi*349.23*t)*0.05
out+=pad*np.clip((t-4.5)/4,0,1)*(1-np.clip((t-24.07)/0.2,0,1))+pad*np.clip((t-54.78)/1.5,0,1)*0.6*0.9
# heartbeat kick 80bpm
def kick(at,amp=0.5):
    i=int(at*SR); L=int(0.35*SR); tt=np.arange(L)/SR
    f=55*np.exp(-tt*8)+38; ph=2*np.pi*np.cumsum(f)/SR; s=np.sin(ph)*np.exp(-tt*9)*amp
    j=min(n,i+L); out[i:j]+=s[:j-i]
for k in np.arange(0.0,54.78,0.75): kick(k,0.42 if int(k/0.75)%2==0 else 0.25)
# whooshes before cuts
def whoosh(at,dur=0.45,amp=0.35):
    i=int((at-dur*0.6)*SR); L=int(dur*SR); tt=np.linspace(0,1,L)
    env=np.sin(np.pi*tt)**2; s=bp(rng.normal(0,1,L),600,4500)*env*amp
    j=min(n,i+L); out[max(0,i):j]+=s[max(0,-i):j-i]
for c in [7.51, 10.72, 17.4, 22.08, 43.75, 48.57, 51.72, 54.78]: whoosh(c,amp=0.28)
# ticks during countdown
prev=None
def ease_out(x): x=min(max(x,0),1); return 1-(1-x)**3
for k in np.arange(0,0,1/30):
    v=int(round(99+(30-99)*ease_out((k-6.1)/0.9)))
    if v!=prev:
        i=int(k*SR); L=int(0.012*SR); s=bp(rng.normal(0,1,L),2500,7000)*np.exp(-np.arange(L)/(L/4))*0.25; out[i:i+L]+=s
    prev=v
# riser + boom
i0=int(23.07*SR); i1=int(24.07*SR); L=i1-i0; tt=np.linspace(0,1,L)
r=bp(rng.normal(0,1,L),1500,9000)*tt**2.5*0.35+np.sin(2*np.pi*np.cumsum(200+600*tt**2)/SR)*tt**3*0.06
out[i0:i1]+=r
L=int(2.2*SR); tt=np.arange(L)/SR; boom=np.sin(2*np.pi*np.cumsum(70*np.exp(-tt*3)+32)/SR)*np.exp(-tt*1.6)*0.9+lpf(rng.normal(0,1,L),300)*np.exp(-tt*6)*0.5
out[i1:i1+L]+=boom
# post-boom calm drone continues, fade out
out*=np.clip((D-t)/1.6,0,1)
out=out/np.max(np.abs(out))*0.8
w=wave.open('bed.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
print('ok')
