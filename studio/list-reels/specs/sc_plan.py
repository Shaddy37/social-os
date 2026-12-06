# Reel 177 PLAN: 6 free repos that make Claude Code plan before it codes. Ranked 6 to 1 by GitHub stars (Dec 6).
KW='PLAN'
SENT=["Claude Code keeps building the wrong thing?","These six free repos make it plan first.","Number one has over a hundred and fifty thousand stars.",
"Number six, A_I Dev Tasks, turns your idea into a P_R_D, then a task list.",
"Five, C_C_P_M, turns that P_R_D into GitHub issues.",
"Four, Task Master, tells Claude which task comes next.",
"Three, the B_mad Method, goes from brief, to spec, to architecture, to tickets.",
"Two, Open Spec, makes you approve the proposal before any code is written.",
"And number one, Spec Kit from GitHub, runs four commands: specify, plan, tasks, implement.",
"Comment Plan, and I'll send you all six with the install commands."]
SCENES=[[0,1,2],[3],[4],[5],[6],[7],[8],[9]]; MINS=[0,5.0,4.6,4.6,5.2,5.0,5.6,0]
REPL={'A_I':'AI','P_R_D':'PRD','C_C_P_M':'CCPM','B_mad':'BMAD'}
HOOK=dict(pre='Claude Code builds the wrong thing?',num='6',big='free repos',mid='that make Claude Code',midw=(1,'make'),key='plan first',keyw=(1,'plan'),tease='154K',teasew=(2,'one'),freew=(1,'free'))
CTA=('Want the install commands?','All 6 repos + install commands')
TOOLS=[
 dict(key='snarktank',name='AI Dev Tasks',stars='7.8K',seg=3,kw='idea to tasks',kww='turns',demo='doc2list',bg='day',P=dict(l='create-prd.md',lh='PRD',r='generate-tasks.md',items=['Set up auth','Build login page','Add sessions','Write tests','Ship it'])),
 dict(key='automazeio',name='CCPM',stars='8.5K',seg=4,kw='PRD to issues',kww='turns',demo='fanout',bg='grid',P=dict(src='.claude/prds/login.md',srch='Login PRD',items=[(41,'Auth API'),(42,'Login page'),(43,'Sessions'),(44,'Tests')])),
 dict(key='eyaltoledano',name='Task Master',stars='28.6K',seg=5,kw='what comes next',kww='tells',demo='tasktable',bg='day',P=dict(title='task-master next',rows=['Set up the database','Build the auth API','Login page','Session handling','Write tests'])),
 dict(key='bmad-code-org',name='BMAD Method',short='BMAD',stars='56.3K',seg=6,kw='brief to tickets',kww='goes',demo='tree',bg='grid',P=dict(chain=['Brief','Spec','Architecture'],tl='ticket tree',tickets=['Auth API','Login UI','Sessions','Reset flow','Rate limits','Tests'])),
 dict(key='Fission-AI',name='OpenSpec',stars='76.5K',seg=7,kw='approve first',kww='makes',demo='approve',bg='day',P=dict(title='openspec/changes/add-login',files=['proposal.md','specs/','design.md','tasks.md'],btn='Approve proposal',done='Approved')),
 dict(key='github',name='Spec Kit',stars='154K',seg=8,kw='four commands',kww='runs',demo='stepper',bg='grid',P=dict(cmds=['/speckit-specify','/speckit-plan','/speckit-tasks','/speckit-implement'],steps=['Specify','Plan','Tasks','Implement'],arts=['spec','plan','tasks','code'],foot='commands from the Spec Kit README')),
]
