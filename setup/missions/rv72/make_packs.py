# Builds a full DM/comment pack for every reel on the board (r58 to r68).
# Runs on the board repo (mission rv72): reads the freebie .md files and writes setup/missions/rv72/packs.json
import json, os, re, textwrap
FR='instagram/reels/comment-magnet/freebies/'
OUT='setup/missions/rv72/'
LIMIT=950  # Instagram DM limit is 1000 characters, keep a margin

def clean_md(s):
    s=re.sub(r'^#+\s*','',s,flags=re.M); return s.strip()
def chunk(text,limit=LIMIT):
    paras=[p.strip() for p in re.split(r'\n\s*\n|\n(?=\d+\.\s)',text) if p.strip()]
    out=[]; cur=''
    for p in paras:
        if len(p)>limit:  # split long paragraph on sentences
            parts=re.split(r'(?<=[.!?])\s+',p)
        else: parts=[p]
        for q in parts:
            add=(cur+'\n\n'+q) if cur else q
            if len(add)<=limit: cur=add
            else: out.append(cur); cur=q
    if cur: out.append(cur)
    return out

KEY=[
 dict(id='reel-64',n=64,kw='PROMPTS',title='10 animation styles, one rocket',file=FR+'PROMPTS-10-ANIMATION-STYLES.md',
      what='all 10 animation style prompts',made='a rocket lifting off in 10 styles'),
 dict(id='reel-65',n=65,kw='REPOS',title='6 GitHub repos for animation',file=FR+'REPOS-6-ANIMATION.md',
      what='all 6 repo links',made='6 animation repos'),
 dict(id='reel-66',n=66,kw='ART',title='10 art movements, one sailboat',file=FR+'ART-10-MOVEMENTS-PROMPTS.md',
      what='all 10 art movement prompts',made='a sailboat in 10 art movements'),
 dict(id='reel-67',n=67,kw='SKILLS',title='6 Claude skills to install',file=FR+'SKILLS-6-CLAUDE-INSTALL.md',
      what='the 6 skills and how to install them',made='6 Claude skills'),
 dict(id='reel-68',n=68,kw='WORLDS',title='10 worlds, one paper plane',file=FR+'WORLDS-10-PROMPTS.md',
      what='all 10 world prompts',made='a paper plane through 10 worlds'),
]
def key_pack(r):
    k=r['kw']; fb=clean_md(open(r['file']).read()); parts=chunk(fb)
    n=len(parts)
    blocks=[]
    blocks.append(('How to run this pack',
f"""1. Pin the comment below the moment the reel goes live.
2. Every time someone comments {k}: reply in public with one of the 6 replies (rotate them, never the same one twice in a row).
3. Open their profile. Following you? Send DM A, then the {n} freebie part{'s' if n>1 else ''} in order. Not following? Send DM B.
4. When they reply "done", send DM C, then the freebie parts.
5. Next day, send the follow-up to everyone who got it.
Reply within the first hour if you can, fast replies push the reel."""))
    blocks.append(('Pinned comment',f"Comment {k} and I'll DM you {r['what']}. Follow me first so it doesn't land in your message requests."))
    pub=[f"Sent! Check your DMs",f"Just sent it, check your inbox",f"Done, it's in your DMs",f"On its way, check your messages",f"Sent you {r['what']}",f"In your DMs now, enjoy"]
    blocks.append(('Public replies (rotate these)','\n'.join(f'{i+1}. {t}' for i,t in enumerate(pub))))
    blocks.append(('DM A: they already follow',f"Hey! Thanks for commenting {k}. Here are {r['what']} from the reel ({r['made']}). Sending it in {n} message{'s' if n>1 else ''} below."))
    blocks.append(('DM B: not following yet',f"Hey! Happy to send you {r['what']}. Give me a quick follow first and reply \"done\", then I'll send everything right here."))
    blocks.append(('DM C: after they reply done',f"Thank you! Here it is, {n} message{'s' if n>1 else ''} coming up."))
    for i,p in enumerate(parts):
        blocks.append((f'Freebie part {i+1} of {n}',p))
    blocks.append(('Follow-up (next day)',f"Did you try one yet? If you make something with it, send it to me, I might share it in my stories."))
    blocks.append(('Reply to "how did you make this?"',f"I build these with AI writing the code, frame by frame. Comment {k} and I'll send you {r['what']}."))
    return blocks,fb

