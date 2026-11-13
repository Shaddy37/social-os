# T2 "The AI tool for every job" (ref: iampascio). 1080x1350.
from kit import *
ROWS=[('Writing code','claudecode','Claude Code','#D97757','#FFFFFF'),('Reviewing code','codex','Codex','#000000','#FFFFFF'),
 ('Running agents','hermes','Hermes Agent','#111111','#FFFFFF'),('Finding answers','perplexity','Perplexity','#FFFFFF','#1F3B3E'),
 ('Learning anything','notebooklm','NotebookLM','#000000','#FFFFFF'),('Generating voices','elevenlabs','ElevenLabs','#000000','#FFFFFF'),
 ('Making music','suno','Suno','#000000','#FFFFFF'),('Making images','gemini','Gemini','#FFFFFF','#3B6FE0'),
 ('Making videos','kling','Kling','#0B0B0B','#FFFFFF'),('Designing websites','framer','Framer','#0055FF','#FFFFFF'),
 ('Hosting apps','cloudflare','Cloudflare','#F38020','#FFFFFF'),('Storing data','supabase','Supabase','#1C1C1C','#3ECF8E'),
 ('Sending newsletters','substack','Substack','#FF6719','#FFFFFF'),('Saving every project','github','GitHub','#181717','#FFFFFF')]
def render(out, rows=ROWS, title='THE AI TOOL FOR EVERY JOB  ·  2026'):
    W,H=1080,1350; img=Image.new('RGBA',(W,H),'#FFFFFF'); d=ImageDraw.Draw(img)
    tf=font(26,700); d.text((76,58),title,font=tf,fill='#9A9A9A')
    lf=font(44,500); top=118; step=(H-top-70)//len(rows); T=70; P=70
    for i,(label,logo,name,bg,fg) in enumerate(rows):
        y=top+i*step+(step-T)//2
        d.text((76,y+T//2),label,font=lf,fill='#111111',anchor='lm')
        x=76+int(d.textlength(label,font=lf))+26
        paste_sh(img,tile(logo,T),(x,y),blur=8,off=(0,5),alpha=55)
        p=pill(name,P,bg,fg,size=40,border='#E8E8E8' if bg=='#FFFFFF' else None); paste_sh(img,p,(x+T+20,y+(T-P)//2),blur=8,off=(0,5),alpha=55)
    mark(img); img.convert('RGB').save(out,quality=95)
if __name__=='__main__': render('out/T2-ai-tool-for-every-job.jpg')
