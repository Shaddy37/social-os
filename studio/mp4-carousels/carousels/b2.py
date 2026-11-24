exec(open('/home/user/work/shs/shs.py').read()); exec(open('/home/user/work/shs/covers.py').read()); exec(open('/home/user/work/shs/hero2.py').read())
ALL={}
# D2 coding agents
N=5; P=[]
P.append(hero_launch(N,'FREE · OPEN SOURCE','7 free coding agents','beyond Claude Code',[('openai','Codex'),('google-gemini','Gemini CLI'),('OpenHands','OpenHands'),('cline','Cline'),('QwenLM','Qwen Code'),('charmbracelet','Crush'),('Kilo-Org','Kilo Code')],'agents launched'))
P.append(rank_slide(2,N,'IN YOUR TERMINAL','purple','Terminal agents','type a task, it writes the code.',[
 ('openai','Codex','OPENAI','A light coding agent for your terminal.',136297),('google-gemini','Gemini CLI','GOOGLE','Gemini as an agent in your terminal.',109042),
 ('QwenLM','Qwen Code','QWEN','An open-source agent that lives in the terminal.',30913),('charmbracelet','Crush','CHARM','Glamorous agentic coding, written in Go.',29180)]))
P.append(toggle_slide(3,N,'IN YOUR EDITOR','pink','Editor agents','right inside VS Code.',[
 ('OpenHands','OpenHands','PLATFORM','AI-driven development, CLI or web.','94.2k'),('cline','Cline','VS CODE','An autonomous agent as SDK, IDE or CLI.','71.9k'),('Kilo-Org','Kilo Code','ALL-IN-ONE','Build, ship and iterate from your editor.','28.1k')]))
P.append(check_slide(4,N,'START HERE','Try 2 this week.','One terminal, one editor.',[
 ('google-gemini','Gemini CLI','TERMINAL','Sign in with Google and start.'),('cline','Cline','EDITOR','Install it from the VS Code marketplace.')],
 '<b>Tip:</b> give both agents the same small task and keep the one whose diff you understand faster.'))
P.append(end_slide(5,N,'Want all 7 links?','One word in the comments is enough.','CODE',['All 7 agents in one list','Install line for each','Which one fits your setup']))
ALL['D2']=emit('D2',P)
# D3 AI video
N=5; P=[]
P.append(hero_film(N,'FREE · OPEN SOURCE','8 free tools','to make AI videos',[('harry0703','MoneyPrinter'),('remotion-dev','Remotion'),('hpcaitech','Open-Sora'),('Wan-Video','Wan 2.1'),('lllyasviel','FramePack'),('zai-org','CogVideo'),('Tencent-Hunyuan','Hunyuan'),('Lightricks','LTX-Video')],'video tools'))
P.append(group_slide(2,N,'GROUP 1 OF 2 · MAKE VIDEOS','purple','Make videos','from a topic or from code.',[
 ('harry0703','MoneyPrinterTurbo','SHORTS','One topic in, a finished short video out.',145350),('remotion-dev','Remotion','REACT','Make videos with code, frame by frame.',75310),
 ('lllyasviel','FramePack','PRACTICAL','Video diffusion that runs on normal GPUs.',17387)],cmd='$ npx create-video@latest'))
P.append(rank_slide(3,N,'GROUP 2 OF 2 · VIDEO MODELS','pink','Video models','open weights, run them yourself.',[
 ('hpcaitech','Open-Sora','OPEN SORA','Open video production for everyone.',29950),('Wan-Video','Wan 2.1','WAN','Large open video generation models.',17486),
 ('zai-org','CogVideoX','TEXT TO VIDEO','Text and image to video generation.',13226),('Tencent-Hunyuan','HunyuanVideo','TENCENT','A framework for large video models.',12826),('Lightricks','LTX-Video','LIGHTRICKS','The official LTX-Video repo.',11475)]))
P.append(check_slide(4,N,'START HERE','No GPU? Start here.','Pick by the computer you have.',[
 ('remotion-dev','Remotion','ANY LAPTOP','Code-driven videos, no GPU needed.'),('harry0703','MoneyPrinterTurbo','ANY LAPTOP','Uses APIs, makes shorts end to end.'),('lllyasviel','FramePack','GAMING GPU','Real video models on a home GPU.')],
 '<b>Honest note:</b> big video models need a strong GPU. Start with the tools that work on what you already own.'))
P.append(end_slide(5,N,'Want all 8 links?','One word in the comments is enough.','VIDEO',['All 8 tools in one list','Which ones run without a GPU','My first-video recipe']))
ALL['D3']=emit('D3',P)
# D4 voice
N=5; P=[]
P.append(hero_wave(N,'FREE · OPEN SOURCE','7 free AI voice tools','that run offline',[('debpalash','VoiceStudio'),('myshell-ai','OpenVoice'),('fishaudio','Fish Speech'),('resemble-ai','Chatterbox'),('nari-labs','Dia'),('SWivid','F5-TTS'),('hexgrad','Kokoro')],'voices speaking'))
P.append(group_slide(2,N,'GROUP 1 OF 2 · STUDIOS','purple','Voice studios','clone, design, dub.',[
 ('debpalash','VoiceStudio','ELEVENLABS ALT','Cloning, dubbing and audiobooks, fully local.',117473),('myshell-ai','OpenVoice','CLONING','Instant voice cloning by MIT and MyShell.',38317),('fishaudio','Fish Speech','TTS','State-of-the-art open text to speech.',33846)]))
