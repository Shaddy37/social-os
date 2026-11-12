# GOLD sound map for reel 45 (Claude SEO, Cream Cut). Usage: python r45_mix.py r45_tight.wav nov9b_retro.mp3 r45_audio.wav
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mix import *
TB=[0,1.53,2.91,3.97,5.27,6.27,7.61,8.80,10.61,12.03,14.25,15.58,16.13,16.72,17.94,20.08,22.16,24.14,25.90,28.29,29.81,32.14,32.72,34.29,36.88]
E=[(t,'soft',1.0) for t in TB[1:]]
E+=[(0,'riser',0.8,1.9)]+[(0.1+i*0.12,'tick',0.35) for i in range(15)]+[(1.53+i*0.12,'coin',0.7) for i in range(6)]
E+=[(4.67,'click',1.2),(5.27,'whistle',1.0),(5.62,'thud',0.9)]+[(6.27+i*0.1,'tick',0.5) for i in range(13)]
E+=[(8.8,'riser',0.6,1.2)]+[(8.9+i*0.1,'pop',0.3) for i in range(12)]+[(10.71,'typing',0.8,11.3),(11.56,'click',1.2)]
E+=[(12.18+i*0.07,'tick',0.45) for i in range(19)]+[(14.35,'riser',0.7,1.1),(15.58,'pop',1.0),(16.13,'pop',1.0),(17.07,'thud',0.7),(17.2,'thud',0.6),(18.78,'chime',0.6)]
import random
_rw=random.Random(2); WARN=[(_rw.uniform(220,860),_rw.uniform(0,1.6),_rw.uniform(-40,40),_rw.uniform(0,1)) for _ in range(14)]  # same seed as the warning pile beat
for x,t0,r,j in WARN: E.append((20.08+t0+0.2,'thud',0.45))
E+=[(22.71,'whoosh',0.8),(26.05,'riser',0.8,1.6),(28.39,'typing',0.8,29.6),(29.91,'typing',0.9,30.8),(31.1,'click',1.3),(32.14,'whistle',0.8),(32.97,'pop',0.8),(34.49,'riser',0.8,2.0),(36.88,'whoosh',1.0),(37.6,'chime',1.0)]
if __name__=='__main__': mix(sys.argv[1],sys.argv[2],2.0,E,40.7,sys.argv[3])