VOICE=[
 dict(id='reel-58',title='Jensen Huang: from Denny\'s to $5 trillion',q='What was your first job?',
      src='Photos: Wikimedia Commons (Presidential Office of Taiwan CC BY 2.0, NVIDIA Taiwan CC BY 2.0, Anders Eidesvik CC BY-SA 4.0, RIVA 128 public domain). Company history: NVIDIA corporate timeline, nvidia.com.',
      how='I make these with AI voice and code-built animation, no editing app.'),
 dict(id='reel-59',title='Gemini 4 Neon vs GPT-6.2 Astra',q='Which one are you using right now, Neon or Astra?',
      src='Prices: Google Gemini 4 Neon launch post (Nov 18) and OpenAI GPT-6.2 post (Nov 17). Scores, cost per task, speed and tokens: Artificial Analysis.',
      how='The numbers are from Artificial Analysis and the two launch posts. I build the animation with code.'),
 dict(id='reel-60',title='Linus Torvalds: "just a hobby"',q='What side project are you working on right now?',
      src='Linux history: The Linux Foundation and linux.com. Photos: Krd (CC BY-SA 3.0), Beraldo Leal (CC BY 2.0), Konstantin Lanzet (CC BY-SA 3.0), NASA (public domain). Tux by Larry Ewing, Git logo by Jason Long (CC BY 3.0).',
      how='I make these with AI voice and code-built animation.'),
 dict(id='reel-61',title='8 authors of Attention Is All You Need',q='Which of the 8 companies surprised you most?',
      src='Paper: Vaswani et al., "Attention Is All You Need", arXiv 1706.03762 (2017). Where the authors went: Wired (2024) and company announcements.',
      how='The page in the reel is the real arXiv PDF. I animate it with code.'),
 dict(id='reel-62',title='Claude Code subagents, 5 ways',q='What job would you hand to a subagent first?',
      src='Claude Code docs, "Create custom subagents": code.claude.com/docs/en/sub-agents',
      how='The screenshots are the real Claude Code docs. Everything else is built with code.'),
 dict(id='reel-63',title='Room 731: Hinton\'s $44M auction',q='Would you have sold to Google or Baidu?',
      src='Story: Cade Metz, "Genius Makers" (2021) and Wired. Paper: Krizhevsky, Sutskever, Hinton, NIPS 2012. Nobel: nobelprize.org (Physics 2024). Photos: Eviatar Bach (CC BY-SA 3.0), Arthur Petron (CC BY-SA 4.0), Dietmar Rabich (CC BY-SA 4.0).',
      how='Real photos from Wikimedia Commons and the real 2012 paper, animated with code.'),
]
SHORT={'reel-58':"NVIDIA's own corporate timeline, photos from Wikimedia Commons",'reel-59':"the Google and OpenAI launch posts (Nov 17 and 18) plus Artificial Analysis",'reel-60':"The Linux Foundation and linux.com",'reel-61':"the arXiv paper 1706.03762 and Wired",'reel-62':"the official Claude Code docs, Create custom subagents",'reel-63':"Cade Metz's book Genius Makers and Wired"}
def voice_pack(r):
    b=[]
    b.append(('How to run this pack',"""1. Pin the comment below right after posting.
2. Answer every comment in the first hour, use the matching reply below and add one personal word.
3. If someone asks for sources, reply in public with the short version and DM them the full list.
4. Heart every comment, even the ones you don't reply to."""))
    b.append(('Pinned comment',r['q']+' Sources are in the caption.'))
    b.append(('Reply: "source?"',"Sources are in the caption: "+SHORT[r['id']]+". Want the full list? I'll DM it."))
    b.append(('DM: full source list',"Here are the sources for the reel:\n\n"+r['src']))
    b.append(('Reply: "wow / insane / didn\'t know this"',"Right? I had the same reaction when I found it. Who would you send this to?"))
    b.append(('Reply: someone disagrees',"Fair point, thanks for adding it. I went with the published numbers from the sources in the caption, happy to be corrected if you have a newer one."))
    b.append(('Reply: "how did you make this?"',r['how']+" Follow along, I share the prompts on my other reels."))
    b.append(('Reply: "make more like this"',"Noted! What topic should I do next?"))
    b.append(('Reply: tags a friend',"Haha, they needed this one."))
    return b

packs={}
for r in KEY:
    bl,fb=key_pack(r); packs[r['id']]=[dict(label=l,text=t) for l,t in bl]
for r in VOICE:
    bl=voice_pack(r); packs[r['id']]=[dict(label=l,text=t) for l,t in bl]
json.dump(packs,open(OUT+'packs.json','w'),ensure_ascii=False,indent=1)
for k,v in packs.items():
    over=[b['label'] for b in v if b['label'].startswith(('DM','Freebie')) and len(b['text'])>1000]
    print(k,len(v),'blocks',('OVER: '+', '.join(over)) if over else 'all DM parts under 1000')
