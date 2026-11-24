exec(open('/home/user/work/shs/shs.py').read()); exec(open('/home/user/work/shs/covers.py').read()); exec(open('/home/user/work/shs/hero2.py').read()); exec(open('/home/user/work/shs/hero3.py').read()); exec(open('/home/user/work/shs/hero4.py').read()); exec(open('/home/user/work/shs/hero5.py').read()); exec(open('/home/user/work/shs/hero6.py').read())
ALL={}; N=5
def C5(key,*P): ALL[key]=emit(key,list(P))
# H1 Jan 4 money
C5('H1',hero_budget(N,'FREE · OPEN SOURCE','4 free money apps','for your 2027 budget',[('actualbudget','Actual','local-first'),('firefly-iii','Firefly III','self-hosted'),('we-promise','Sure','community'),('ghostfolio','Ghostfolio','investments')],'apps tracking'),
 rank_slide(2,N,'PERSONAL FINANCE','purple','Track your money','your data, your device.',[
 ('actualbudget','Actual Budget','LOCAL-FIRST','A local-first personal finance app.',30434),('firefly-iii','Firefly III','SELF-HOSTED','A personal finances manager.',25333),
 ('we-promise','Sure','COMMUNITY','Personal finance, by everyone.',17688),('ghostfolio','Ghostfolio','WEALTH','Track stocks, ETFs and your portfolio.',9773)]),
 toggle_slide(3,N,'PICK BY THE JOB','pink','Pick by the job','budget or investments.',[
 ('actualbudget','Actual Budget','BUDGET','Give every dollar a job.','30.4k'),('firefly-iii','Firefly III','EVERYTHING','Accounts, rules, reports.','25.3k'),('ghostfolio','Ghostfolio','INVESTING','See your whole portfolio.','9.8k')]),
 check_slide(4,N,'START HERE','New year, real budget.','Ten minutes a week.',[
 ('actualbudget','Actual Budget','BUDGET','Set 5 categories, not 50.'),('ghostfolio','Ghostfolio','INVESTING','Add what you own, check monthly.')],
 '<b>Why open source?</b> your bank data stays on your device, not in someone else’s ad model.'),
 end_slide(5,N,'Want all 4 links?','One word in the comments is enough.','MONEY',['All 4 apps in one list','My 5-category budget','How I review it weekly']))
# H2 Jan 5 newsletter
C5('H2',hero_mail(N,'FREE · OPEN SOURCE','6 free tools to','run your newsletter',[('knadh','listmonk'),('resend','React Email'),('mjmlio','MJML'),('postalserver','Postal'),('mautic','Mautic'),('usesend','useSend')],'tools sending'),
 group_slide(2,N,'GROUP 1 OF 2 · SEND','purple','Send it','lists, campaigns, delivery.',[
 ('knadh','listmonk','NEWSLETTER','Self-hosted newsletter and mailing lists.',24441),('postalserver','Postal','MAIL SERVER','A full mail delivery platform.',16975),('mautic','Mautic','AUTOMATION','Open-source marketing automation.',11101),('usesend','useSend','API','Open-source alternative to Resend.',4828)]),
 group_slide(3,N,'GROUP 2 OF 2 · DESIGN','pink','Design it','emails that look right everywhere.',[
 ('resend','React Email','REACT','Build and send emails using React.',20001),('mjmlio','MJML','RESPONSIVE','Responsive email made easy.',18302)],cmd='$ npx create-email@latest'),
 check_slide(4,N,'START HERE','Your first issue.','One tool to send, one to design.',[
 ('knadh','listmonk','SEND','One binary, a clean dashboard.'),('resend','React Email','DESIGN','Write emails like components.')],
 '<b>Tip:</b> set up SPF and DKIM first. Without them, you land in spam.'),
 end_slide(5,N,'Want all 6 links?','One word in the comments is enough.','EMAIL',['All 6 tools in one list','My deliverability checklist','How I write issue 1']))
