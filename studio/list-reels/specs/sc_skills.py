# Reel 179 SKILLS: 6 free skill packs that teach Claude Code a new job. Ranked 6 to 1 by GitHub stars (Dec 6).
KW='SKILLS'
SENT=["Six free skill packs that teach Claude Code a whole new job.","Number one has over two hundred thousand stars.",
"Number six, Trail of Bits, turns it into a security auditor.",
"Five, the Remotion skills, make a promo video from one prompt.",
"Four, Hugging Face skills, build datasets and train models.",
"Three, Vercel's agent skills, bring React best practices.",
"Two, U_I U_X Pro Max, carries eighty U_I styles, and a hundred ninety four color palettes.",
"And number one, Anthropic's own skills, pull the form fields out of any P_D_F.",
"Comment Skills, and I'll send you all six install commands."]
SCENES=[[0,1],[2],[3],[4],[5],[6],[7],[8]]; MINS=[0,4.8,5.0,4.8,4.8,5.6,5.6,0]
REPL={'U_I':'UI','U_X':'UX','P_D_F':'PDF','eighty':'80'}
HOOK=dict(num='6',big='free skills',mid='that teach Claude Code',midw=(0,'teach'),key='a new job',keyw=(0,'whole'),tease='205K',teasew=(1,'one'),freew=(0,'free'))
CTA=('Want the install commands?','All 6 skill packs + install commands')
TOOLS=[
 dict(key='trailofbits',name='Trail of Bits Skills',short='Trail of Bits',stars='8.7K',seg=2,kw='security auditor',kww='turns',demo='codeflag',bg='day',P=dict(title='withdraw.sol · example',lines=['function withdraw(uint amt) public {','  require(bal[msg.sender] >= amt);','  msg.sender.call{value: amt}("");','  bal[msg.sender] -= amt;','}'],bad=2,find='Possible reentrancy',sub='example finding: balance changes after the call')),
 dict(key='remotion-dev',name='Remotion Skills',short='Remotion',stars='8.9K',seg=3,kw='prompt to video',kww='make',demo='prompt2video',bg='grid',P=dict(cmd='/remotion-create Make a promo video for a record store',fs=25,tracks=[('video',[120,90,150]),('text',[80,140,60]),('music',[380])],shots=[('Vinyl','is back'),('New arrivals','every Friday'),('Visit','the store')])),
 dict(key='huggingface',name='Hugging Face Skills',short='Hugging Face',stars='11.5K',seg=4,kw='train models',kww='build',demo='chart',bg='day',P=dict(l='dataset · example',rows=[('"Refund policy?"','label: billing'),('"App keeps crashing"','label: bug'),('"Love the update"','label: praise'),('"Cancel my plan"','label: billing'),('"Login fails"','label: bug')],r='training loss · example',done='model trained')),
 dict(key='vercel-labs',name='Vercel Agent Skills',short='Vercel',stars='35.5K',seg=5,kw='React best practices',kww='bring',demo='rules',bg='grid',P=dict(title='React review · example',start='bad',okl='fixed',rows=[('Requests run one after another','fetch them in parallel','ok'),('Whole library imported','import only what you use','ok'),('List re-renders on every key press','memoize the rows','ok'),('Image has no size','set width and height','ok')])),
 dict(key='nextlevelbuilder',name='UI UX Pro Max',stars='159.7K',seg=6,kw='80 UI styles',kww='carries',demo='swatches',bg='day',P=dict(counts=[(80,'UI styles'),(194,'color palettes'),(74,'font pairings')])),
 dict(key='anthropics',name='Anthropic Skills',short='Anthropic',stars='205K',seg=7,kw='reads any PDF',kww='pull',demo='pdf2fields',bg='grid',P=dict(file='application.pdf',fields=[('Full name','Sam Rivera'),('Email','sam@example.com'),('Start date','2027-01-15'),('Plan','Team')])),
]