P.append(rank_slide(3,N,'GROUP 2 OF 2 · MODELS','pink','Voice models','small, fast, natural.',[
 ('resemble-ai','Chatterbox','RESEMBLE','Open text to speech from Resemble AI.',28066),('nari-labs','Dia','DIALOGUE','Realistic two-person dialogue in one pass.',19418),
 ('SWivid','F5-TTS','FLOW MATCHING','Fluent, faithful speech from a short sample.',15646),('hexgrad','Kokoro','82M PARAMS','A tiny model that sounds big.',10342)]))
P.append(check_slide(4,N,'START HERE','Need a voice today?','Start with the one that fits.',[
 ('hexgrad','Kokoro','SMALL','Runs on almost any laptop.'),('resemble-ai','Chatterbox','NATURAL','Great default for voiceovers.'),('debpalash','VoiceStudio','ALL-IN-ONE','When you want a full studio app.')],
 '<b>Be fair:</b> only clone voices you own or have clear permission to use.'))
P.append(end_slide(5,N,'Want all 7 links?','One word in the comments is enough.','VOICE',['All 7 tools in one list','Which needs a GPU','My voiceover settings']))
ALL['D4']=emit('D4',P)
# D5 own ChatGPT
N=5; P=[]
P.append(hero_chat(N,'FREE · SELF-HOSTED','Your own ChatGPT','with 6 free apps',[('ChatGPTNextWeb','NextChat'),('Mintplex-Labs','AnythingLLM'),('CherryHQ','Cherry Studio'),('chatboxai','Chatbox'),('khoj-ai','Khoj'),('open-webui','Open WebUI')],'apps ready'))
P.append(rank_slide(2,N,'YOUR OWN CHAT APP','purple','6 chat apps','your models, your data.',[
 ('open-webui','Open WebUI','LOCAL MODELS','A ChatGPT-style app for Ollama and more.',159398),('ChatGPTNextWeb','NextChat','CROSS-PLATFORM','Web, desktop and mobile chat client.',88988),
 ('Mintplex-Labs','AnythingLLM','AGENTS + RAG','Local-first agents that read your files.',68582),('CherryHQ','Cherry Studio','WORKSPACE','An AI workspace for models and agents.',53814),('chatboxai','Chatbox','DESKTOP','A powerful AI client for every OS.',42514)]))
P.append(toggle_slide(3,N,'BONUS · SECOND BRAIN','pink','Chat with your notes','answers from your own docs.',[
 ('khoj-ai','Khoj','SECOND BRAIN','Self-hostable AI that reads your docs.','38.2k'),('Mintplex-Labs','AnythingLLM','RAG','Drop in PDFs and ask questions.','68.6k'),('open-webui','Open WebUI','KNOWLEDGE','Upload files and chat with them.','159k')]))
P.append(check_slide(4,N,'START HERE','Easiest setup.','Two apps, ten minutes.',[
 ('ollama','Ollama','THE MODEL','Download and run a model locally.'),('open-webui','Open WebUI','THE CHAT','Gives you a ChatGPT-style window.')],
 '<b>Why local?</b> Your chats never leave your computer, and there is no monthly bill.'))
P.append(end_slide(5,N,'Want all 6 links?','One word in the comments is enough.','CHAT',['All 6 apps in one list','The 10-minute setup','Which models to try first']))
ALL['D5']=emit('D5',P)
# D6 second brain
N=5; P=[]
P.append(hero_graph(N,'FREE · OPEN SOURCE','7 free apps','for your second brain',[('toeverything','AFFiNE'),('usememos','Memos'),('laurent22','Joplin'),('siyuan-note','SiYuan'),('logseq','Logseq'),('outline','Outline'),('TriliumNext','Trilium')],'apps connected'))
P.append(group_slide(2,N,'GROUP 1 OF 2 · NOTES','purple','Notes apps','write it down, own it.',[
 ('toeverything','AFFiNE','NOTION ALT','Docs, whiteboards and databases in one.',77642),('laurent22','Joplin','PRIVATE','Privacy-first notes that sync everywhere.',57335),('logseq','Logseq','OUTLINER','Local-first notes as a knowledge graph.',45691)]))
P.append(group_slide(3,N,'GROUP 2 OF 2 · KNOWLEDGE','pink','Knowledge bases','for you or your team.',[
 ('usememos','Memos','TIMELINE','Quick notes in a personal timeline.',64665),('siyuan-note','SiYuan','LOCAL FIRST','A private workspace for you and agents.',47357),
 ('outline','Outline','TEAM WIKI','A fast, collaborative knowledge base.',41359),('TriliumNext','Trilium','PERSONAL WIKI','Build your own knowledge base.',39069)]))