# H3 Jan 6 diagrams
C5('H3',hero_mermaid(N,'FREE · OPEN SOURCE','4 free tools to','draw diagrams with code',[('mermaid-js','Mermaid'),('jgraph','draw.io'),('mingrammer','Diagrams'),('plantuml','PlantUML')],'diagrams drawn'),
 rank_slide(2,N,'DIAGRAMS','purple','Draw it in seconds','text in, diagram out.',[
 ('mermaid-js','Mermaid','TEXT','Flowcharts and sequences from text.',91223),('jgraph','draw.io Desktop','DRAG + DROP','The free diagram editor, offline.',64128),
 ('mingrammer','Diagrams','CLOUD','Cloud architecture diagrams as Python.',42830),('plantuml','PlantUML','UML','Diagrams from a text description.',13435)]),
 toggle_slide(3,N,'WHY TEXT','pink','Why diagrams as code?','your agent can write them.',[
 ('mermaid-js','Mermaid','AI FRIENDLY','Ask your agent for a Mermaid chart.','91.2k'),('mingrammer','Diagrams','VERSIONED','Lives in git next to your code.','42.8k'),('jgraph','draw.io','BY HAND','When you want to drag boxes.','64.1k')]),
 check_slide(4,N,'START HERE','Try this prompt.','One minute.',[
 ('mermaid-js','Mermaid','PROMPT','“Draw my signup flow in Mermaid.”'),('jgraph','draw.io','POLISH','Import it and make it pretty.')],
 '<b>Tip:</b> GitHub and most docs tools render Mermaid right inside Markdown.'),
 end_slide(5,N,'Want all 4 links?','One word in the comments is enough.','DIAGRAM',['All 4 tools in one list','My Mermaid prompts','3 diagrams every app needs']))
# H4 Jan 7 privacy
C5('H4',hero_block(N,'FREE · PRIVACY','6 free privacy tools','for 2027',[('gorhill','uBlock Origin'),('pi-hole','Pi-hole'),('AdguardTeam','AdGuard Home'),('localsend','LocalSend'),('keepassxreboot','KeePassXC'),('bitwarden','Bitwarden')],'tools blocking'),
 group_slide(2,N,'GROUP 1 OF 2 · BLOCK','purple','Block ads and trackers','browser or whole home.',[
 ('gorhill','uBlock Origin','BROWSER','A fast, lean blocker for Chrome and Firefox.',69619),('pi-hole','Pi-hole','WHOLE HOME','Blocks ads for every device on your Wi-Fi.',62203),('AdguardTeam','AdGuard Home','DNS','Network-wide ad and tracker blocking.',38791)]),
 group_slide(3,N,'GROUP 2 OF 2 · PROTECT','pink','Protect your stuff','passwords and files.',[
 ('localsend','LocalSend','AIRDROP ALT','Send files between any devices, offline.',100579),('keepassxreboot','KeePassXC','PASSWORDS','An offline password manager.',30132),('bitwarden','Bitwarden','PASSWORDS','Open-source password manager apps.',14309)]),
 check_slide(4,N,'START HERE','Do 2 things today.','Ten minutes total.',[
 ('gorhill','uBlock Origin','2 MINUTES','Install it in your browser.'),('bitwarden','Bitwarden','8 MINUTES','Move your top 10 passwords.')],
 '<b>Rule:</b> one strong password manager beats 100 “clever” passwords.'),
 end_slide(5,N,'Want all 6 links?','One word in the comments is enough.','PRIVACY',['All 6 tools in one list','My Pi-hole setup','The 10 passwords to move first']))
# H5 Jan 8 automation
C5('H5',hero_flow(N,'FREE · OPEN SOURCE','7 free tools to','automate boring work',[('huginn','Huginn'),('kestra-io','Kestra'),('activepieces','Activepieces'),('temporalio','Temporal'),('windmill-labs','Windmill'),('triggerdotdev','Trigger.dev'),('inngest','Inngest')],'flows running'),
 rank_slide(2,N,'NO-CODE + LOW-CODE','purple','Automate it','triggers in, actions out.',[
 ('huginn','Huginn','AGENTS','Agents that watch and act for you.',50620),('kestra-io','Kestra','YAML','Workflows for data, infra and AI.',30329),
 ('activepieces','Activepieces','NO-CODE','AI workflows with ~400 MCP servers.',25698),('windmill-labs','Windmill','SCRIPTS','Code-first workflows and apps.',18710)]),
 rank_slide(3,N,'FOR DEVELOPERS','pink','Durable workflows','jobs that never get lost.',[
 ('temporalio','Temporal','DURABLE','Workflows that survive crashes.',24580),('triggerdotdev','Trigger.dev','TYPESCRIPT','Durable AI agents and background jobs.',16815),('inngest','Inngest','SERVERLESS','Step functions on any platform.',6073)]),
 check_slide(4,N,'START HERE','Automate one thing.','The task you hate most.',[
 ('activepieces','Activepieces','NO CODE','Drag a trigger and an action.'),('triggerdotdev','Trigger.dev','IN CODE','A background job in TypeScript.')],
 '<b>Rule:</b> automate a task only after you have done it by hand 3 times.'),
 end_slide(5,N,'Want all 7 links?','One word in the comments is enough.','AUTOMATE',['All 7 tools in one list','No-code vs code, which fits','5 tasks worth automating']))
