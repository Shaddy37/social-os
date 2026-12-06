# Reel 181 SHORTS: 5 free repos that make short videos for you. Ranked 5 to 1 by GitHub stars (Dec 6).
KW='SHORTS'
SENT=["Five free repos that make short videos for you.","Number one turns a single topic into a finished video.",
"Number five, Short Video Maker, lets Claude make videos over M_C_P, with voice, captions and footage.",
"Four, Open Shorts, cuts a long video into vertical clips, and scores each one.",
"Three, Reddit Video Maker Bot, turns a Reddit thread into a video.",
"Two, Video Lingo, translates the subtitles, and dubs the voice.",
"And number one, Money Printer Turbo, writes the script, finds the footage, and adds subtitles and music.",
"Comment Shorts, and I'll send you all five with the setup steps."]
SCENES=[[0,1],[2],[3],[4],[5],[6],[7]]; MINS=[0,6.0,5.4,5.0,5.2,6.4,0]
REPL={'M_C_P':'MCP'}
HOOK=dict(num='5',big='free repos',mid='that make',midw=(0,'make'),key='short videos',keyw=(0,'short'),tease='147.8K',teasew=(1,'one'),freew=(0,'free'))
CTA=('Want the setup steps?','All 5 repos + setup steps')
TOOLS=[
 dict(key='gyoridavid',name='Short Video Maker',short='Short Video Maker',stars='1.5K',seg=2,kw='video over MCP',kww='lets',demo='mcp',bg='day',P=dict(key='gyoridavid',name='short-video-maker',layers=['voice','captions','footage'])),
 dict(key='mutonby',name='OpenShorts',stars='10.3K',seg=3,kw='long video to clips',kww='cuts',demo='long2clips',bg='grid',P=dict(src='podcast-ep-12.mp4 · example',len='58:20',scores=[92,87,81])),
 dict(key='elebumm',name='Reddit Video Maker Bot',short='Reddit Video Bot',stars='12.6K',seg=4,kw='thread to video',kww='turns',demo='reddit',bg='day',P=dict(sub='r/AskReddit',title=["What's a skill that","took you 10 minutes","to learn?"],up='12.4k upvotes',cm='1.2k comments',done='video ready to upload')),
 dict(key='Huanshere',name='VideoLingo',stars='19.5K',seg=5,kw='any language',kww='translates',demo='translate',bg='grid',P=dict(subs=[('EN','Three tools that save me hours'),('ES','Tres herramientas que me ahorran horas'),('FR','Trois outils qui me font gagner des heures'),('DE','Drei Tools, die mir Stunden sparen')])),
 dict(key='harry0703',name='MoneyPrinterTurbo',stars='147.8K',seg=6,kw='topic to video',kww='writes',demo='pipeline',bg='day',P=dict(topic='Why do cats purr?',stages=['script','footage','subtitles','music'],done='HD short video')),
]