P.append(check_slide(4,N,'START HERE','Pick by how you think.','One app. Use it for 30 days.',[
 ('toeverything','AFFiNE','VISUAL','You think in pages and boards.'),('logseq','Logseq','CONNECTED','You think in links and daily notes.'),('usememos','Memos','QUICK','You just want to capture ideas fast.')],
 '<b>Rule:</b> the best notes app is the one you open every day. Don’t migrate twice.'))
P.append(end_slide(5,N,'Want all 7 links?','One word in the comments is enough.','BRAIN',['All 7 apps in one list','Which one fits how you think','My daily note template']))
ALL['D6']=emit('D6',P)
# D7 image tools
N=5; P=[]
P.append(hero_polaroid(N,'FREE · OPEN SOURCE','6 free AI image tools','that run on your PC',[('AUTOMATIC1111','SD WebUI'),('upscayl','Upscayl'),('xinntao','Real-ESRGAN'),('danielgatis','rembg'),('lllyasviel','Forge'),('Acly','Krita AI')],'photos developed'))
P.append(group_slide(2,N,'GROUP 1 OF 2 · CREATE','purple','Create images','prompt to picture.',[
 ('AUTOMATIC1111','Stable Diffusion WebUI','CLASSIC','The web UI most guides are built on.',165372),('lllyasviel','Forge','FASTER','A faster take on the same web UI.',13153),('Acly','Krita AI Diffusion','FOR ARTISTS','Generate inside the Krita drawing app.',10940)]))
P.append(group_slide(3,N,'GROUP 2 OF 2 · FIX','pink','Fix images','upscale, clean, cut out.',[
 ('upscayl','Upscayl','UPSCALER','Free AI upscaler for Mac, Windows, Linux.',53138),('xinntao','Real-ESRGAN','RESTORE','Restore and sharpen old or blurry images.',37630),('danielgatis','rembg','BACKGROUND','Remove the background from any image.',25654)],cmd='$ rembg i photo.jpg cutout.png'))
P.append(check_slide(4,N,'START HERE','Start with one click.','No setup headaches.',[
 ('upscayl','Upscayl','DOWNLOAD','An app you install like any other.'),('danielgatis','rembg','ONE COMMAND','Cut out backgrounds in seconds.'),('Acly','Krita AI Diffusion','PLUGIN','If you already draw in Krita.')],
 '<b>Heads up:</b> image generation runs best on a GPU, but upscaling and background removal work on most laptops.'))
P.append(end_slide(5,N,'Want all 6 links?','One word in the comments is enough.','IMAGE',['All 6 tools in one list','Which ones run without a GPU','My upscaling settings']))
ALL['D7']=emit('D7',P)
# D8 vibe coder stars
N=5; P=[]
P.append(hero_star(N,'GITHUB · STAR THESE','7 repos to star','if you vibe code',[('shadcn-ui','shadcn/ui'),('VoltAgent','Design MD'),('JuliusBrussee','Caveman'),('Leonxlnx','Taste Skill'),('addyosmani','Agent Skills'),('dyad-sh','Dyad'),('stackblitz','bolt.new')],'repos starred',660290))
P.append(rank_slide(2,N,'FOR YOUR AGENT','purple','Make it smarter','skills your agent can use.',[
 ('VoltAgent','awesome-design-md','DESIGN.MD','Brand design systems your agent can copy.',128853),('JuliusBrussee','Caveman','FEWER TOKENS','Shorter answers, smaller tool output.',122523),
 ('Leonxlnx','Taste Skill','ANTI-SLOP','Gives coding agents real design taste.',120864),('addyosmani','Agent Skills','ENGINEERING','Production-grade skills for coding agents.',120089)]))
P.append(group_slide(3,N,'FOR YOUR APP','pink','Build the app','UI and full-stack builders.',[
 ('shadcn-ui','shadcn/ui','COMPONENTS','Components you copy in and own.',128920),('dyad-sh','Dyad','LOCAL BUILDER','A local, open-source app builder.',22431),('stackblitz','bolt.new','FULL STACK','Prompt, run, edit and deploy web apps.',16610)],cmd='$ npx shadcn@latest init'))
P.append(check_slide(4,N,'START HERE','Add 2 today.','Five minutes, big difference.',[
 ('Leonxlnx','Taste Skill','BETTER UI','Your next landing page looks less AI.'),('shadcn-ui','shadcn/ui','REAL COMPONENTS','Clean buttons, forms and dialogs.')],
 '<b>Why star?</b> Stars are your bookmarks. Next time you start a project, your list is waiting.'))
P.append(end_slide(5,N,'Want all 7 links?','One word in the comments is enough.','VIBE',['All 7 repos in one list','How to add each skill','My vibe coding setup']))
ALL['D8']=emit('D8',P)
print({k:len(v) for k,v in ALL.items()})