# H6 Jan 9 homelab
C5('H6',hero_dash(N,'FREE · SELF-HOSTED','6 free tools for','your own home server',[('louislam','Uptime Kuma'),('portainer','Portainer'),('IceWhaleTech','CasaOS'),('gethomepage','Homepage'),('getumbrel','Umbrel'),('homarr-labs','Homarr')],'apps online'),
 group_slide(2,N,'GROUP 1 OF 2 · RUN','purple','Run your server','one place to manage it.',[
 ('IceWhaleTech','CasaOS','PERSONAL CLOUD','A simple personal cloud system.',37694),('getumbrel','Umbrel','HOME SERVER OS','300+ apps in one app store.',12615),('portainer','Portainer','DOCKER','Manage Docker and Kubernetes easily.',38899)]),
 group_slide(3,N,'GROUP 2 OF 2 · WATCH','pink','Watch your server','status and shortcuts.',[
 ('louislam','Uptime Kuma','MONITORING','A fancy self-hosted uptime monitor.',94823),('gethomepage','Homepage','DASHBOARD','A start page for all your services.',33807),('homarr-labs','Homarr','DASHBOARD','Drag and drop, no YAML.',5434)]),
 check_slide(4,N,'START HERE','An old laptop works.','Start this weekend.',[
 ('IceWhaleTech','CasaOS','INSTALL','One command on any spare PC.'),('louislam','Uptime Kuma','FIRST APP','Get alerts when a site goes down.')],
 '<b>Tip:</b> back up before you tinker. Your future self will thank you.'),
 end_slide(5,N,'Want all 6 links?','One word in the comments is enough.','HOMELAB',['All 6 tools in one list','My spare-laptop setup','The first 5 apps I install']))
# H7 Jan 10 phone AI
C5('H7',hero_phone(N,'FREE · ON-DEVICE','6 free ways to run','AI on your phone',[('google-ai-edge','AI Edge Gallery','try models on Android'),('a-ghorbani','PocketPal AI','chat app, offline'),('mlc-ai','MLC LLM','deploy any model'),('alibaba','MNN','fast on-device engine'),('google-ai-edge','MediaPipe','vision and audio'),('pytorch','ExecuTorch','PyTorch on mobile')],'models loaded'),
 rank_slide(2,N,'APPS + ENGINES','purple','AI with no internet','private by default.',[
 ('google-ai-edge','MediaPipe','GOOGLE','ML for live media on any device.',37821),('google-ai-edge','AI Edge Gallery','TRY IT','Try on-device GenAI models.',25436),
 ('mlc-ai','MLC LLM','ENGINE','Deploy LLMs anywhere, phones too.',23433),('alibaba','MNN','ALIBABA','Fast, light on-device inference.',16614),('a-ghorbani','PocketPal AI','APP','Language models right on your phone.',9756)]),
 toggle_slide(3,N,'PICK BY YOU','pink','User or builder?','chat or ship an app.',[
 ('a-ghorbani','PocketPal AI','USER','Download a model, chat offline.','9.8k'),('google-ai-edge','AI Edge Gallery','CURIOUS','See what runs on your phone.','25.4k'),('pytorch','ExecuTorch','BUILDER','Ship PyTorch models in your app.','5.2k')]),
 check_slide(4,N,'START HERE','Try it on a flight.','Airplane mode on.',[
 ('a-ghorbani','PocketPal AI','EASIEST','Pick a small model, start chatting.'),('google-ai-edge','AI Edge Gallery','EXPLORE','Test vision and chat demos.')],
 '<b>Honest note:</b> phone models are small. Great for notes and summaries, not deep research.'),
 end_slide(5,N,'Want all 6 links?','One word in the comments is enough.','PHONE',['All 6 tools in one list','Which models fit your phone','My offline use cases']))
# H8 Jan 11 TS agents
C5('H8',hero_code(N,'FREE · TYPESCRIPT','6 free ways to','build AI agents in TypeScript',[('mastra-ai','Mastra'),('vercel','AI SDK'),('VoltAgent','VoltAgent'),('openai','Agents SDK'),('langchain-ai','LangGraph.js'),('i-am-bee','BeeAI')],'agents built'),
 rank_slide(2,N,'TYPESCRIPT AGENTS','purple','Agents in TypeScript','for web developers.',[
 ('mastra-ai','Mastra','FRAMEWORK','TypeScript framework for AI agents.',29782),('vercel','AI SDK','TOOLKIT','The AI toolkit for TypeScript.',28163),
 ('VoltAgent','VoltAgent','PLATFORM','Agent framework with observability.',11007),('openai','openai-agents-js','OPENAI','Multi-agent workflows and voice agents.',4029),('langchain-ai','LangGraph.js','GRAPHS','Resilient agents as graphs.',3425)]),
 toggle_slide(3,N,'PICK BY THE JOB','pink','Pick by the job','simple to complex.',[
 ('vercel','AI SDK','SIMPLE','One function call, any model.','28.2k'),('mastra-ai','Mastra','FULL APP','Agents, workflows, memory, evals.','29.8k'),('langchain-ai','LangGraph.js','COMPLEX','Branching flows with state.','3.4k')]),
 check_slide(4,N,'START HERE','Your first agent.','One tool, one task.',[
 ('vercel','AI SDK','START','Call a model with one tool.'),('mastra-ai','Mastra','NEXT','Add memory and a workflow.')],
 '<b>Rule:</b> start with one tool. Agents with 20 tools pick the wrong one.'),
 end_slide(5,N,'Want all 6 links?','One word in the comments is enough.','AGENT',['All 6 frameworks in one list','My starter agent code','Which one I would pick']))
# H9 Jan 12 API tools
C5('H9',hero_api(N,'FREE · OPEN SOURCE','6 free Postman','alternatives',[('hoppscotch','Hoppscotch'),('usebruno','Bruno'),('Kong','Insomnia'),('httpie','HTTPie'),('mountain-loop','Yaak'),('requestly','Requestly')],'requests sent'),
 rank_slide(2,N,'API CLIENTS','purple','Test any API','free and open source.',[
 ('hoppscotch','Hoppscotch','WEB + DESKTOP','Open-source API development ecosystem.',80950),('usebruno','Bruno','GIT-FRIENDLY','API collections saved as files in git.',48535),
 ('Kong','Insomnia','MULTI-PROTOCOL','REST, GraphQL, gRPC and more.',40186),('httpie','HTTPie','CLI','A friendly command-line HTTP client.',38734),('mountain-loop','Yaak','DESKTOP','An intuitive desktop API client.',19535)]),
 toggle_slide(3,N,'PICK BY HOW YOU WORK','pink','Pick by how you work','browser, git or terminal.',[
 ('hoppscotch','Hoppscotch','BROWSER','Open a tab, send a request.','81k'),('usebruno','Bruno','GIT','Your team reviews API changes in PRs.','48.5k'),('httpie','HTTPie','TERMINAL','Readable requests from the shell.','38.7k')]),
 check_slide(4,N,'START HERE','Switch in 5 minutes.','Import, then go.',[
 ('usebruno','Bruno','IMPORT','Bring your Postman collections.'),('hoppscotch','Hoppscotch','NO INSTALL','Works right in the browser.')],
 '<b>Tip:</b> keep API keys in environment files, never inside saved requests.'),
 end_slide(5,N,'Want all 6 links?','One word in the comments is enough.','API',['All 6 tools in one list','How to import from Postman','My API testing setup']))
print({k:len(v) for k,v in ALL.items()})
